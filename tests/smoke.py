"""Offline release smoke test. Run as `python -m tests.smoke` or via stdin."""
import argparse
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory

os.environ["TOKEN"] = "offline-smoke-test"

import jukebox


def restore_state():
    jukebox.music_queues.clear()
    jukebox.load_state()
    queue = jukebox.get_queue(123)
    assert (queue.volume, queue.loop_mode, queue.notify_mode) == (0.42, "song", "off")
    assert [song["title"] for song in queue.queue] == ["Test song"]


def save_state(state):
    assert {"play", "skip", "queue"} <= {
        command.name for command in jukebox.bot.tree.get_commands()
    }
    queue = jukebox.get_queue(123)
    queue.loop_mode, queue.notify_mode = "song", "off"
    queue.set_volume(0.15)
    queue.add(
        jukebox.build_song_info(
            {"title": "Test song", "url": "https://example.com/song", "duration": 1, "uploader": "Test artist"},
            jukebox.RequesterRef(456),
        )
    )
    jukebox.save_state()
    assert json.loads(state.read_text())["guilds"]["123"]["volume"] == 0.15
    queue.set_volume(0.42)
    jukebox.save_state()  # Exercise replacement, not only initial creation.
    assert json.loads(state.read_text())["guilds"]["123"]["volume"] == 0.42


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--test-state-file", type=Path, help="Dedicated state path for CI")
    parser.add_argument("--restore", action="store_true", help="Read an earlier CI snapshot")
    args = parser.parse_args()

    if args.test_state_file is None:
        if args.restore:
            parser.error("--restore requires --test-state-file")
        with TemporaryDirectory(prefix="jukebox-smoke-") as directory:
            state = Path(directory) / "state.json"
            jukebox.STATE_FILE = str(state)
            save_state(state)
            restore_state()
        return

    state = args.test_state_file
    jukebox.STATE_FILE = str(state)
    if args.restore:
        restore_state()
    else:
        # An explicit path must still be a new test file, not a live snapshot.
        if state.exists() or state.is_symlink():
            parser.error("--test-state-file already exists")
        save_state(state)


if __name__ == "__main__":
    main()
