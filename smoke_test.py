"""Exercise the real QML runtime offscreen with no desktop or real clipboard."""
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

source = Path(__file__).resolve().parent
qml = shutil.which("qml6")
if not qml:
    sys.exit("qml6 is required")

with tempfile.TemporaryDirectory() as tmp:
    home = Path(tmp) / "test home"
    home.mkdir()
    env = dict(HOME=str(home), PATH=f"{tmp}:/usr/bin:/bin", TMPDIR=tmp,
               QT_QPA_PLATFORM="offscreen", QT_QUICK_BACKEND="software",
               DBUS_SESSION_BUS_ADDRESS="unix:path=/nonexistent-test-bus",
               REAL_QML=qml)

    def run(*args, **extra):
        return subprocess.run(args, env={**env, **extra}, timeout=10,
                              start_new_session=True, capture_output=True,
                              stdin=subprocess.DEVNULL, text=True)

    install = [sys.executable, source / "install.py"]
    run(*install).check_returncode()
    assert run(*install).returncode != 0
    run(*install, "--update").check_returncode()
    binary = home / ".local/bin/second-brain-ingest-link"
    desktop = home / ".local/share/applications/second-brain-ingest-link.desktop"
    assert f'Exec="{binary}"' in desktop.read_text()
    assert binary.read_bytes() == (source / binary.name).read_bytes()
    if shutil.which("desktop-file-validate"):
        run("desktop-file-validate", desktop).check_returncode()

    def stub(name, code):
        path = Path(tmp) / name
        path.write_text("#!" + sys.executable + "\nimport os, sys, pathlib\n" + code)
        path.chmod(0o700)

    stub("qdbus6", 'print("https://example.invalid/demo")')
    stub("notify-send", 'pathlib.Path(os.environ["HOME"], "message").write_text(sys.argv[5])')
    stub("qml6", r'''
path = pathlib.Path(sys.argv[-1])
timer = "Timer { interval: 100; running: true; onTriggered: { " + os.environ["ACTION"] + " } }"
path.write_text(path.read_text().replace("id: win", "id: win\n" + timer, 1))
os.execv(os.environ["REAL_QML"], sys.argv)
''')
    queue = home / "Documents/Obsidian/DELUXE_VAULT/DROP ZONE/Ingest Second Brain"
    message = home / "message"
    for action in ["win.cancel()", "Qt.quit()", 'console.log("RESULT_JSON:bad"); Qt.quit()']:
        run(binary, ACTION=action).check_returncode()
        assert not queue.exists()
        if action == "win.cancel()":
            assert not message.exists()
        else:
            assert "Dialog Error" in message.read_text()
            message.unlink()
    for target, options in [(queue, {}), (home / "custom", {"SECOND_BRAIN_INGEST_DIR": str(home / "custom")})]:
        run(binary, ACTION='watchedYes.checked=true; noteField.text="Test note"; win.submit()', **options).check_returncode()
        note, = target.glob("*.md")
        assert all(field in note.read_text() for field in [
            "type: ingested-link", "url: https://example.invalid/demo", "source_type: web",
            "watched: true", "captured_at:", "## Context\n\nTest note"])
        assert "Queued for Second Brain" in message.read_text()
        message.unlink()
print("Install, update, cancellation, errors and both capture destinations passed.")
