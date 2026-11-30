"""Offline release smoke test. Run as `python -m tests.smoke` or via stdin."""
import json
import os
from pathlib import Path
import sys

os.environ.setdefault("TOKEN", "offline-smoke-test")

import jukebox


def main():
    state = Path(jukebox.STATE_FILE)
    if sys.argv[1:] == ["restore"]:
        jukebox.load_state()
        queue = jukebox.get_queue(123)
        assert (queue.volume, queue.loop_mode, queue.notify_mode) == (
            0.42, "song", "off"
        )
        assert [song["title"] for song in queue.queue] == ["Test song"]
        return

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


if __name__ == "__main__":
    main()
