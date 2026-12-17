# Reference Methods and What Was Adopted

These open-source methods were reviewed and explain the design. They are not runtime dependencies; this skill does not require installing or calling them.

| Reference | What is adopted | How this skill uses it |
| --- | --- | --- |
| [Superpowers / brainstorming](https://github.com/obra/superpowers/blob/main/skills/brainstorming/SKILL.md) | concrete situations, step-by-step questions, restating the understanding | the conversation helps the FDE understand the business and stops at the material |
| [Matt Pocock / grilling](https://github.com/mattpocock/skills/blob/main/skills/productivity/grilling/SKILL.md) | dependencies between questions, looking up available facts first | upstream gaps come first; not every branch is exhausted |
| [Matt Pocock / domain-modeling](https://github.com/mattpocock/skills/blob/main/skills/engineering/domain-modeling/SKILL.md) | clarifying terms and relations | terms go into the business texts; no architecture decision document by default |
| [Dean Peters / problem-framing-canvas](https://github.com/deanpeters/Product-Manager-Skills/blob/main/skills/problem-framing-canvas/SKILL.md) | checking assumptions, people involved and consequences | the FDE's first analysis is not presented as customer validation |
| [Dean Peters / workshop-facilitation](https://github.com/deanpeters/Product-Manager-Skills/blob/main/skills/workshop-facilitation/SKILL.md) | using existing context, guidance and recovery after interruption | no mandatory mode or number of questions |
| [PM Skills / interview-script](https://github.com/phuryn/pm-skills/blob/main/pm-product-discovery/skills/interview-script/SKILL.md) | focus on actual work, no leading questions | used to coach the FDE and find gaps, not to simulate customer answers |
| [BMad / advanced-elicitation](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/skills/bmad-advanced-elicitation/SKILL.md) | looking at a draft from another angle for assumptions and omissions | reviewed as needed, without its method menu or development process |
| [Oh My Codex / deep-interview](https://github.com/Yeachan-Heo/oh-my-codex/blob/main/plugins/oh-my-codex/skills/deep-interview/SKILL.md) | key unknowns first, stopping at the right time | judged by business content and evidence, without a model score as a gate |
| [GitHub Spec Kit / clarify](https://github.com/github/spec-kit/blob/main/templates/commands/clarify.md) | choosing questions by impact and explaining why | adapted to business exploration; no software spec has to exist |

The output structure was designed independently from this project's reading convention "index -> customer requirements / business agreements / communication records -> source and entry" and is built into `output-contract.md`. No playground template, renderer or procedure was copied.

Upstream main branches change. Later revisions check the necessary originals for actual deviations; a local adaptation is not replaced automatically because upstream changed.
