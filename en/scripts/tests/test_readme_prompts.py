"""Keep the prompts in the package README identical to the ones in each skill's README."""

from __future__ import annotations

import difflib
import re
import sys
import unittest
from pathlib import Path


# Messages quote Chinese prompts; do not let a Windows code page escape them.
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

PACKAGE = Path(__file__).resolve().parents[2]
SECTION = "## Example Prompts"
PROMPT = re.compile(r"^\*\*(?P<label>[^*\n]+)\*\*(?P<rest>[^\n]*)\n\n```text\n(?P<body>.*?)\n```", re.M | re.S)
STEP_LABEL = re.compile(r"(\d+)\.(\d+) (.+)")
STEP_LINE = re.compile(r"^\*\*\d+\.\d+ ", re.M)
LINK = re.compile(r"\[`([a-z-]+)`\]\(skills/([a-z-]+)/README\.md#example-prompts\)")
USED_SKILL = re.compile(r"Use `([a-z-]+)`")


def section(text: str) -> str:
    """Text of the prompt section, up to the next second-level heading."""
    start = text.find(SECTION + "\n")
    if start < 0:
        return ""
    end = text.find("\n## ", start)
    return text[start:] if end < 0 else text[start:end]


def prompts(text: str) -> list[tuple[str, str, str]]:
    """(label, rest of the label line, prompt body) for every prompt in the section."""
    return [(m["label"], m["rest"], m["body"]) for m in PROMPT.finditer(section(text))]


def steps(package_readme: str) -> list[tuple[str, str | None, str]]:
    """(numbered label, linked skill or None, prompt body) for the step-ordered prompts."""
    found = []
    for label, rest, body in prompts(package_readme):
        if STEP_LABEL.fullmatch(label):
            link = LINK.search(rest)
            found.append((label, link.group(2) if link else None, body))
    return found


def mismatches(package_readme: str, skill_readmes: dict[str, str]) -> list[str]:
    """Problems between the numbered prompts and the skill READMEs; empty when consistent."""
    problems = []
    for label, skill, body in steps(package_readme):
        named = USED_SKILL.search(body)
        if skill is None:
            if named:
                problems.append(f"{label}: the prompt uses {named.group(1)}, but the title has no link to its README")
            continue
        if skill not in skill_readmes:
            problems.append(f"{label}: the linked skill does not exist: {skill}")
            continue
        own = prompts(skill_readmes[skill])
        if any(body == candidate for _, _, candidate in own):
            continue
        if not own:
            problems.append(f"{label}: the README of skills/{skill} has no prompts")
            continue
        closest = max(own, key=lambda item: difflib.SequenceMatcher(None, body, item[2]).ratio())
        diff = "\n".join(difflib.unified_diff(closest[2].splitlines(), body.splitlines(),
                                              f"skills/{skill} README '{closest[0]}'", f"package README '{label}'",
                                              lineterm="", n=0))
        problems.append(f"{label}: differs from the README of skills/{skill}; closest prompt:\n{diff}")
    return problems


def load_skill_readmes() -> dict[str, str]:
    result = {}
    for skill_file in (PACKAGE / "skills").glob("*/SKILL.md"):
        folder = skill_file.parent
        readme = folder / "README.md"
        result[folder.name] = readme.read_text(encoding="utf-8") if readme.is_file() else ""
    return result


class ReadmePromptTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.package = (PACKAGE / "README.md").read_text(encoding="utf-8")
        cls.skills = load_skill_readmes()

    def test_step_prompts_match_skill_readmes(self):
        problems = mismatches(self.package, self.skills)
        if problems:
            self.fail("\n\n" + "\n\n".join(problems))

    def test_every_skill_appears_in_the_steps(self):
        linked = {skill for _, skill, _ in steps(self.package)}
        self.assertEqual(set(self.skills) - linked, set(), "these skills are missing from the steps in the package README")

    def test_every_numbered_prompt_is_parsed_and_in_order(self):
        found = steps(self.package)
        self.assertEqual(len(found), len(STEP_LINE.findall(section(self.package))),
                         "a numbered entry has the wrong format and was not checked")
        expected, previous = [], -1
        for label, _, _ in found:
            step = int(STEP_LABEL.fullmatch(label).group(1))
            number = 1 if step != previous else expected[-1][1] + 1
            expected.append((step, number))
            previous = step
        actual = [tuple(map(int, STEP_LABEL.fullmatch(label).groups()[:2])) for label, _, _ in found]
        self.assertEqual(actual, expected, "numbering is not continuous")
        self.assertEqual([step for step, _ in actual], sorted(step for step, _ in actual), "steps are out of order")

    def test_every_skill_readme_has_its_own_prompts(self):
        for skill, text in sorted(self.skills.items()):
            with self.subTest(skill=skill):
                own = prompts(text)
                self.assertTrue(own, "README has no 'Example Prompts' section or no prompts in it")
                labels = [label for label, _, _ in own]
                self.assertEqual(len(labels), len(set(labels)), "duplicate prompt titles")
                for label, _, body in own:
                    self.assertIn(f"Use `{skill}`", body, f"'{label}' does not say that it uses this skill")


class MismatchDetectionTests(unittest.TestCase):
    """The checks must fail when they should."""

    SKILL = {"demo-skill": f"{SECTION}\n\n**Do one thing**\n\n```text\nUse `demo-skill` to read the material.\nStop when done.\n```\n\n## Other\n"}

    def package(self, body: str, link: str = " \u00b7 [`demo-skill`](skills/demo-skill/README.md#example-prompts)") -> str:
        return f"{SECTION}\n\n### Step 1: Example\n\n**1.1 Example** (as needed){link}\n\n```text\n{body}\n```\n\n## Other\n"

    def test_identical_prompt_passes(self):
        self.assertEqual(mismatches(self.package("Use `demo-skill` to read the material.\nStop when done."), self.SKILL), [])

    def test_changed_wording_is_reported_with_the_differing_line(self):
        [problem] = mismatches(self.package("Use `demo-skill` to read the material.\nThen continue."), self.SKILL)
        self.assertIn("1.1 Example", problem)
        self.assertIn("-Stop when done.", problem)
        self.assertIn("+Then continue.", problem)

    def test_missing_link_and_unknown_skill_are_reported(self):
        [missing] = mismatches(self.package("Use `demo-skill` to read the material.", link=""), self.SKILL)
        self.assertIn("no link", missing)
        [unknown] = mismatches(self.package("Use `demo-skill` to read the material."), {})
        self.assertIn("does not exist", unknown)


if __name__ == "__main__":
    unittest.main()
