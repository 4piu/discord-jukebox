# Changelog

## v0.2.1

- Refresh the locked yt-dlp and python-dotenv dependencies. Keep the container on Python 3.14 for dependency wheel compatibility.
- Bundled Deno and yt-dlp's JavaScript solver support YouTube extraction in the stock image.
- Fix Docker queue persistence across container replacement; see the [upgrade and state migration steps](docs/docker.md#updating).
- Build and test both Docker architectures before publishing. The optional rolling `:git` image is separate from stable `:latest`.

No slash commands or playback controls changed.
