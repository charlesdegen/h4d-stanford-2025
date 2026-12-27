# Agent notes

This is a small public research-notes repository. Prefer short, factual documentation updates. Do not invent features, metrics, or release claims.

## Scope

- Documentation, notes, templates, and the existing link helper live here.
- There is no application server, package manager manifest, CI workflow, or test suite.
- Do not change `LICENSE`.
- Do not add secrets, credentials, tokens, personal addresses, phone numbers, or private emails.

## Source and attribution

Preserve the source attribution and non-affiliation note in `README.md`:

- Original post: Steve Blank, [Hacking for Defense @ Stanford 2025 - Lessons Learned Presentations](https://steveblank.com/2025/06/17/hacking-for-defense-stanford-2025-lessons-learned-presentations/), June 17, 2025
- This repo is an independent study/prep artifact and is not affiliated with Stanford, Hacking for Defense, Steve Blank, BMNT, DIU, or Anduril.

Do not reproduce third-party slides, videos, or article text beyond the structured notes and links already in the repository.

## Layout

- `docs/` — readout, frameworks, resources, and interview-prep notes
- `data/teams.json` — team metadata and public links
- `templates/` — blank study templates
- `scripts/validate_links.py` — offline URL extractor

See [README.md](README.md) for setup, usage, and verification.

## Verification

```bash
python3 scripts/validate_links.py
```

The helper extracts URLs from root Markdown files, `docs/*.md`, `templates/*.md`, and `data/*.json`. It does not perform network checks.

## Privacy

Keep filled interview notes that contain personal information out of this public repository.
