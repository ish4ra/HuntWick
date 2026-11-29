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

RC.6 stays active pending owner authorization. Publication preserves its manifest as the RC.6 rollback alongside RC.4 and RC.5, verifies public RC.7 downloads and activates the preview last. Installed owner acceptance on Apple Silicon follows preview publication. [Search acceptance cases](rc7-coverage.md) · [Updater checks](rc7-updater-verification.md)
