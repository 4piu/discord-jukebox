# Jukebox Discord Music Bot

A Discord music bot.

100% vibe coding, 0% effort. 

## Table of Contents

- [Features](#features)
- [Quick Start](#quick-start)
- [Available Commands](#available-commands)
- [Queue Priority System](#queue-priority-system)
- [Supported Sources](#supported-sources)
- [Authentication with Cookies](#authentication-with-cookies)
- [Permissions Required](#permissions-required)
- [Notes](#notes)
- [Docker Deployment Guide](docs/docker.md)

## Features

- **Modern Slash Commands** - All commands use Discord's `/` syntax with auto-complete
- **Control Buttons** - Every now-playing card carries playback buttons (⏮️ ⏯️ ⏭️ / 🔁 🔂 ↪️), so no typing needed for the common actions
- **Auto-Leave / Auto-Pause** - Pauses (and later leaves) voice when left alone in the channel, so an empty room doesn't keep streaming
- **Persistent Queue** - Each guild's queue, loop/notify mode, and volume survive a restart (session-scoped `/history` and mid-song position are not persisted)
- Play music from YouTube, SoundCloud, and other supported platforms
- Advanced queue system with flexible positioning
- Playlist support
- Full playback controls (play, pause, resume, stop, skip)
- Volume control
- Queue management (view, clear, move, remove)
- Immediate playback with `playnow` command

## Quick Start

For container setup, see the [Docker Deployment Guide](docs/docker.md). For local configuration, see the [environment variable reference](docs/docker.md#environment-variables).

1. **Start the bot**: Install Python 3.14, uv, FFmpeg and Opus. Install [Deno](https://docs.deno.com/runtime/getting_started/installation/) for YouTube. Set `TOKEN` in `.env` and run `./start.sh` (or `uv run --locked python jukebox.py`).
2. **Join a voice channel** in Discord
3. **Type `/play`** and Discord will show the command with auto-complete
4. **Enter a song name or URL** 
5. **The bot joins automatically** and starts playing!

## Available Commands

All commands use Discord's modern slash command system (`/`):

### 🎵 **Music Control**
- `/play <song>` - Play or queue a song
- `/playnext <song>` - Add song to play next in queue
- `/playnow <song>` - Skip current song and play immediately
- `/skip` - Skip current song
- `/previous` - Go back and play the previously played song (restarts the current song if there is no history)
- `/stop` - Stop and clear queue
- `/pause` / `/resume` - Pause/resume playback
- `/loop <queue|song|off>` - Set the loop mode (default: queue, so music keeps going)

### 📋 **Queue Management**
- `/queue` - Show current queue with position numbers
- `/history` - Show songs played this voice session (cleared when the bot leaves voice)
- `/move <from> <to>` - Move songs between positions
- `/remove <position>` - Remove song from specific position
- `/shuffle` - Randomly shuffle the current queue
- `/clear` - Clear entire queue

### 🔧 **Bot Control**
- `/join` - Join your voice channel
- `/leave` - Leave voice channel
- `/volume <0-100>` - Set playback volume
- `/nowplaying` - Show current song info
- `/notifications <on|mute|off>` - Control automatic now-playing announcements (default: mute)

## Queue Priority System

- **`/play`** - Adds to end of queue (normal requests)
- **`/playnext`** - Adds to front of queue (higher priority)
- **`/playnow`** - Plays immediately (urgent/emergency)

## Supported Sources

The bot supports any source that yt-dlp can handle, including:
- YouTube
- SoundCloud
- Bandcamp
- And many more

## Authentication with Cookies

For workaround CAPTCHA or accessing private playlists, you can provide a cookies file:

1. **Export cookies** from your browser using a browser extension (like "Get cookies.txt")
2. **Save the file** as `cookies.txt` 
3. **Set the environment variable**: `COOKIES_FILE=/path/to/cookies.txt` (path inside container)
4. **With Docker**: Mount the file into the container using [Docker Run](docs/docker.md#option-1-docker-run) or [Docker Compose](docs/docker.md#option-2-docker-compose)

**Note**: Keep your cookies file secure and don't share it, as it contains your authentication information.

**See also:** [yt-dlp Wiki: Extractors](https://github.com/yt-dlp/yt-dlp/wiki/Extractors#exporting-youtube-cookies)

## Permissions Required

Your bot needs the following Discord permissions:

__OAuth2__:
- bot

__Bot__:
- Connect
- Speak
- Send Messages
- Read Message History

## Notes

- The bot will automatically join your voice channel when you use the `/play` command
- Configurable playlist item limit (default 50)
- The bot requires ffmpeg to be installed on the system
- The bot requires the Opus codec library (libopus) to be installed on the host for voice playback
