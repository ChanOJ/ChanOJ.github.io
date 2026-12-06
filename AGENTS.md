# ChanOJ.github.io: agent notes

Hub of the old-site archives (GitHub Pages, one public repository per site). Setup, `sites.json`
fields and preview: [README.md](README.md). Pending work: [TODO.md](TODO.md). Process for a new
site (release, card, `SECURITY.md` row): skill `old-sites-orchestrator`.

- `index.html` is generated: edit `sites.json`, run `python3 scripts/build.py`, commit both. The
  *Check: index.html* workflow fails otherwise.
- GitHub Pages serves every file of the repository: nothing private in any file, `AGENTS.md` and
  `TODO.md` included.
- When you change the pages of a site repository, also handle that repository's README "To Do"
  section in the same change (typically cross-links to other archives): list the items in the
  preview message, tick or remove them once done.
- The `changes` text of a card comes from the "Changes from the original site" section of the
  site's README: update the card when that README changes.
