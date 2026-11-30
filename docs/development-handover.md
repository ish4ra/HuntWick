# Desktop v0.1.1 handover

Feature development is paused. The repository and issue tracker remain available.

## What shipped

The React and TypeScript workspace in `src/` displays streamed evidence and keeps preferences and optional history on the device. Tauri in `src-tauri/` owns the desktop lifecycle, frozen sidecar and signed updater. The Python engine in `engine/` plans checks by profile, supervises bounded HTTPS workers and reconciles recorded source verdicts. Pinned catalogs and their provenance are under `engine/data/`. The restricted Web Edition lives in `web/` and the root Dockerfile.

Sherlock Original runs pinned upstream rules. Enhanced uses reviewed native lookups and falls back to Sherlock on other eligible routes. Maigret uses reviewed definitions from the pinned snapshot and instance-local identity checks where supported. Deep combines complementary evidence within a route budget. Blocks, timeouts, errors and ambiguous responses limit coverage. An account on one federated host does not establish an account on another. Matching handles alone do not establish common ownership.

## Owner-device evidence

The owner upgraded through the in-app beta updater on Apple Silicon, confirmed the attribution UI and completed a Deep Full search of 4,570 routes in 15 min 49 s.

| Recorded outcome | Count |
| --- | ---: |
| Provider matches | 17 |
| Verified matches | 4 |
| Not found | 3,588 |
| Blocked | 575 |
| Timed out | 93 |
| Errors | 260 |
| Inconclusive | 33 |
| Cancelled | 0 |

| Engine | Completed | Positive | Verified | Unique |
| --- | ---: | ---: | ---: | ---: |
| Sherlock | 409 | 18 | 0 | 14 |
| Native | 216 | 5 | 4 | 2 |
| Maigret | 3,980 | 4 | 0 | 1 |

A route can have evidence from several engines. RC.7 also returned 21 candidates, including four verified, in 17 min 17 s. The two owner runs demonstrated no practical recall gain. The controlled fixtures demonstrated recovery after an independent-host DNS failure and fewer false claims from mismatched API identities. Standalone live-mode acceptance remains unverified. [Controlled fixtures](../engine/tests/test_quality_matrix.py)

## Build and verification

Use the pinned toolchains in the development guide and CI workflow. Run frontend lint, typecheck and Vitest with npm, the engine suite with `uv run --project engine --frozen python -m unittest discover -s engine/tests`, and the Rust tests with the locked Cargo manifest. Packaging freezes the engine, exercises each installed desktop and stages platform checksums. The Linux private-feed test rebuilt disposable clients from the published v0.1.0 and beta.1 sources. Both installed the exact stable AppImage, restarted, and retained settings and history. The test also exercised invalid-signature rejection. [Upgrade job](https://github.com/ish4ra/HuntWick/actions/runs/46344369412/job/141603119900#step:15:1) [Development guide](development.md) · [Packaging workflow](../.github/workflows/verify-and-package.yml)

## Release records

| Channel asset | Version | SHA-256 |
| --- | --- | --- |
| Stable latest | 0.1.1 | `a4c95d3b7c53d68cfa832819d290365b321e8e949d1f14ccb8d6d963d361189c` |
| Stable rollback | 0.1.0 | `a88c95d9bf0ea3c18f8556a9deb54cd418a5a67a8544f052219198e378736858` |
| Preview latest and beta rollback | 0.1.1-beta.1 | `b81abe45e5e6fad7d2e391ee476aa8793639fa191659ff004c15601ba4ef32d3` |

[Stable release and checksums](https://github.com/ish4ra/HuntWick/releases/tag/v0.1.1) · [Read-only rehearsal](https://github.com/ish4ra/HuntWick/actions/runs/46351460268) · [Publication](https://github.com/ish4ra/HuntWick/actions/runs/46351624911)

## Releases and recovery

The v0.1.1 production source is `9e511a53fb019f9b03d45d3afa13d11cc7a1e576`. Stable serves v0.1.1. Preview retains beta.1. Both installed preference settings choose the newer eligible stable release. Previous stable and beta manifests are preserved under versioned filenames alongside the existing RC rollback files. Preserving a manifest does not override the updater's protection against downgrades.

For maintenance, start at the published stable tag, inspect changes on main since that tag and reuse the locked dependencies. Keep old release assets immutable. A release requires owner authorization, one production-key matrix, four verified archives plus offline promotion files, a read-only rehearsal, verification of public payloads and activation of the feed last. The expected SHA-256 of the permanent updater public key is `cd307eeee71b7a46e73fbf139469c5f087f57839ba5eba90e40782eeeb341669`. Signing secrets stay in GitHub Actions. The stable promotion branch contains this release's pinned run, artifact IDs, digests and rollback checks. [Production CI](https://github.com/ish4ra/HuntWick/actions/runs/46344369412) · [Web CI](https://github.com/ish4ra/HuntWick/actions/runs/46344369247) · [Stable promotion](https://github.com/ish4ra/HuntWick/tree/promote/stable-011)

The Web Edition remains an authenticated, same-origin service restricted to GitHub and GitLab, with admission controls and rate limits. Its package environment was aligned to 0.1.1 after the desktop build. Web CI passed at both the desktop source and the Web metadata checkpoint. Hosting and custom DNS are deferred. [Final Web verification](https://github.com/ish4ra/HuntWick/actions/runs/46345408369) [Deployment notes](web-deployment.md)
