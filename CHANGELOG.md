# Changelog

## 0.1.1

- Deep Search can recover independent profile evidence after a DNS failure. GitHub and GitLab API checks require a matching account identity. Enhanced and Deep searches assess YouTube and TikTok owner metadata.
- Table, card and saved results show recorded engine attribution, primary and secondary verdicts, and per-engine statistics. Shared positives do not count as unique discoveries.
- Controlled fixtures showed one additional Deep true candidate and one additional verified account. The owner's Apple Silicon beta run and RC.7 both returned 21 candidates, including four verified. The beta finished in 15 min 49 s versus 17 min 17 s for RC.7. These runs demonstrated no practical recall gain.
- Access denials, timeouts, changing site rules and ambiguous responses still limit coverage. The owner confirmed the in-app beta upgrade, Deep Full search and attribution UI. Standalone live-mode acceptance remains unverified.

## 0.1.1-beta.1

### Desktop search and results

- Deep Search can continue on an independent profile host after a DNS failure. The failed provider remains visible in the source evidence.
- GitHub and GitLab public API checks validate the returned account identity. Enhanced and Deep searches use owner metadata on YouTube and TikTok.
- The Engine column and result cards identify the primary provider and show the verdict from each participating provider. Saved searches retain recorded attribution.
- The per-engine summary shows completed checks, positives, verified matches, unique contributions and unresolved outcomes. Shared positives count once per provider and do not count as unique discoveries.
- On the controlled offline fixtures, Deep Search recovered one more true candidate (4 to 5), verified one more account (3 to 4) and reduced false positives from one to zero. Maigret false positives fell from three to zero. Live platform behavior and catalog-wide recall still require owner testing.

## 0.1.0

### Desktop discovery

- First stable release with Sherlock Original, Enhanced Search, Maigret and Deep Search. Full Search remains the default.
- Verify RubyGems profiles by matching the public API handle and numeric account ID.
- Classify Mastodon instances under Social Media when their reviewed lookup previously inherited the Forums category.

### Installation and updates

- Includes the Pivot identity, local platform artwork, signed updates, search history, per-category selection and targeted retries.
- Preview-enabled RC.7 installations can select the newer signed stable release.

## 0.1.0-rc.7

Published to preview on all four production targets. [Public files and verification](docs/rc7-candidate.md)

### Search

- Verify local Mastodon and Lemmy identities from instance APIs. Deep and Maigret accept a qualified handle for a supported instance.
- Search an individual category from Advanced options. Diagnostics include selected and completed counts and overlapping provider outcomes.
- Verify iNaturalist profiles using the public account API.

### Updates and platform icons

- Discover a newer preview from a stable-channel check and choose explicitly whether to consider it.
- Use bundled platform logos across the directory and results.

## 0.1.0-rc.6

Published to the preview channel for Apple Silicon, Intel Mac, Windows x64 and Linux x64. [Public release](https://github.com/ish4ra/HuntWick/releases/tag/v0.1.0-rc.6) · [Verified files and rollback manifests](docs/rc6-production.md)

### Discovery

- Full Search remains the default. Deep Search combines up to 4,552 eligible profile routes with standard settings, or 4,569 with adult sites enabled. New routes include Codementor and HackingWithSwift. Scratch's public API can verify a matching username and account ID.

### Search reliability

- Complementary providers share a per-profile deadline. Deep Search preserves overlapping verdicts and handles fully qualified Bluesky names. Discourse JSON matches require the requested username and an integer user ID.
- DNS, TLS and proxy failures have distinct outcomes. Connection failures and timeouts can be retried from Results.

### Search interface

- A single persistent switch controls adult-platform inclusion. Large searches show workload, pending checks, throughput and estimated time remaining. Cancellation is available from Results.
- The radar fits narrower windows, and more platforms have local icons.

### Software updates

- One update action checks the selected channels. The prerelease preference is remembered. The newest eligible version is offered, with formatted release notes, transfer progress and restart confirmation.

### Branding

- The approved Pivot icon and two-tone wordmark bring the optical magnifier into the H crossbar and lowercase i across desktop, web and installers.

### Known limitations

- Additional live matches have not been established in the cloud tests. Proxy denials prevented origin verification. Eligible routes can time out or block access. SpankBang has no validated bundled rule.

## 0.1.0-rc.5

- Bundle Maigret 0.6.7 alongside Sherlock, with progressive Deep Search and source verdicts.
- Search 4,550 unique eligible profiles with default category settings. Review workload, change engine or cancel in the console.
- Add targeted retries, visible desktop adult-category consent and paginated results.

## 0.1.0-rc.4 — release candidate

- Restore Sherlock methods and original verdicts on desktop. Show provider claims and conflicting evidence alongside independently verified matches.
- Add Enhanced Search with public platform routes, bounded transport workers, an optional transient retry and versioned catalog provenance.
- Add circular radar blips, separate scanning and detection sounds and per-cue previews. Integrate signed updates and restart confirmation into Settings.

## 0.1.0-rc.3 — release candidate

- Apply the approved Cut wordmark and Counter icon to both editions, native packages and README artwork.
- Build artifact-only desktop candidates from the combined desktop and web source. Installed startup checks validate the candidate version and the permanent updater key.

## 0.1.0-rc.2 — unreleased

- Added opt-in desktop catalog policies, per-platform diagnostics and a handle-free diagnostic export.
- Added signed-update controls, live discovery markers, optional detection tones and bundled platform artwork.
- Private web searches retain the two-platform allowlist.

## 0.1.0-rc.1 — unreleased

- Add a local Tauri and React workspace for public username discovery with a bundled Sherlock engine and pinned platform definitions.
- Stream results into filterable table and card views. Add cancellation, per-site selection, local exports and opt-in history.
- Add desktop branding, light and dark themes, scoped native IPC and deterministic protocol, privacy and export tests.
- Add native packaging workflows for Windows x64, macOS arm64 and x64, and Linux x64. See the run for each commit for available artifacts.
- Include the original UTC search timestamp on every CSV row. Verify installed GUI startup and individual installer hashes during packaging.
