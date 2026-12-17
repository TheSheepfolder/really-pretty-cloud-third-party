# Really Pretty Cloud 1.0.3 · third-party sources

The Windows x64 and ARM64 editions use the same pinned component releases. Download this repository at tag **v1.0.3** or retrieve individual archives from [sources](sources/). No account or payment is required for a public release. This repository covers third-party components. It does not include the Really Pretty Cloud application, private files or recordings.

[Notices](licences/THIRD-PARTY-NOTICES.txt) · [Source inventory](sources.tsv) · [Checksums](SHA256SUMS) · [Build records](build/)

## Finding the code

| Component | Snapshot | Build material |
|---|---|---|
| FFmpeg and FFprobe | [2a475454f8](sources/ffmpeg.tar.gz) | [FFmpeg-Builds](sources/builder.tar.gz) at 0b392d468c422feddf541738819e53fcc5a857c4, release autobuild-2026-12-16-13-58 |
| yt-dlp | [2026.12.12](sources/yt-dlp.tar.gz) | The tagged source contains the workflow, hashed requirements and packaging scripts. The [pre-release source head](sources/yt-dlp-release-head.tar.gz) is also included. |
| CPython | [3.14.11](sources/cpython-3.14.11.tar.gz) | See PCbuild in the CPython tree. |
| Windows bundler | [PyInstaller 6.22.3](sources/pyinstaller-6.22.3.tar.gz) | [yt-dlp PyInstaller build workflow](sources/pyinstaller-build.tar.gz) |

Each archive retains its upstream licensing. Some archives include optional build inputs or tests. Inclusion in this collection does not mean every file was installed. The manifests list the actual payload by architecture. Where archive names start with digits, match the name with the build recipe in scripts.d. The AMF snapshot contains the public headers used by the build and root notices. The OpenAPV snapshot omits test media. No application-specific patches were applied to the helper binaries.

## Inspecting or rebuilding

1. Run `python verify.py` from this directory with Python 3.10 or newer. Compare the helper hashes in build/ with the installed files. Hashes detect differences but do not establish authorship.
2. Extract each needed archive into its own empty directory. Review the scripts before executing them. Source snapshots exclude Git history. Use the recorded commit for any script that relies on Git metadata.
3. For FFmpeg, use the included builder README and its Linux Docker environment. Select win64 or winarm64, lgpl-shared and master. Pin the FFmpeg checkout to the exact commit listed in sources.tsv instead of the current master. Follow the corresponding scripts.d recipes, variants and patches. Use the recorded ffmpeg-*.txt output to compare configure flags. The builder normally fetches dependencies. For individual archives, match the revision in its recipe before use.
4. For yt-dlp, inspect the Windows job in .github/workflows/build.yml. Use CPython 3.14.11, the matching win-x64 or win-arm64 PyInstaller requirements, default and curl-cffi lock files, and the upstream unpackaged Windows build steps. The build workflow selects platform-specific wheels. The source archives complement those locks.
5. To inspect another build, run the standalone tools from a separate working directory. The distributed app checks its pinned binaries before use.

## Scope and verification

This is a source collection for the listed releases. It is not a claim of bit-identical reproduction or an offline build environment. See [coverage notes](COVERAGE.md) for remaining provenance checks. Preserve all upstream licence files when redistributing source.
