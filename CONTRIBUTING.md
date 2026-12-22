# Contributing

You need only Docker.

1. Create a branch.
2. Change what you need. To add libraries see [Libraries](docs/libraries.md); to know which file does what,
   [How it works](docs/how-it-works.md).
3. Changed only manuals? Skip this. Otherwise run the check: locked versions, format, every library, an example, the kernel, the terminal.

   ```bash
   docker compose run --build --rm python bash docker/check.sh
   ```

   To check another size, set `VARIANT` in `.env`.
4. Add a line to *Unreleased* in the [changelog](CHANGELOG.md), and update the guide if users see a difference.
5. Open a pull request against `main`. GitHub runs the same check on Intel/AMD and ARM, for `normal` and `large`.

Commits follow [Conventional Commits](https://www.conventionalcommits.org) (`feat:`, `fix:`, `docs:`…). Rules shared with
AI assistants are in [AGENTS.md](AGENTS.md).
