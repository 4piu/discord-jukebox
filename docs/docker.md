# Docker Deployment Guide

[Back to the project README](../README.md)

## Table of Contents

- [Container Registry](#container-registry)
- [Quick Start with Docker](#quick-start-with-docker)
  - [Docker Run](#option-1-docker-run)
  - [Docker Compose](#option-2-docker-compose)
- [Environment Variables](#environment-variables)
- [Container Features](#container-features)
- [Updating](#updating)
- [Monitoring](#monitoring)
- [Troubleshooting](#troubleshooting)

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
1. Copy the [`docker-compose.yml`](../docker-compose.yml) file to your deployment directory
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
