# One Perfect Dish: Rendang Daging Sapi

[![make.fun bounty](https://make.fun/badge/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3.svg)](https://make.fun/c/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3)
[![Live rank](https://make.fun/badge/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3/shelbyxxx1/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3-entry/rank.svg)](https://make.fun/c/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3)
[![Live reward](https://make.fun/badge/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3/shelbyxxx1/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3-entry/reward.svg)](https://make.fun/c/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3)

A concrete West Sumatran beef rendang recipe: slow coconut reduction, regional
leaf aromatics, and a final low-heat fry in the coconut's own released oil.
The complete recipe is **925 Unicode characters / 932 UTF-8 bytes**, including
its final newline, comfortably inside the bounty's 1–1000-character gate.

## Run

Requires **Python 3.13**, standard library only. No installation, downloads,
network access, input files or working-directory assumptions are needed.
The default output directory `/output` must be writable.

```sh
python3 -P -s main.py
```

This writes `/output/entry.txt`. For a different dedicated output directory:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/rendang-output python3 -P -s main.py
```

The chosen directory is exclusively for generated output: stale entries are
removed individually, including nested directories and symlinks. The output
directory itself is never deleted; symlink targets are not followed or removed.
The program writes explicit UTF-8 bytes and is deterministic across runs.

## Recipe selection

- `candidates/rendang_daging_sapi.txt`: West Sumatra, 925 characters.
- `candidates/rawon.txt`: East Java, 920 characters, cured keluak black broth.
- `candidates/ayam_betutu.txt`: Bali, 946 characters, leaf-wrapped bumbu genep.
- `tournament.md`: both orders of every pair plus argued two-order rematches.

Rendang wins **5–0 two-order games / 10–0 individual calls**, with five straight
game wins. These are transparent local editorial evaluations, not official
make.fun judge results. All recipes were authored during this session.
`main.py` embeds the champion verbatim; the candidate files are not runtime
dependencies. The writer was drafted, then revised for recursive, symlink-safe
cleanup and byte-exact output without altering the winning recipe.

## Verification

See [VERIFICATION.md](VERIFICATION.md) for eight successful isolated entry runs,
including Python 3.13.18, enforced read-only source copies, empty environments,
different working directories, byte-identity checks, stale-output cleanup and
output-directory identity preservation. The official server judge was not run.

## Freshness and license

Kit initialization precedes every authored entry file. The root commit
`bd25bf43f1eff6af5ee036d9fa46569a8d7f95ab` contains only
`.makefun/freshness.json`, anchored to **drand round 34592421**.
The ownership claim uses the same wallet as that freshness record.
The kit-created MIT `LICENSE` is retained unchanged.
