# Static site build

`generar_sitio.py` produces the GitHub Pages site from the repository Markdown and the course manifest in `fuentes.json`.

## Requirements

- Python 3.12 or newer
- Pandoc
- Node.js 22 or newer for the Mermaid regression test
- Make

## Commands

```sh
make build  # Generate an isolated site at .build/site
make docs   # Explicitly promote the verified build to docs/
make test   # Run generator and Mermaid regression tests
make check  # Build, test, and require docs/ to match the build
```

The generator rejects an existing output directory. `make build` therefore starts from a disposable `.build/` directory and preserves the committed `docs/` publication artifact. Use the explicit `make docs` promotion only after a clean build; it replaces the generated `docs/` directory. Do not hand-edit `docs/`; review its changes together with the source change that produces them.

The build fails when generated local links or images are missing, or when any configured build input—including lesson audio—is unavailable. `make check` additionally fails when the committed `docs/` artifact differs from the isolated build.
