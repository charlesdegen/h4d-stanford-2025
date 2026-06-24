# Hacking for Defense @ Stanford 2025 Research Repo

Structured notes, links, and interview-prep material from Steve Blank's public post on the 2025 Hacking for Defense @ Stanford lessons-learned presentations.

## Purpose

This repository turns the 2025 H4D final presentation readout into a practical research workspace:

- Review the eight Stanford H4D teams and their problem areas.
- Track public slide and video links in one place.
- Extract concepts useful for defense-tech and dual-use startup preparation.
- Use repeatable templates for mission-model, stakeholder-discovery, and interview prep.

## Source

- Original post: [Hacking for Defense @ Stanford 2025 - Lessons Learned Presentations](https://steveblank.com/2025/06/17/hacking-for-defense-stanford-2025-lessons-learned-presentations/)
- Author: Steve Blank
- Posted: June 17, 2025

This repo is an independent study/prep artifact and is not affiliated with Stanford, Hacking for Defense, Steve Blank, BMNT, DIU, or Anduril.

## Repository Map

```text
.
├── README.md
├── data/
│   └── teams.json
├── docs/
│   ├── anduril-prep.md
│   ├── full-readout.md
│   ├── frameworks.md
│   └── resources.md
├── scripts/
│   └── validate_links.py
└── templates/
    ├── customer-discovery-notes.md
    ├── mission-model-canvas.md
    └── team-deep-dive.md
```

## Fast Start

1. Read [docs/full-readout.md](docs/full-readout.md) for the complete structured summary.
2. Use [docs/anduril-prep.md](docs/anduril-prep.md) for defense-tech interview framing.
3. Pick a team and copy [templates/team-deep-dive.md](templates/team-deep-dive.md) into your own notes.
4. Run the optional link extractor:

```bash
python scripts/validate_links.py
```

The script extracts links from repo Markdown and JSON files. It does not perform network checks by default.

## Suggested GitHub Topics

`hacking-for-defense`, `defense-tech`, `dual-use`, `stanford`, `lean-launchpad`, `mission-model-canvas`, `customer-discovery`, `anduril-prep`

## Content Notes

The public links in this repo point to Google Slides, Google Drive videos, Steve Blank resources, and related public pages. Some external resources may require browser access or may change over time.
