# Documentation sets
<!-- agent-hint
covers: each documentation key, its download URL and the folder that the file tree shows
source: ovos_docs_viewer/ovos_docs.py (DOCS_URLS, DOCS_SUBDIR, SKILLS)
generated: no
verify: python3 docs/check_examples.py
see: cache.md
-->

This page says what each key of `ovos-docs-viewer` shows and where the files come from.

```bash
ovos-docs-viewer architecture
```

The argument must be one of the keys in the table. Type it exactly as the table gives it. The command rejects any other value with a usage error. `ovos-docs-viewer --help` prints the list of keys.

## Keys

| Key | Content | Download URL | Folder in the cache |
|---|---|---|---|
| `skills` | README files of OVOS skills | one URL for each skill, see [Skill READMEs](#skill-readmes) | `skills/docs` |
| `technical` | The OVOS technical manual | `https://github.com/OpenVoiceOS/ovos-technical-manual/archive/refs/heads/master.zip` | `technical/docs` |
| `messages` | The bus message specification | `https://github.com/OpenVoiceOS/message_spec/archive/refs/heads/master.zip` | `messages/docs` |
| `hivemind` | The HiveMind community documentation | `https://github.com/JarbasHiveMind/HiveMind-community-docs/archive/refs/heads/master.zip` | `hivemind/docs` |
| `architecture` | The formal OVOS architecture specifications | `https://github.com/OpenVoiceOS/architecture/archive/refs/heads/dev.zip` | `architecture` |
| `live-status` | The uptime status of Open Voice OS services | `https://github.com/OpenVoiceOS/status/raw/refs/heads/master/README.md` | `live-status/docs` |
| `raspOVOS` | The raspOVOS README | `https://github.com/TigreGotico/raspOVOS/raw/refs/heads/master/README.md` | `raspOVOS/docs` |
| `installer` | The ovos-installer README | `https://github.com/OpenVoiceOS/ovos-installer/raw/refs/heads/main/README.md` | `installer/docs` |

For a ZIP archive, the file tree shows the folder in the last column. The `technical`, `messages` and `hivemind` trees show the `docs/` folder of the repository. The `architecture` tree shows the root of the repository, because the specifications are there.

For a single README, the tree shows one file with the name of the key, for example `installer.md`.

## Skill READMEs

The `skills` set holds one file for each of 49 skill repositories. Each file is the `README.md` of the `dev` branch. Its name is the repository name, for example `ovos-skill-weather.md`.

The list of repositories is fixed in the source code. It does not come from the skills that you have installed. This command prints the list from a clone of the repository:

```bash
sed -n "/^SKILLS = \\['/,/\\]\$/p" ovos_docs_viewer/ovos_docs.py
```

The list includes skills that are deprecated. For example, `ovos-skill-youtube` has a deprecation notice in its README, and a media provider plugin replaces it.

---
[← Prev](index.md) · [Home](index.md) · [Next →](viewer.md)
