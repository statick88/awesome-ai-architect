# Contributing

Thanks for improving the course. Keep changes focused, attributable, and reproducible.

## Local prerequisites

- Python 3.12 or newer
- Node.js 22 or newer
- Pandoc
- GNU Make or a compatible `make`

## Validate before opening a pull request

```sh
make check
```

The command creates the static site under `.build/site`, checks generated local links and images, runs the Mermaid regression test, and confirms that `docs/` matches the build. When source changes legitimately alter the publication artifact, run `make docs` and then rerun `make check`. `make docs` is the explicit operation that replaces the generated `docs/` directory.

## Content and source rules

- Edit the repository Markdown, curriculum mappings, or generator assets; do not hand-edit generated HTML in `docs/`.
- Preserve original attribution, links, code blocks, Mermaid diagrams, and licensing notices.
- Mark pedagogical material that is not a translation as original course material.
- Keep student-facing Spanish in neutral `es-EC`.
- Do not add personal data, credentials, private Engram memory, or copyrighted material without a compatible license.

## Review checklist

- Run `make check`.
- Check that all lessons remain reachable from the curriculum.
- Describe the learner-facing impact and any translation/source changes in the pull request.
- Keep generated `docs/` changes in the same review unit as the source change that produces them.
