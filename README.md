# Hacking for Defense @ Stanford 2025 Research Repo

Structured notes, links, and interview-prep material from Steve Blank's public post on the 2025 Hacking for Defense @ Stanford lessons-learned presentations. This repository is for independent study and defense-tech / dual-use startup preparation.

## Status

Public research-notes workspace. The current contents are Markdown notes, JSON team metadata, blank templates, and one offline Python helper. There is no application server, package, CI workflow, or tagged release in this repository.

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

## Key features

- Structured readout of the 2025 Stanford H4D cohort in [docs/full-readout.md](docs/full-readout.md)
- Team names, missions, domains, and public slide/video URLs in [data/teams.json](data/teams.json)
- Framework notes for mission-model, discovery, and defense go-to-market concepts in [docs/frameworks.md](docs/frameworks.md)
- Public source and resource links in [docs/resources.md](docs/resources.md)
- Defense-tech interview framing in [docs/anduril-prep.md](docs/anduril-prep.md)
- Blank templates for team deep dives, mission-model canvases, and customer-discovery notes
- Offline link extraction from repo Markdown and JSON via [scripts/validate_links.py](scripts/validate_links.py)

## Prerequisites

- Git, to clone the repository
- Python 3, only if you want to run the optional link extractor

This repository has no `requirements.txt`, `pyproject.toml`, or other dependency files. The helper uses the Python standard library only.

Verified locally with Python 3.12.3. The script uses `from __future__ import annotations` and standard-library modules (`json`, `re`, `pathlib`).

## Setup

```bash
git clone https://github.com/charlesdegen/h4d-stanford-2025.git
cd h4d-stanford-2025
```

No install step is required to read the notes. To confirm the helper runs:

```bash
python3 scripts/validate_links.py
```

On systems where `python` is Python 3, `python scripts/validate_links.py` is equivalent.

## Usage

1. Read [docs/full-readout.md](docs/full-readout.md) for the complete structured summary.
2. Use [docs/anduril-prep.md](docs/anduril-prep.md) for defense-tech interview framing.
3. Pick a team from [data/teams.json](data/teams.json) and copy [templates/team-deep-dive.md](templates/team-deep-dive.md) into your own notes.
4. Use [templates/mission-model-canvas.md](templates/mission-model-canvas.md) and [templates/customer-discovery-notes.md](templates/customer-discovery-notes.md) for additional study notes.
5. Run the optional link extractor when you add or edit links:

```bash
python3 scripts/validate_links.py
```

The script extracts links from repo Markdown and JSON files. It does not perform network checks by default.

## Architecture and repository layout

The repository is a small notes collection. Readers start at this README, then use the docs, team data, and templates. The Python helper scans Markdown and JSON files and prints the URLs it finds.

```mermaid
flowchart LR
  README[README.md] --> Docs[docs/]
  README --> Data[data/teams.json]
  README --> Templates[templates/]
  Docs --> Readout[full-readout.md]
  Docs --> Frameworks[frameworks.md]
  Docs --> Resources[resources.md]
  Docs --> Prep[anduril-prep.md]
  Script[scripts/validate_links.py] --> README
  Script --> Docs
  Script --> Templates
  Script --> Data
```

```text
.
├── README.md
├── AGENTS.md
├── LICENSE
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

| Path | Role |
|---|---|
| `docs/full-readout.md` | Structured summary of the public 2025 Stanford H4D readout |
| `docs/frameworks.md` | Mission Model Canvas, discovery, and related study concepts |
| `docs/resources.md` | Public source, slide, video, and organization links |
| `docs/anduril-prep.md` | Interview-prep notes derived from the public team material |
| `data/teams.json` | Machine-readable team metadata and public links |
| `templates/` | Blank note templates for personal study copies |
| `scripts/validate_links.py` | Offline URL extractor for Markdown and JSON in this repo |
| `AGENTS.md` | Notes for coding agents working in this repository |

## Testing and verification

There is no automated test suite. Verify the helper with:

```bash
python3 scripts/validate_links.py
```

A successful run prints a count of URL references and lists them by file, then exits `0`. The script also parses `data/teams.json` and will fail if that file is not valid JSON.

The helper currently scans:

- `*.md` in the repository root
- `docs/*.md`
- `templates/*.md`
- `data/*.json`

It does not check whether extracted URLs resolve.

## Configuration and environment variables

This repository does not read environment variables and has no runtime configuration files. `.gitignore` ignores `.env`, `.venv/`, `__pycache__/`, `*.pyc`, and `.DS_Store`.

## Privacy and data handling

The committed files contain public links, study notes, and blank templates. The customer-discovery template includes fields such as interviewee, organization, and role. Keep filled interview notes with personal information out of this public repository.

This project does not collect analytics, store credentials, or call external APIs.

## Documentation

- [docs/full-readout.md](docs/full-readout.md)
- [docs/frameworks.md](docs/frameworks.md)
- [docs/resources.md](docs/resources.md)
- [docs/anduril-prep.md](docs/anduril-prep.md)
- [AGENTS.md](AGENTS.md)
- [LICENSE](LICENSE)

## Suggested GitHub Topics

`hacking-for-defense`, `defense-tech`, `dual-use`, `stanford`, `lean-launchpad`, `mission-model-canvas`, `customer-discovery`, `anduril-prep`

## Content Notes

The public links in this repo point to Google Slides, Google Drive videos, Steve Blank resources, and related public pages. Some external resources may require browser access or may change over time.

Do not copy third-party slides, videos, or article text into this repository beyond the structured notes and links already present.

## License

This repository is licensed under the MIT License. See [LICENSE](LICENSE). Third-party source material and linked resources remain subject to their respective owners' rights and terms.
