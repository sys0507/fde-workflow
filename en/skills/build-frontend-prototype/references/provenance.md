# Third-Party Sources and Maintenance

## Emil's Design Method

- Author: Emil Kowalski.
- Upstream: [emilkowalski/skills](https://github.com/emilkowalski/skills).
- Original file: `skills/emil-design-eng/SKILL.md` of the upstream project.
- In this package: [emil-design-eng.md](emil-design-eng.md).
- Version used: copied unchanged on 2026-09-28 from a local installation of this skill. Only the file name changed; the text was not rewritten or replaced with the latest upstream version.
- SHA-256 of the original file: `e71de849347050c2c573c1cf24d742d5a13459557ecffa6e562f08006f46b5b7`.
- The upstream commit of this copy was not confirmed; the latest commit at the time of looking is not claimed as its source.
- License: MIT. The [full license](LICENSE.emil-design-eng.txt) was taken from the [upstream LICENSE](https://github.com/emilkowalski/skills/blob/main/LICENSE) on 2026-09-28 with the author's copyright notice. This notice applies to the included original.

Emil's original keeps its language, examples and wording.

## How the Method Is Used

The main skill settles the goal first, decides page space and interaction by the product design method, then reads Emil and applies suitable principles to component feedback, motion and details. Product process and presentation intent come from the requirement and this discussion, not from a general visual method. With a clear task apply the relevant sections directly; the initial greeting in the original, meant for situations without a request, is not executed.

Code examples in the original are not a verified API of the current component library. Dependency version, official documentation and component source of the project apply. Business facts and user constraints take precedence over general design advice.

## Sources of the Product Design Method

On 2026-09-28, after feedback on prototype pages, the following material from local global skills was reviewed and suitable ideas for an experience prototype were reorganized into [product-design.md](product-design.md). It is an adapted guide of this workflow, not a copy or complete procedure of those skills. The names only identify the sources and need not be accessed after distribution.

| Material | What was adopted |
| --- | --- |
| information architecture and user paths of `product-form-from-backend/SKILL.md` | organize entries by users, objects and actual tasks; make start, handling and business result clear |
| `frontend-design-layer/SKILL.md`, `templates/design-brief.md`, `templates/craft-checklist.md` | layout as a separate design decision: priority of space, permanent content and interaction model, density by task |
| information architecture and App UI in `gstack/plan-design-review/sections/review-sections.md` | distinguish application and marketing pages, organize around work area, navigation and supporting context, check whether stacked cards replaced layout |
| page orientation and design checks of `gstack/design-review/SKILL.md` | check current position, search and operation entries, and working states such as filter, tab and pagination |

Requirements on list size and pagination, division of scrolling, return position and the next step were added from actual feedback as a method for design and review. They are not presented as original rules of the sources above.

The integration keeps the overall prototype scope, the HTML default and the review the user asked for. It does not adopt complete back-end contracts, real network simulation, a full administration back end, a fixed number of competitor studies, mandatory double themes, item-by-item approval or a particular animation dependency, and does not require those global skills. Emil's original and its license are unchanged.

## Updates and Distribution

Share the complete `build-frontend-prototype/` folder with this note and the license, without absolute local paths or external symbolic links.

To update Emil's content, compare the upstream change with the version here first, decide on a version, then replace the file and update checksum and source. Do not follow the upstream main branch automatically during installation. Maintain the workflow and the third-party method separately, and do not write customer requirements into the general method.
