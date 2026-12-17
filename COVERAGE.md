# Build scope for 1.0.3

## Verification performed

The original four Windows ZIP files were checked against the SHA-256 values in build/input-archives.sha256. The portable and MSIX editions use the same helper files. The two build manifests identify them and the included notices. The FFmpeg configuration files are outputs of the native tools. The original latest ZIP names were ffmpeg-master-latest-winarm64-lgpl-shared.zip (arm.zip) and ffmpeg-master-latest-win64-lgpl-shared.zip (x64.zip). These upstream names are mutable. Compare hashes before using any substitute.

The FFmpeg source revision matches the version string. The builder snapshot comes from the dated upstream release with that version. The dated ZIPs have different container hashes from the rolling ZIPs. We have not reproduced those binaries from source. The yt-dlp source tag, release head, Windows dependency locks, Python version, bundler workflow and third-party notices are included. The LAME source was fetched file by file at Subversion revision 7153. The librist and opencore-amr snapshots were exported from the Git revisions specified by the builder.

## Limits

The source index describes what is archived. It is not a verified, recursively complete bill of materials. Release engineering should still reconcile nested Rust crates, submodules, generated build inputs and libraries embedded in Python wheels (especially the curl-cffi binary and its native dependencies) against the actual upstream builds. Some upstream build steps rely on external repositories. Retain the exact corresponding sources and the notices required by each incorporated component. This collection does not itself establish compliance for every transitive component.

## Additional source coverage

The registry archives in sources/crates match all 576 unique checksummed packages in the upstream rav1e and librsvg Cargo.lock files, including optional and development inputs. The builder runs cargo update cc for rav1e. Verify the effective build lock against the upstream build before relying on it as an exact inventory. The curl-cffi 0.17.0 build script specifies curl-impersonate v2.3.1. Its source and all nine hash-verified inputs from CMakeLists.txt are included. See licences/Additional-notices.txt. This narrows the outstanding checks above. Confirm the actual prebuilt wheel contents, nested submodules and build-time substitutions with upstream before making a completeness claim.
