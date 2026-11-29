# RC.7 verified production candidate

The four desktop packages were built from `18aa8b85cc622fcea37d25e7f30f3eeb722e8b44`. The production matrix checked the permanent RC.6-compatible updater key, installed applications, packaged platform artwork, frozen engines and a private signed AppImage upgrade. Web CI ran on the same source. The read-only rehearsal independently reconstructed the checksums and manifest from the five original archives and verified each signed update. [Production matrix](https://github.com/ish4ra/HuntWick/actions/runs/46212307953) · [Web CI](https://github.com/ish4ra/HuntWick/actions/runs/46212307988) · [Promotion rehearsal](https://github.com/ish4ra/HuntWick/actions/runs/46214662421)

Permanent public-key SHA-256 is `cd307eeee71b7a46e73fbf139469c5f087f57839ba5eba90e40782eeeb341669`. The proposed RC.7 manifest SHA-256 is `19a90f451b25bd0f1299c1dd7a3a4f8316681036862cecb4110e2c6687f9eca3`.

| Archive | Actions ID | SHA-256 |
| --- | ---: | --- |
| huntwick-aarch64-apple-darwin | 15290751029 | `67cf8660e843f1e3c5945dbe8a77aa09b7123a0f4d0f53d598b40a0ff19effb5` |
| huntwick-x86_64-apple-darwin | 15291745202 | `c5b6ffe6b990661a60e21426b74df4fd789b6f3085922c2c83ec5d075d0e2098` |
| huntwick-x86_64-pc-windows-msvc | 15289934581 | `729ff749ba2bfa00ce8861db13fb876b916c1537820e89295e1293c327516730` |
| huntwick-x86_64-unknown-linux-gnu | 15290870691 | `e7f17b2d124d7c1a9aa23cbf81555301ce2889407fa3c4c2d5242345fdbb2971` |
| promotion-files | 15291311753 | `9b502275a07f03266b785b6f35cef92f09e23b0db51fd7a0d939f949689699bd` |

## Offline updater entries

[Verified offline manifest and four signatures](rc7-offline-manifest.json)

## Public preview

The RC.7 release and active preview serve the same manifest as the read-only rehearsal. The publication workflow verified the public downloads and four updater signatures. The stable manifest returned HTTP 404. [Publication workflow](https://github.com/ish4ra/HuntWick/actions/runs/46214791820) · [Prerelease](https://github.com/ish4ra/HuntWick/releases/tag/v0.1.0-rc.7) · [Active preview](https://github.com/ish4ra/HuntWick/releases/download/updates-preview/latest.json)

| Public file | SHA-256 |
| --- | --- |
| [HuntWick-0.1.0-rc.7-aarch64-apple-darwin.app.tar.gz](https://github.com/ish4ra/HuntWick/releases/download/v0.1.0-rc.7/HuntWick-0.1.0-rc.7-aarch64-apple-darwin.app.tar.gz) | `dfdba3f96faf402340d66bfbfae6718312ca4edd23e8aeadf30e10a774b26277` |
| [HuntWick-0.1.0-rc.7-aarch64-apple-darwin.app.tar.gz.sig](https://github.com/ish4ra/HuntWick/releases/download/v0.1.0-rc.7/HuntWick-0.1.0-rc.7-aarch64-apple-darwin.app.tar.gz.sig) | `08ad25627312280a0a42ce14869d2976bf87f6e12eb3d887f492913320bbfdeb` |
| [HuntWick-0.1.0-rc.7-aarch64-apple-darwin.dmg](https://github.com/ish4ra/HuntWick/releases/download/v0.1.0-rc.7/HuntWick-0.1.0-rc.7-aarch64-apple-darwin.dmg) | `4670443577b61c0e2369446536dfdc0c54dffb1c394c5ca3a338b04a45b3d871` |
| [HuntWick-0.1.0-rc.7-x86_64-apple-darwin.app.tar.gz](https://github.com/ish4ra/HuntWick/releases/download/v0.1.0-rc.7/HuntWick-0.1.0-rc.7-x86_64-apple-darwin.app.tar.gz) | `14a711f5d8a0792447de3c41ea73a95da24a6b06fd553327f5af3d9c4f19c3e3` |
| [HuntWick-0.1.0-rc.7-x86_64-apple-darwin.app.tar.gz.sig](https://github.com/ish4ra/HuntWick/releases/download/v0.1.0-rc.7/HuntWick-0.1.0-rc.7-x86_64-apple-darwin.app.tar.gz.sig) | `b584b3180e290c3b437b83f8f34a55b0cc398790ddf29de3f9753e5cd9f19149` |
| [HuntWick-0.1.0-rc.7-x86_64-apple-darwin.dmg](https://github.com/ish4ra/HuntWick/releases/download/v0.1.0-rc.7/HuntWick-0.1.0-rc.7-x86_64-apple-darwin.dmg) | `169f0aed9bd12f441ae1fd5b837f75e38bda210462291a782469b3ef065e8075` |
| [HuntWick-0.1.0-rc.7-x86_64-pc-windows-msvc.exe](https://github.com/ish4ra/HuntWick/releases/download/v0.1.0-rc.7/HuntWick-0.1.0-rc.7-x86_64-pc-windows-msvc.exe) | `4dbf1aadbaf3ef813c05893afd7e8cfa0f08d4eb4f5908911f577c9bb003d9c3` |
| [HuntWick-0.1.0-rc.7-x86_64-pc-windows-msvc.exe.sig](https://github.com/ish4ra/HuntWick/releases/download/v0.1.0-rc.7/HuntWick-0.1.0-rc.7-x86_64-pc-windows-msvc.exe.sig) | `c09c1a0cd6664cddb93c3a02f1ef4cdff730167bc6b04cd2aad0946c0fba35f8` |
| [HuntWick-0.1.0-rc.7-x86_64-unknown-linux-gnu.AppImage](https://github.com/ish4ra/HuntWick/releases/download/v0.1.0-rc.7/HuntWick-0.1.0-rc.7-x86_64-unknown-linux-gnu.AppImage) | `dc0ff1cacb2709939d1990a01023d5a9dd849130d4f171bd296d2524e8045fd3` |
| [HuntWick-0.1.0-rc.7-x86_64-unknown-linux-gnu.AppImage.sig](https://github.com/ish4ra/HuntWick/releases/download/v0.1.0-rc.7/HuntWick-0.1.0-rc.7-x86_64-unknown-linux-gnu.AppImage.sig) | `cfa580a17aaa71a6d329d99df9941e26dfbc490c288a2f361aa10136b2a83dfc` |
| [HuntWick-0.1.0-rc.7-x86_64-unknown-linux-gnu.deb](https://github.com/ish4ra/HuntWick/releases/download/v0.1.0-rc.7/HuntWick-0.1.0-rc.7-x86_64-unknown-linux-gnu.deb) | `a94b0611b2fa756741624c3f7246c38ea4d5810994409223a2a971bebd9da030` |
| [SHA256SUMS](https://github.com/ish4ra/HuntWick/releases/download/v0.1.0-rc.7/SHA256SUMS) | `856d1d936a2a673653b2ab917a637e383a929701635059ae6f5e416e78aaa0fc` |
| [latest.json](https://github.com/ish4ra/HuntWick/releases/download/v0.1.0-rc.7/latest.json) | `19a90f451b25bd0f1299c1dd7a3a4f8316681036862cecb4110e2c6687f9eca3` |

| Preserved rollback | Verified SHA-256 |
| --- | --- |
| [RC.6](https://github.com/ish4ra/HuntWick/releases/download/updates-preview/latest-0.1.0-rc.6.json) | `733351e014ca4e14ae7f1981f4fb1b681b9da1284065e77e4a2e298fae91559b` |
| [RC.5](https://github.com/ish4ra/HuntWick/releases/download/updates-preview/latest-0.1.0-rc.5.json) | `26a150727f70e68ec5d6510e4f68a4e2362f43d103e7ef1bd1e5f8d33c26577a` |
| [RC.4](https://github.com/ish4ra/HuntWick/releases/download/updates-preview/latest-0.1.0-rc.4.json) | `98cdaa90f1fdef0ade2ff84d9d3489453f69022238b5597bbd1a33efaa3c37a4` |

## Installed Apple Silicon acceptance

In the installed RC.6 app, finish or cancel any active search. Open **Settings → Software updates**, enable **Include prereleases**, select **Check for updates**, review the formatted notes, then select **Install 0.1.0-rc.7 and restart → Confirm restart**. Keep the app open during download and signature verification.

After restart, confirm RC.7 in Settings, saved preferences and history. Inspect the platform logos and instance names in both themes. Try an owned federated handle in Deep/Full with All categories and compare the local identity evidence with a known-absent case. Repeat on the second instance and a supported Lemmy instance. Confirm that the Advanced category selector changes the workload and that cancellation preserves partial results. The earlier loopback benchmark establishes a redirect-handling improvement. Live recall and the two owner-reported Mastodon cases still need installed-client evidence. [Targeted cases](rc7-coverage.md) · [Theme screenshots](platform-logos/README.md) · [Updater evidence](rc7-updater-verification.md)

Stable awaits owner acceptance and explicit authorization, final PR review and merge, a production build with stable 0.1.0 metadata, Desktop and Web CI, and exact-byte publication with the stable manifest activated after public verification.
