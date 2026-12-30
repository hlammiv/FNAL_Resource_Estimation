# Releases

A release pairs one commit of the paper repository with one commit of this repository. A pair is valid
when `sync_paper.sh` passes on it: run

```
./sync_paper.sh <path-to-paper-checkout>
```

from a clean checkout of each. The script prints both commit hashes first and marks either tree `-dirty`
if it has uncommitted changes; a dirty run does not count.

For each posted version of the paper, tag this repository (`vN.0`, where N is the paper's arXiv version) and
add one row below with the two full hashes the script printed.

| version | date | paper commit | models commit |
|---|---|---|---|
| v1.0 | 2026-12-30 | `79f5914f4943c7147fd7e63f88e61e85a7de78e6` | `b6e8b8bad388301e581020a80a985e4c047e7564` |
