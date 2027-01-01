# Second Brain Ingest Link

Queue an HTTP or HTTPS link as a timestamped Markdown file from KDE Plasma 6.
The Python executable embeds the Qt Quick dialog. The desktop entry uses the
system bookmark-new icon. No separate assets, pip packages, Obsidian plugins
or background services beyond the desktop dependencies are needed to capture.
Processing or archiving the queue is a separate workflow.

## Requirements

Use Python 3.10+, Plasma with Klipper running, a notification service,
`qdbus6`, `qml6`, Qt Quick Controls and Layouts, the KDE desktop controls
style, and `notify-send`. On Arch Linux with Plasma installed, the additional
packages are `qt6-tools qt6-declarative qqc2-desktop-style libnotify`.
Other distributions may split QML modules into separate packages.

## Install and update

From this directory as your normal desktop user, run

```sh
command -v python3 qdbus6 qml6 notify-send
python3 smoke_test.py
python3 install.py
```

The installer copies the executable to `~/.local/bin/second-brain-ingest-link`
and renders `second-brain-ingest-link.desktop.in` with the absolute executable
path in `~/.local/share/applications/second-brain-ingest-link.desktop`.
It assumes the standard user applications directory and refuses existing files.
Keep edits in this project. Back up any installed edits first, then run
`python3 install.py --update` to replace both installed files after updating
the source. Neither command edits shortcut settings.

## Destination and shortcut

The default is `~/Documents/Obsidian/DELUXE_VAULT/DROP ZONE/Ingest Second Brain`,
inside the Obsidian vault. The folder is created on save. Any other folder
works too, inside or outside a vault. To change it for one run, use

```sh
SECOND_BRAIN_INGEST_DIR="$HOME/Notes/Incoming" ~/.local/bin/second-brain-ingest-link
```

For a persistent Plasma setting, put the following in a dedicated file such
as `~/.config/plasma-workspace/env/second-brain-ingest-link.sh` (create the
directory if needed), then log out and back in. Use an absolute destination.

```sh
export SECOND_BRAIN_INGEST_DIR="$HOME/Notes/Incoming"
```

In System Settings → Keyboard → Shortcuts, find **Second Brain Ingest Link**
and assign **Ctrl+Alt+L**. If the hidden launcher is absent, use Add New →
Command or Script and enter the full absolute path to the installed executable.
Use only one binding and check for conflicts. The original KDE mapping for
the supplied launcher is shown here for reference. A newly created command
can have a different identifier.

```ini
[services][second-brain-ingest-link.desktop]
_launch=Ctrl+Alt+L
```

## Capture and verify

Copy a link, press Ctrl+Alt+L, check the URL, select watched or reviewed
status, optionally add context, and choose **Queue Link**. Esc or Cancel
discards it. A success notification follows the write. Check the newest
Markdown file for the URL, source type, watched flag, local timestamp and
context. Links and notes appear in plaintext on disk and in notifications.
Avoid sensitive URLs and private notes on shared desktops.

The smoke test uses a temporary home, fake clipboard and notifications, and
real offscreen QML. It tests installation and update, cancellation, missing
and malformed results, and both default and custom output. It also validates
the launcher if `desktop-file-validate` is installed. Live key handling and
notification display require a desktop session.

## Troubleshooting

- No dialog? Run the installed executable from a terminal. Check command
  availability, executable permissions, Qt imports and the shortcut assignment.
- Empty input? Check Klipper or paste the URL into the dialog.
- Dialog error? The script forces Qt logging to stderr for the QML child so
  it can read the result without a terminal. Check for Qt logging rules
  suppressing QML debug messages. Closing the window without an explicit
  Cancel may also report a missing result.
- No file? Check destination permissions, the Plasma session environment,
  and any external process that moves queued files. A terminal-only export
  does not change the running desktop session.

## License

KDE Link Saver is licensed under the [MIT License](LICENSE).
