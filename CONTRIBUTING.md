# Contributing

## Rule #1 — This repository is PUBLIC

Everything committed here is visible to the entire world and served as a public web page.

### Never commit

- Intel confidential, Intel internal, or Intel proprietary information of any kind
  (documents, roadmaps, product names, code, architecture details, internal URLs, hostnames, email threads, meeting notes).
- Secrets: API keys, tokens, passwords, certificates, private keys, connection strings, `.env` files.
- Customer, partner, or personal data (PII).
- Third‑party copyrighted material without a compatible license.

### Where non-public material goes

Only inside the gitignored `private/` folder (or `confidential/`, `internal/`). These folders are **never** tracked by git and never pushed. Treat them as local scratch space only.

### Automated guard rails

Three layers enforce the rule. Please keep all of them on.

| Layer | What it does | How |
|---|---|---|
| Local pre-commit hook | Blocks a commit whose staged files contain Intel-internal markers (`@intel.com`, non-public `*.intel.com` hosts, "Intel Confidential", `wwid`, `goto/…`), forbidden paths (`private/`, `.env`, `*.pem`, …) or secret-looking tokens. | Once per clone: `git config core.hooksPath .githooks` |
| CI (`.github/workflows/public-content-check.yml`) | Runs the same scan on every push / PR, plus [gitleaks](https://github.com/gitleaks/gitleaks) over the full git history. | Automatic |
| GitHub secret scanning + push protection | GitHub rejects pushes that contain known credential formats. | Repository settings |

Run the scan manually at any time: `sh scripts/public-check.sh` (whole tree) or `sh scripts/public-check.sh --staged`.
Policy files (README, CONTRIBUTING, `.gitignore`, copilot instructions) are exempt from the wording check because they *describe* the rule.

### Before every commit

1. Run `git status` and `git diff --cached` and read what you are about to publish.
2. Ask: *"Would I be comfortable with this on the front page of the internet?"* If not, don't commit it.
3. If something confidential was committed by mistake, **do not just delete it in a new commit** — it stays in history. Rewrite history (`git filter-repo`), force-push, and rotate any exposed secrets immediately.

## Content guidelines

- Write for a general technical audience; cite public sources.
- Prefer open datasets, open-source tools, and publicly available papers.
- Keep course material vendor-neutral unless the public documentation is being referenced.

## Visual release review

Follow [Visual QA](course/VISUAL_QA.md) for every changed deck. Automated screenshots and manual review are required before visual sign-off.
