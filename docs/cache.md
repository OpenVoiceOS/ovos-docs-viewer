# Cache and refresh
<!-- agent-hint
covers: the cache folder, when the viewer downloads, --refresh and offline use
source: ovos_docs_viewer/ovos_docs.py (download_docs, download_skills)
generated: no
verify: python3 docs/check_examples.py
see: documentation-sets.md
-->

This page says where the files are and when the viewer downloads them again.

```bash
ovos-docs-viewer technical --refresh
```

This command downloads the `technical` set again and then opens it.

## Cache folder

The files are in `$XDG_DATA_HOME/ovos_docs`. The folder is `~/.local/share/ovos_docs` when `XDG_DATA_HOME` is not set, is empty or is not an absolute path.

```text
ovos_docs/
├── skills/docs/<repository>.md
├── technical/docs/
├── messages/docs/
├── hivemind/docs/
├── architecture/
├── live-status/docs/live-status.md
├── raspOVOS/docs/raspOVOS.md
└── installer/docs/installer.md
```

For a ZIP archive, the viewer extracts the full repository into the folder of the key.

## First launch

Each launch checks every set, whatever key you name. It downloads each set and each skill README that is not in the cache. Thus the first launch downloads all of them.

The command stops with an error when one download fails and the cache has no copy of that file. An HTTP error status is a failed download.

```mermaid
flowchart TD
    A[Check one file or set] --> B{Request needed?}
    B -- no --> E[Use the cached copy]
    B -- yes --> C{Download succeeds?}
    C -- yes --> D[Replace the cached copy]
    C -- no --> F{Cached copy?}
    F -- yes --> E
    F -- no --> G[Stop with an error]
```

The viewer makes a request when the file is not in the cache. It also makes a request for the set that you give to `--refresh`, and for `live-status` on each launch.

## Refresh

A cached set does not update by itself. `live-status` is the exception.

Use `--refresh` to download the set that you name again. The other sets keep their cache. With the `skills` key, `--refresh` downloads each skill README again.

The viewer replaces the old copy only after the new download succeeds. It writes each download to a temporary place first, so an interrupted download does not leave a partial page.

## Offline use

The viewer starts without internet access when the cache holds every set and every skill README. It tries to download `live-status`, and uses the cached copy when the request fails.

To remove the full cache, delete the `ovos_docs` folder. The next launch downloads all sets again.

---
[← Prev](viewer.md) · [Home](index.md)
