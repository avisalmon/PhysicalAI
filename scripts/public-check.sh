#!/usr/bin/env sh
# Public-content gate for this PUBLIC repository.
# Fails if staged / committed content looks like Intel-internal material or a secret.
# Usage:  scripts/public-check.sh            (scan the whole index; used by CI)
#         scripts/public-check.sh --staged   (scan only staged files; used by the pre-commit hook)
set -u

mode="${1:-}"
if [ "$mode" = "--staged" ]; then
  files=$(git diff --cached --name-only --diff-filter=ACMR)
  [ -z "$files" ] && exit 0
else
  files=$(git ls-files)
fi

fail=0
report() { printf '\n\033[31m[public-check] %s\033[0m\n' "$1"; fail=1; }

# 1. Paths that must never be tracked
bad_paths=$(printf '%s\n' "$files" | grep -i -E '^(private|confidential|internal)/|(^|/)\.env($|\.)|\.(pem|key|p12|pfx|ppk)$|^.*\.intel\.[a-z0-9]+$' || true)
[ -n "$bad_paths" ] && report "Forbidden paths staged (keep them in private/):" && printf '%s\n' "$bad_paths"

# helper: grep staged/indexed content of the listed text files
scan() { printf '%s\n' "$files" | tr '\n' '\0' | xargs -0 git grep -I -n -i -E -e "$1" --cached -- 2>/dev/null || true; }
# Files whose job is to *state* the policy (they legitimately contain the words below)
policy_files='^(README\.md|CONTRIBUTING\.md|\.gitignore|\.github/copilot-instructions\.md|scripts/public-check\.sh|\.github/workflows/public-content-check\.yml):'

# 2. Intel-internal markers
hits=$(scan 'intel[ -](confidential|top secret|internal|restricted secret)|internal use only|do not (forward|distribute)|not for (external|public) (use|distribution)|@intel\.com|\bgoto/[a-z]|\bwwid\b|\bidsid\b|proxy-[a-z]+\.intel|intel-?sharepoint|circuit\.intel|intel\.sharepoint\.com' | grep -v -E "$policy_files" || true)
[ -n "$hits" ] && report "Intel-internal marker found:" && printf '%s\n' "$hits"

# 3. intel.com hosts that are not on the public allow-list
# Match each complete hostname separately, so a public host cannot mask
# a private host on the same line. Only explicitly public hosts are allowed.
allow=':((www|newsroom|ark|download|downloadmirror|cdrdv2|community|builders|edc|open|software|developer|docs|cache-www|lists|github)\.intel\.com|developer\.robotics\.intel\.com)
[ -n "$hits" ] && report "Non-public intel.com host referenced:" && printf '%s\n' "$hits"

# 4. Secrets
hits=$(scan 'AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|(^|[^a-z])sk-(proj-)?[A-Za-z0-9]{20,}|xox[baprs]-[A-Za-z0-9-]{10,}|AIza[0-9A-Za-z_-]{30,}|-----BEGIN [A-Z ]*PRIVATE KEY-----|(api[_-]?key|secret[_-]?key|client[_-]?secret|password|passwd|auth[_-]?token|access[_-]?token)[[:space:]]*[:=][[:space:]]*["'"'"']?[A-Za-z0-9/+_=-]{12,}')
[ -n "$hits" ] && report "Possible secret / credential:" && printf '%s\n' "$hits"

if [ "$fail" -ne 0 ]; then
  printf '\n[public-check] BLOCKED. This repository is public. Move the material to private/ or remove it.\n'
  printf '[public-check] If this is a false positive, fix the wording or extend the allow-list in scripts/public-check.sh.\n\n'
  exit 1
fi
printf '[public-check] OK: no Intel-internal markers or secrets found.\n'
exit 0
hits=$(printf '%s\n' "$files" | tr '\n' '\0' | xargs -0 git grep -I -n -i -o -E -e '([a-z0-9-]+\.)+intel\.com' --cached -- 2>/dev/null | grep -v -i -E "$allow" || true)
[ -n "$hits" ] && report "Non-public intel.com host referenced:" && printf '%s\n' "$hits"

# 4. Secrets
hits=$(scan 'AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|(^|[^a-z])sk-(proj-)?[A-Za-z0-9]{20,}|xox[baprs]-[A-Za-z0-9-]{10,}|AIza[0-9A-Za-z_-]{30,}|-----BEGIN [A-Z ]*PRIVATE KEY-----|(api[_-]?key|secret[_-]?key|client[_-]?secret|password|passwd|auth[_-]?token|access[_-]?token)[[:space:]]*[:=][[:space:]]*["'"'"']?[A-Za-z0-9/+_=-]{12,}')
[ -n "$hits" ] && report "Possible secret / credential:" && printf '%s\n' "$hits"

if [ "$fail" -ne 0 ]; then
  printf '\n[public-check] BLOCKED. This repository is public. Move the material to private/ or remove it.\n'
  printf '[public-check] If this is a false positive, fix the wording or extend the allow-list in scripts/public-check.sh.\n\n'
  exit 1
fi
printf '[public-check] OK: no Intel-internal markers or secrets found.\n'
exit 0