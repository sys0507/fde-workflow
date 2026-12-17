# Rights and Third-Party Notices

The original content of this repository (skills, scripts, templates, documentation and the cover image) is publicly visible but grants no open-source or general reuse license; see [LICENSE](LICENSE).

Both editions include third-party skills and method material. These keep their own licenses, and the original license text ships next to each component, in both `en/` and `zh-CN/`:

| Component | Path in each edition | Upstream | License | License file |
|---|---|---|---|---|
| Docling skill | `skills/docling/` | docling-project/docling | MIT | `skills/docling/UPSTREAM-LICENSE` |
| MinerU skill | `skills/mineru/` | opendatalab/MinerU | Apache-2.0 with additional terms (MinerU Open Source License) | `skills/mineru/UPSTREAM-LICENSE` |
| PaddleOCR document parsing skill | `skills/paddleocr-doc-parsing/` | PaddlePaddle/PaddleOCR | Apache-2.0 | `skills/paddleocr-doc-parsing/UPSTREAM-LICENSE` |
| LangExtract usage skill | `skills/langextract-usage/` | google/langextract | Apache-2.0 | `skills/langextract-usage/UPSTREAM-LICENSE` |
| Ontology skills and EvoOntology runtime | `skills/build-ontology/`, `skills/explore-ontology/`, `skills/evolve-ontology/`, `vendor/evoontology/` | ruc-datalab/EvoOntology | MIT | `UPSTREAM-LICENSE` in each skill, `vendor/evoontology/LICENSE` |
| Cytoscape.js (bundled with the ontology viewer) | `vendor/evoontology/evoontology/visualization/vendor/` | cytoscape/cytoscape.js | MIT | `LICENSE.cytoscape.txt` |
| Interface motion guide | `skills/build-frontend-prototype/references/emil-design-eng.md` | emilkowalski/skills | MIT | `LICENSE.emil-design-eng.txt` |
| Methods for existing systems | `vendor/existing-system-methods/mattpocock-skills/`, `superpowers/`, `spec-kit/` | Matt Pocock Skills, obra/superpowers, github/spec-kit | MIT | `LICENSE` in each folder |

Notes:

- **Changes.** Some upstream files were adapted to this package. In the Chinese edition the upstream skills and the motion guide were also translated into Chinese; translated files carry a header comment saying so ("译自上游"). The method originals in `vendor/existing-system-methods/` stay in English in both editions. Pinned upstream versions are recorded in `skills/prepare-business-data/references/upstream-skills.json` and `vendor/existing-system-methods/SOURCES.json`.
- **MinerU.** Its license adds terms to Apache-2.0: an online service offered to third parties must state that it uses MinerU, and above a usage or revenue threshold a separate commercial license is required. Read `skills/mineru/UPSTREAM-LICENSE` before relying on it. The MinerU license is published bilingually upstream, so the English edition also contains its Chinese text.
- **Not distributed.** Python, Docling, MinerU, PaddleOCR, LangExtract and their models, large language models and API services, Codex and Claude Code are external dependencies. They are not part of this repository or its release archives and are governed by their own terms.
- **No customer data.** Examples, fixtures and test data are synthetic.

This inventory records provenance as it is known; it does not assert that any third-party terms beyond the included license texts have been independently verified.
