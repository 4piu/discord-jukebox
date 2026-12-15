# Changelog

## v0.2.2

- Update yt-dlp to `2026.12.12` for YouTube extraction fixes and its JavaScript solver (`yt-dlp-ejs`) to `0.9.0` (#28).
- Update the bundled Deno runtime to `2.9.9` (#27). The container stays on Python 3.14.
- Update the Docker build workflow to `docker/setup-qemu-action@v4` (#25).

No slash commands or playback controls changed.

## v0.2.1

- Refresh the locked yt-dlp and python-dotenv dependencies. Keep the container on Python 3.14 for dependency wheel compatibility.
- Bundled Deno and yt-dlp's JavaScript solver support YouTube extraction in the stock image.
- Fix Docker queue persistence across container replacement; see the [upgrade and state migration steps](docs/docker.md#updating).
- Build and test both Docker architectures before publishing. The optional rolling `:git` image is separate from stable `:latest`.

No slash commands or playback controls changed.
