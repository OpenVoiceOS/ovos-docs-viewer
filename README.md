# ovos-docs-viewer
<!-- agent-hint
covers: what the viewer does, the install command, the start command and the documentation keys
source: ovos_docs_viewer/ovos_docs.py, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

`ovos-docs-viewer` is a terminal application that shows [OpenVoiceOS](https://github.com/OpenVoiceOS) documentation. It downloads Markdown files from GitHub and keeps them in a local cache. A file tree is on the left, and a Markdown viewer is on the right.

![Screenshot of ovos-docs-viewer](https://github.com/JarbasHiveMind/HiveMind-community-docs/assets/33701864/3f241128-3dd3-47ef-857c-722e560328e9)

## Install

```bash
uv pip install --prerelease=allow ovos-docs-viewer
```

The stable release on PyPI stops with an error on a first launch, so install the prerelease.

## Start

Give one documentation key as the argument.

```bash
ovos-docs-viewer technical
```

The keys are `skills`, `technical`, `messages`, `hivemind`, `architecture`, `live-status`, `raspOVOS` and `installer`. Press `q` to quit.

The first launch needs internet access. It downloads every documentation set, not only the one that you name.

## Documentation

| Page | What you get there |
|---|---|
| [Documentation index](docs/index.md) | All pages of this repository, in reading order |
| [Documentation sets](docs/documentation-sets.md) | What each key shows and where the files come from |
| [Use the viewer](docs/viewer.md) | The screen, the keys and the error messages |
| [Cache and refresh](docs/cache.md) | Where the files are, `--refresh` and offline use |
| [OVOS technical manual: docs viewer](https://openvoiceos.github.io/beta-technical-manual/docs-viewer/) | The viewer in the context of OpenVoiceOS |

## License

Apache-2.0. See [LICENSE](LICENSE).
