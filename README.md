# Jukebox Discord Music Bot

A Discord music bot.

100% vibe coding, 0% effort. 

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
4. **With Docker**: Mount the file into the container (see Docker section below)

**Note**: Keep your cookies file secure and don't share it, as it contains your authentication information.

**See also: [yt-dlp Wiki: Extractors](https://github.com/yt-dlp/yt-dlp/wiki/Extractors#exporting-youtube-cookies)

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

# Docker Deployment Guide

## Container Registry

The Discord Jukebox bot is automatically built and published to GitHub Container Registry (GHCR) when releases are created.

**Image URL:** `ghcr.io/4piu/discord-jukebox`

- `:latest` tracks the stable release. Use an explicit version such as `:v0.2.1` to pin it.
- `:git` tracks the latest successful build of the Git `main` branch. It can contain unreleased changes and never advances `:latest`. To opt in with Compose, set `JUKEBOX_IMAGE_TAG=git` in `.env` and run `docker compose pull && docker compose up -d`.

## Quick Start with Docker

### Option 1: Docker Run
```bash
docker run -d \
  --name discord-jukebox \
  --restart unless-stopped \
  -e TOKEN=your_discord_bot_token_here \
  -e PLAYLIST_LIMIT=50 \
  -v jukebox-data:/app/data \
  ghcr.io/4piu/discord-jukebox:latest
```

**With cookies file:**
```bash
docker run -d \
  --name discord-jukebox \
  --restart unless-stopped \
  -e TOKEN=your_discord_bot_token_here \
  -e PLAYLIST_LIMIT=50 \
  -v jukebox-data:/app/data \
  -e COOKIES_FILE=/app/cookies.txt \
  -v /path/to/your/cookies.txt:/app/cookies.txt:ro \
  ghcr.io/4piu/discord-jukebox:latest
```

### Option 2: Docker Compose
1. Copy the `docker-compose.yml` file to your deployment directory
2. Create a `.env` file with your configuration:
   ```env
   DISCORD_TOKEN=your_discord_bot_token_here
   PLAYLIST_LIMIT=50
   # Optional: For authentication with cookies
   # COOKIES_FILE=/path/to/your/cookies.txt
   ```
3. **If using cookies**, uncomment the cookie mount in `docker-compose.yml` and set `COOKIES_FILE=/app/cookies.txt` in `.env`. Keep the existing `jukebox-data` volume mount.
4. Start the container:
   ```bash
   docker compose up -d
   ```

## Environment Variables

| Variable | Description | Default | Required |
|----------|-------------|---------|----------|
| `TOKEN` | Discord bot token | - | Yes |
| `PLAYLIST_LIMIT` | Maximum songs in playlist (-1 for unlimited) | 50 | No |
| `COOKIES_FILE` | Path to cookies file for yt-dlp authentication | - | No |
| `LOG_LEVEL` | Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL) | INFO | No |
| `DEFAULT_LOOP_MODE` | Loop mode each guild starts with: `queue`, `song`, or `off` | queue | No |
| `HISTORY_LIMIT` | Songs remembered per voice session for `/history` and `/previous` (-1 for unlimited, 0 to disable) | 50 | No |
| `MAX_PLAYBACK_ERRORS` | Consecutive playback errors before the bot stops trying | 3 | No |
| `NO_COLOR` | Set to any non-empty value to disable colored log output (colors are on by default in a TTY or Docker) | - | No |
| `EPHEMERAL_REPLIES` | Command receipts are shown only to the invoker to keep the channel quiet; set to `false` for public replies. Channel-wide announcements are controlled with `/notifications` | true | No |
| `CONTROL_BUTTONS` | Playback control buttons (⏮️ ⏯️ ⏭️ / 🔁 🔂 ↪️) on now-playing cards; set to `false` for plain cards | true | No |
| `AUTO_LEAVE_SECONDS` | Leave voice after being alone (no other members) for this many seconds; `0` disables auto-leave | 300 | No |
| `AUTO_PAUSE` | Pause playback while alone in the voice channel and resume when someone rejoins; a manual `/pause` is left alone | true | No |
| `STATE_FILE` | Path to the JSON snapshot used to restore each guild's queue, loop/notify mode, and volume after a restart | `state.json` locally, `/app/data/state.json` in Docker | No |
| `AUDIO_BUFFER_SECONDS` | PCM audio retained ahead of Discord playback to absorb short media/network stalls; `0` disables it | 3 | No |
| `AUDIO_BUFFER_STARTUP_SECONDS` | PCM to collect before playback begins; capped by `AUDIO_BUFFER_SECONDS` | 1 | No |

## Container Features

- **Multi-platform**: Built for both `linux/amd64` and `linux/arm64`
- **Security**: Runs as non-root user (uid: 1001)
- **Dependencies**: Includes FFmpeg, Opus and Deno. The locked yt-dlp installation includes its YouTube JavaScript solver.
- **Resource efficient**: Optimized image size with slim Python base

## Updating

Compose and the examples above use the `jukebox-data` volume for queue state. Keep it when replacing the container; `docker compose down -v` deletes it.

**Upgrading from v0.2.0:** If you want to retain an existing queue or settings, stop the old container and copy out the old state **before removing or recreating it**. The old default was `/app/state.json`; use your configured path if you changed it. With the new Compose file and its default `STATE_FILE`, import that snapshot once:

```bash
docker stop discord-jukebox
docker cp discord-jukebox:/app/state.json ./jukebox-state-backup.json
docker compose pull
docker compose run --rm --no-deps -T --entrypoint sh jukebox \
  -c 'cat > /app/data/state.json' < ./jukebox-state-backup.json
docker compose up -d
```

Skip the import if the old container has no state file. Remove any old single-file mount and old `STATE_FILE` override when adopting the new defaults. If you use a bind mount instead of the named volume, mount a directory writable by UID 1001. Keep the backup until you've verified the upgrade.

For subsequent updates:

```bash
# Using docker compose
docker compose pull
docker compose up -d

# Using docker run
docker stop discord-jukebox
docker rm discord-jukebox
docker pull ghcr.io/4piu/discord-jukebox:latest
# Then run the docker run command again
```

## Monitoring

Check container status:
```bash
docker ps
docker logs discord-jukebox
```

## Troubleshooting

### Common Issues

1. **Bot not connecting**: Verify your Discord token is correct
2. **Audio not playing**: Ensure the bot has proper voice channel permissions
3. **Opus not loaded**: Install libopus on the host (macOS: `brew install opus`, Linux: `apt install libopus0`, Windows: place `opus.dll` and set `DISCORD_OPUS_LIBRARY`)
3. **Container exits**: Check logs with `docker logs discord-jukebox`

### Getting Shell Access
```bash
docker exec -it discord-jukebox /bin/bash
```
