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
SECTION = "## 自然语言提示词"
PROMPT = re.compile(r"^\*\*(?P<label>[^*\n]+)\*\*(?P<rest>[^\n]*)\n\n```text\n(?P<body>.*?)\n```", re.M | re.S)
STEP_LABEL = re.compile(r"(\d+)\.(\d+) (.+)")
STEP_LINE = re.compile(r"^\*\*\d+\.\d+ ", re.M)
LINK = re.compile(r"\[`([a-z-]+)`\]\(skills/([a-z-]+)/README\.md#自然语言提示词\)")
USED_SKILL = re.compile(r"使用 `([a-z-]+)`")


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
                problems.append(f"{label}：提示词用到 {named.group(1)}，但标题后没有指向它的 README 的链接")
            continue
        if skill not in skill_readmes:
            problems.append(f"{label}：链接的 skill 不存在：{skill}")
            continue
        own = prompts(skill_readmes[skill])
        if any(body == candidate for _, _, candidate in own):
            continue
        if not own:
            problems.append(f"{label}：skills/{skill} 的 README 里没有提示词")
            continue
        closest = max(own, key=lambda item: difflib.SequenceMatcher(None, body, item[2]).ratio())
        diff = "\n".join(difflib.unified_diff(closest[2].splitlines(), body.splitlines(),
                                              f"skills/{skill} README「{closest[0]}」", f"包 README「{label}」",
                                              lineterm="", n=0))
        problems.append(f"{label}：和 skills/{skill} 的 README 不一致，最接近的一条差异如下\n{diff}")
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
        self.assertEqual(set(self.skills) - linked, set(), "这些 skill 没有出现在包 README 的步骤里")

    def test_every_numbered_prompt_is_parsed_and_in_order(self):
        found = steps(self.package)
        self.assertEqual(len(found), len(STEP_LINE.findall(section(self.package))),
                         "有编号的条目格式不对，没有被检查到")
        expected, previous = [], -1
        for label, _, _ in found:
            step = int(STEP_LABEL.fullmatch(label).group(1))
            number = 1 if step != previous else expected[-1][1] + 1
            expected.append((step, number))
            previous = step
        actual = [tuple(map(int, STEP_LABEL.fullmatch(label).groups()[:2])) for label, _, _ in found]
        self.assertEqual(actual, expected, "编号不连续")
        self.assertEqual([step for step, _ in actual], sorted(step for step, _ in actual), "步骤顺序不对")

    def test_every_skill_readme_has_its_own_prompts(self):
        for skill, text in sorted(self.skills.items()):
            with self.subTest(skill=skill):
                own = prompts(text)
                self.assertTrue(own, "README 缺少“自然语言提示词”一节或其中没有提示词")
                labels = [label for label, _, _ in own]
                self.assertEqual(len(labels), len(set(labels)), "提示词标题重复")
                for label, _, body in own:
                    self.assertIn(f"使用 `{skill}`", body, f"「{label}」没有写明使用本 skill")


class MismatchDetectionTests(unittest.TestCase):
    """The checks must fail when they should."""

    SKILL = {"demo-skill": f"{SECTION}\n\n**做一件事**\n\n```text\n使用 `demo-skill`，读资料。\n做完就停。\n```\n\n## 其他\n"}

    def package(self, body: str, link: str = " · [`demo-skill`](skills/demo-skill/README.md#自然语言提示词)") -> str:
        return f"{SECTION}\n\n### Step 1：示例\n\n**1.1 示例**（按需）{link}\n\n```text\n{body}\n```\n\n## 其他\n"

    def test_identical_prompt_passes(self):
        self.assertEqual(mismatches(self.package("使用 `demo-skill`，读资料。\n做完就停。"), self.SKILL), [])

    def test_changed_wording_is_reported_with_the_differing_line(self):
        [problem] = mismatches(self.package("使用 `demo-skill`，读资料。\n做完继续。"), self.SKILL)
        self.assertIn("1.1 示例", problem)
        self.assertIn("-做完就停。", problem)
        self.assertIn("+做完继续。", problem)

    def test_missing_link_and_unknown_skill_are_reported(self):
        [missing] = mismatches(self.package("使用 `demo-skill`，读资料。", link=""), self.SKILL)
        self.assertIn("没有指向", missing)
        [unknown] = mismatches(self.package("使用 `demo-skill`，读资料。"), {})
        self.assertIn("不存在", unknown)


if __name__ == "__main__":
    unittest.main()
