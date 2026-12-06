# Grader-style verification

## Isolation

The repository's source files were copied to a scratch directory outside the
repository, excluding only Git's administrative directory. Every copied file
was made mode `0444` and every copied directory `0555`. Runs used a separate,
read-only working directory, not the copied repository.

The installed runtime is CPython **3.13.18** at
`/home/hatch/.local/share/uv/python/cpython-3.13.18-linux-x86_64-gnu/bin/python3.13`.
An initial non-root setup probe could not traverse the runtime's protected home
directory; it failed before running the entry. To make permission enforcement
real rather than relying on root honouring mode bits, the already-installed
runtime was copied into scratch and made readable/executable but not writable.
Nothing was downloaded, installed or built. A scratch `python3` symlink selected
that copy of Python 3.13.18.

All eight entry runs used UID **65534**, not root. A separate probe confirmed
that writing a file into the copied repository raised `PermissionError`.
The entry invocation was `python3 -P -s /scratch/readonly-repository/main.py`,
with the scratch path expanded to its actual temporary location. Default-output
runs passed `env={}` directly to `subprocess.run`: `MAKEFUN_OUTPUT_DIR`, `HOME`,
`PATH`, locale variables and all other inherited environment variables were
absent. `/output` was a separate directory outside both the source copy and
working directory.

## Entry runs

Every run exited **0** with empty stdout and stderr and produced the exact same
champion bytes.

| Run | Runtime and case | Result |
| --- | --- | --- |
| 1 | Python 3.13.18; empty environment; default `/output`; stale entries seeded first | PASS |
| 2 | Python 3.13.18; empty environment; repeated default run; stale entries seeded again | PASS |
| 3 | Python 3.13.18; absolute `MAKEFUN_OUTPUT_DIR`; output directory initially absent | PASS |
| 4 | Python 3.13.18; same override with stale entries; directory identity retained | PASS |
| 5 | Python 3.13.18; relative `MAKEFUN_OUTPUT_DIR` from the different working directory | PASS |
| 6 | Python 3.13.18; empty `MAKEFUN_OUTPUT_DIR` safely defaults to `/output` | PASS |
| 7 | Already-installed system Python 3.12.3; empty environment; additional compatibility check | PASS |
| 8 | Python 3.13.18; read-only copy containing only tracked `main.py`; empty environment | PASS |

The absolute-override tests also confirmed `/output/entry.txt` retained its
original inode, modification time and size: using an override did not touch
default output. The initial missing custom directory was successfully created.

## Artifact and cleanup

- Output: `/output/entry.txt`, valid UTF-8, nonblank, one concrete recipe.
- Exact length: **925 Unicode characters; 932 UTF-8 bytes**, including one final newline.
- The first two default runs were byte-identical; every subsequent run matched them.
- Output equals `candidates/rendang_daging_sapi.txt` byte for byte, not merely after trimming.
- SHA-256: `9e17bf324f1b97afe7c784cfb1384063b1ebfda299c814e4f69d5efbe34451e3`.
- Stale ordinary junk, nested files/directories, a FIFO, a dangling symlink and an external-directory symlink were removed.
- A file outside output, reached only by the seeded symlink, remained byte-identical.
- After each cleanup, the chosen output directory contained only `entry.txt`.
- `/output` retained device **42** and inode **6699** throughout all default runs.
- An open directory descriptor retained the original identity, ruling out delete-and-recreate inode reuse.
- The copied repository's complete file hash map was unchanged, with no `__pycache__` created.
- All temporary verification copies and runtime copies were removed afterward; `/output` itself was retained.

## Source, candidates and provenance

- `main.py` is the only runtime file; it is tracked in Git. Run 8 proved no README, candidate, Git history or other repository file is needed at runtime.
- The only imports are the standard-library modules `os` and `pathlib`.
- `main.py` was authored as a complete draft, then genuinely revised in a separate edit for recursive, symlink-safe cleanup and explicit UTF-8 byte writing. The winning recipe stayed unchanged.
- All three candidates have real newlines and three numbered steps: Rendang **925 characters / 932 bytes**; Rawon **920 / 925**; Ayam Betutu **946 / 953**.
- The tournament contains **12** argued verdicts, with all five criteria considered in order in every call.
- Rendang wins **five consecutive two-order games**, including three rematches: **5–0 games / 10–0 calls**. These are local editorial judgments, not official house-judge results.
- Root commit: `bd25bf43f1eff6af5ee036d9fa46569a8d7f95ab`; drand round: **34592421**.
- The root commit's complete file list is exactly `.makefun/freshness.json`.
- The ownership claim names the same wallet as the freshness record.
- The README has the exact three required live badge image URLs for the supplied bounty, owner and repository; each links to make.fun.
- The kit-created MIT license is byte-identical to its original commit. SHA-256: `c34f10fe72ea4ed66a872ee61e9567bc3899d2314ae69cee46ef20dee924c3d6`.
- `git diff --cached --check` passes. No external dependency, toolchain download or other entry's code was used.

The server-only scorer and official judge were not invoked; local checks do not
claim an official development score or submitted entry.
