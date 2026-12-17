<div align="center">

<a href="README.md"><img src="https://img.shields.io/badge/English-current-0f1b3d?style=for-the-badge" alt="English (current)"></a>
<a href="README.zh-CN.md"><img src="https://img.shields.io/badge/%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87-%E5%88%87%E6%8D%A2%E5%88%B0%E4%B8%AD%E6%96%87-2bb5a0?style=for-the-badge" alt="简体中文"></a>

<br><br>

<img src="docs/assets/fde-workflow-cover.jpg" alt="FDE Workflow: from customer needs to tested software. Define, Build, Verify, Deliver. 27 skills for Codex and Claude Code." width="820">

<br>

**27 agent skills that take an enterprise AI project from customer needs to tested, delivered software, for Codex and Claude Code.**

<a href="https://github.com/sys0507/fde-workflow/releases/latest/download/fde-workflow-en.zip"><img src="https://img.shields.io/badge/Download-English%20edition-0f1b3d?style=flat-square&logo=github" alt="Download the English edition"></a>
<a href="https://github.com/sys0507/fde-workflow/releases/latest/download/fde-workflow-zh-CN.zip"><img src="https://img.shields.io/badge/%E4%B8%8B%E8%BD%BD-%E4%B8%AD%E6%96%87%E7%89%88-2bb5a0?style=flat-square&logo=github" alt="下载中文版"></a>
<a href="https://github.com/sys0507/fde-workflow/actions/workflows/checks.yml"><img src="https://github.com/sys0507/fde-workflow/actions/workflows/checks.yml/badge.svg" alt="Checks"></a>
<a href="LICENSE"><img src="https://img.shields.io/badge/license-all%20rights%20reserved-555555?style=flat-square" alt="License: all rights reserved"></a>

</div>

---

An FDE (forward deployed engineer) works inside the customer's business and gets an AI project into real use. FDE Workflow gives a coding Agent a way of working for that role: from one sentence of customer need through alignment, development, verification and delivery to later changes. The skills contain no customer information, brand or logo and fit any project.

**Publicly visible, all rights reserved; no open-source license is granted.** Third-party components keep their own licenses. See [LICENSE](LICENSE) and [NOTICE.md](NOTICE.md).

## Choose an Edition

This repository holds two complete editions of the same package. Each one installs, runs and tests on its own; neither needs the other.

| | English | 简体中文 |
|---|---|---|
| Folder | [`en/`](en/) | [`zh-CN/`](zh-CN/) |
| Full guide | [en/README.md](en/README.md) | [zh-CN/README.md](zh-CN/README.md) |
| Download | [fde-workflow-en.zip](https://github.com/sys0507/fde-workflow/releases/latest/download/fde-workflow-en.zip) | [fde-workflow-zh-CN.zip](https://github.com/sys0507/fde-workflow/releases/latest/download/fde-workflow-zh-CN.zip) |
| Language of the skills and of the documents the Agent writes (PRD, specs, verification records) | English | Chinese |

Install one edition per workspace. Both use the same skill names, so the installer stops if you try to install the second one on top of the first.

The Chinese edition is the one the Agent trials were run on. The English edition is a translation: its scripts, templates, validators and tests were changed together and all automatic tests pass, but the trial cases were not repeated in English.

## What It Does

| Question | How |
|---|---|
| What does the customer actually do? | organize material, ask one question at a time, separate "the customer said" from "we guess" |
| How do we promise the system will work? | write requirements and specs, each with an ID and a basis |
| Which function fulfills the promise? | split into functions and tasks, traceable from requirement to code |
| How do we prove it does? | really run checks and let a script keep the record |

```mermaid
flowchart LR
    Z[Step 0<br/>Install and choose a start] --> A[Step 1<br/>Understand the problem]
    A --> B[Step 2<br/>Write the basis for development]
    B --> C[Step 3<br/>Develop and verify function by function]
    C --> D[Step 4<br/>Deliver]
    D --> E[Customer feedback]
    E -->|back to the step it affects| B
    E -->|affects one function only| C
    C -->|next authorized function| C
```

Only a new project goes through the whole process. Fixing a problem does not mean redoing requirements, board or prototype. The 27 skills, grouped by step, are listed in the [English guide](en/README.md#the-27-skills).

## Quick Start

**1. Prepare**: Python 3.10 or later, and Codex or Claude Code. Commands below use `python3`; on Windows use `py -3` or `python`.

**2. Get the package**: download one of the zip files above and unpack it, or clone the repository:

```bash
git clone https://github.com/sys0507/fde-workflow.git
```

**3. Create a workspace folder** and put customer material into its `Raw/`. For an existing project, use the folder above the project as the workspace.

**4. Install** the edition you want into the workspace:

```bash
python3 fde-workflow/en/scripts/install_skills.py <workspace path>    # from a clone
python3 fde-workflow-en/scripts/install_skills.py <workspace path>    # from the unpacked zip
```

The installer copies or links only the skills and the material they use into `.agents/` (Codex) and `.claude/` (Claude Code), and writes a routing section into the workspace `AGENTS.md`. Nothing from `.git` or the repository root is installed. Options such as `--platform`, `--check` and `--update` are described in the [installation guide](en/README.md#installation).

**5. Start Codex or Claude Code in the workspace** and describe your situation in your own words:

> I have notes from a customer interview. Where do I start?

When you don't know which skill to use, call the entry skill: `$fde-workflow` in Codex, `/fde-workflow` in Claude Code.

## Repository Layout

```text
fde-workflow/
├── README.md              this page (English)
├── README.zh-CN.md        this page (Chinese)
├── en/                    English edition: skills/, vendor/, scripts/, README.md
├── zh-CN/                 Chinese edition, same structure
├── docs/assets/           cover image
├── scripts/               repository checks and release packaging
├── .github/workflows/     CI and release
├── LICENSE · NOTICE.md · SECURITY.md · CONTRIBUTING.md
└── CHANGELOG.md · VERSION
```

## Tests

Each edition has its own test runner:

```bash
python3 en/scripts/run_tests.py
python3 zh-CN/scripts/run_tests.py
```

CI runs both editions on Ubuntu and Windows, tries an installation into an empty workspace, and builds the release archives. Automatic tests show that scripts, templates and validators work; whether an Agent follows the rules on a real task is reported in the [trial results](en/README.md#trial-results-and-known-limits).

## Related Project

[fde-research](https://github.com/sys0507/fde-research) covers the phase before implementation: discovery, business proposals, technical design and delivery estimation. FDE Workflow takes over when implementation starts.

## Rights and Licenses

The original content of this repository is publicly visible with all rights reserved; see [LICENSE](LICENSE). Third-party skills and methods included in both editions keep their own licenses, listed in [NOTICE.md](NOTICE.md). Read each license before redistribution or commercial use; MinerU in particular has additional terms.
