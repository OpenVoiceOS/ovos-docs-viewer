# Use the viewer
<!-- agent-hint
covers: the screen layout, the keys and the messages of the viewer
source: ovos_docs_viewer/ovos_docs.py (Documentation, FilteredDirectoryTree, download_docs)
generated: no
verify: python3 docs/check_examples.py
see: cache.md
-->

This page shows how to read a documentation set and what the messages mean.

```bash
ovos-docs-viewer hivemind
```

1. Wait for the downloads to finish. The terminal shows one line for each set and each skill README.
2. Select a file in the tree on the left. The page opens on the right.
3. Press `q` to quit.

## Screen

The screen has a header, a file tree, a Markdown viewer and a footer. The file tree uses 20% of the width. It shows folders and files with the `.md` extension. It hides each name that starts with a dot.

The file tree has the focus when the viewer starts. The viewer hides the table of contents when you open a file.

![Screenshot of ovos-docs-viewer](https://github.com/user-attachments/assets/53f52149-e775-4f31-aafb-d344c339cd17)

![Screenshot of ovos-docs-viewer](https://github.com/user-attachments/assets/bfa37d5d-bb41-4c00-b81f-ca6b112c0b60)

![Screenshot of ovos-docs-viewer](https://github.com/user-attachments/assets/5354d95f-744b-4886-b830-46f8b388b017)

## Keys

| Key | Action |
|---|---|
| Up and down arrows | Move in the file tree |
| `Enter` | Open the selected file or folder |
| `q` | Quit |

The arrow keys and `Enter` come from the file tree of the [Textual](https://textual.textualize.io/) library.

## Messages

| Message | Meaning |
|---|---|
| `launching viewer...` | The command started. |
| `downloading: <url>` | The viewer requests this file. |
| `already cached, skipping (use --refresh to re-download): <name>` | The viewer uses the copy in the cache. |
| `download failed, using the cached copy: <name> (<error>)` | The request failed, and an older copy is available. |
| `failed to download <url>: <error>` | The request failed, and the cache has no copy. The command stops. |
| `failed to create <folder>: <error>` | The viewer cannot make the cache folder. The command stops. |
| `Unable to load file: <path>` | The selected file is not there. The viewer closes. |

For any other error on a file, the header shows `ERROR:` and the error text, and the viewer stays open.

A failed download with no cached copy stops the command, even for a set that you did not name. See [Cache and refresh](cache.md#first-launch).

---
[← Prev](documentation-sets.md) · [Home](index.md) · [Next →](cache.md)
