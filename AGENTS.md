# ovos-docs-viewer

A terminal application (Click and Textual) that downloads OpenVoiceOS documentation from GitHub and shows it.

## Map

| Path | Content |
|---|---|
| `ovos_docs_viewer/ovos_docs.py` | All the code: source URLs, downloads, cache, Textual app, command |
| `ovos_docs_viewer/version.py` | The version. The release workflows write it; do not edit it |
| `test/test_ovos_docs.py` | Tests for the download, cache and command behaviour |
| `test/conftest.py` | Local HTTP server fixture and ZIP builders |
| `pyproject.toml` | Metadata, dependencies and the `ovos-docs-viewer` script |
| `docs/` | User documentation; `docs/check_examples.py` compares it with the code |
| `.github/workflows/` | Build tests, PR labels, alpha release, stable release |

## Test

`.github/workflows/build_tests.yml` calls the reusable `build-tests.yml` of `OpenVoiceOS/gh-automations`. That workflow builds the package, installs the wheel and runs `pytest test -v`. To do the same in a clone:

```bash
uv venv .venv
uv build
uv pip install --python .venv/bin/python --prerelease=allow dist/*.whl pytest
.venv/bin/pytest test -v
```

Keep one wheel in `dist/`. The repository has no lint workflow.

Check the documentation tables against the code:

```bash
python3 docs/check_examples.py
```

## Rules that the tests enforce

- A cached set is not downloaded again. `live-status` is downloaded on each run.
- `--refresh` does not download the other cached sets again, with the exception of `live-status`.
- A failed download uses the cached copy. With no cached copy, `download_docs` raises a one-line `ClickException` that names the URL.
- A folder that an interrupted run left empty does not count as cached.
- Concurrent downloads of one ZIP set leave one tree and no temporary folder.
- An unknown documentation key fails without a traceback.
- A set whose Markdown is at the repository root needs an entry in `DOCS_SUBDIR`.

Tests replace `xdg_data_home`, `DOCS_URLS` and `SKILLS`, and use a local HTTP server. A test must not reach the network or the real cache.

`download_skills` takes each file name from the part of the URL after `https://github.com/OpenVoiceOS/`. A skill from another organisation needs a change there.

## Releases

A merged PR to `dev` publishes an alpha (`release_workflow.yml`). A PR that changes only documentation publishes none.

For that rule, documentation is the pages and images in `docs/`. The Markdown files at the root are also documentation, but the changelog, licence and notice files are not. The script `docs/check_examples.py` is not documentation, so a change to it publishes an alpha. The rule is in `scripts/docs_only.py` of `OpenVoiceOS/gh-automations`.

A push to `master` publishes the stable release (`publish_stable.yml`). Use conventional commit titles. The workflow `conventional-label.yaml` labels each PR from its title.
