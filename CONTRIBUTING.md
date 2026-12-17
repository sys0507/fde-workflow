# Maintenance and Feedback

This repository is maintained by its owner. See [LICENSE](LICENSE) for rights; code contributions are not accepted without a separate permission agreement.

Reports of reproducible problems are welcome. Leave out customer data, personal information and secrets, and include:

- the edition (`en` or `zh-CN`) and version (see [VERSION](VERSION) or the release name)
- operating system, Python version, and the Agent host (Codex or Claude Code)
- what you asked or ran, what you expected, and what happened

## For Maintainers

- The two editions do not synchronize automatically. A change to one must be repeated in the other; in the English edition, templates, validators and tests use English headings and field names and must change together.
- Run both test suites before committing: `python3 en/scripts/run_tests.py` and `python3 zh-CN/scripts/run_tests.py`, then `python3 scripts/check_repo.py`.
- Record the change in [CHANGELOG.md](CHANGELOG.md) and raise [VERSION](VERSION).
- To release, push a tag `v<VERSION>`. The release workflow runs the tests, builds `fde-workflow-en.zip` and `fde-workflow-zh-CN.zip` with `scripts/build_release.py`, and attaches them to a GitHub release.
