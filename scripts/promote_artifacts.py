"""Promote one owner-approved build using GitHub's Actions artifacts REST API."""
import hashlib
import json
import os
from pathlib import Path
import re
import tempfile
import time
import shutil
import subprocess
import argparse
from urllib.error import HTTPError
from urllib.request import Request, urlopen
from zipfile import ZipFile

REPO = "ish4ra/HuntWick"
SHA = "9e511a53fb019f9b03d45d3afa13d11cc7a1e576"
RUN = 46344369412
VERSION = "0.1.1"
TAG = "v" + VERSION
API = f"https://api.github.com/repos/{REPO}"
PUBLIC = f"https://github.com/{REPO}/releases/download"
APP = Path("candidate").resolve()
OUT = APP / "installers"
# ID, original archive digest. Changing these pins requires a new owner review.
ARCHIVES = {
    'huntwick-aarch64-apple-darwin': (15343608971, '50431be5e62db4cd5a28eabd6ef529254ec882eb48719292156f134c5ef88f73'),
    'huntwick-x86_64-apple-darwin': (15345957251, 'ae0d5840a4f834fce767ef24f3a7c4c30b0cf0be2aaf18b9b7fe7ffe811d5553'),
    'huntwick-x86_64-pc-windows-msvc': (15343828954, '176422a645d566e5b19d345a72d95778fff7bc6b0c74b2f828f89f5a4e3e6aad'),
    'huntwick-x86_64-unknown-linux-gnu': (15343398849, '4a2c1794720a52027109f1c2419ba6bee8a5e0e4829f9bcfd985abe0b73fccac'),
    'promotion-files': (15345773100, 'f9c125734ea887ebe045d5973658c458935fa3cc68c07cb9f0f9c50dee9e5d53'),
}
KEY_HASH = "cd307eeee71b7a46e73fbf139469c5f087f57839ba5eba90e40782eeeb341669"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def api(path, method="GET", data=None, missing=False):
    request = Request(API + "/" + path, method=method,
                      headers={"Authorization": "Bearer " + os.environ["GH_TOKEN"],
                               "Content-Type": "application/json"},
                      data=json.dumps(data).encode() if data is not None else None)
    try:
        with urlopen(request, timeout=90) as response:
            return json.load(response)
    except HTTPError as error:
        if missing and error.code == 404:
            return None
        raise RuntimeError(f"GitHub {method} {path}: {error.code} {error.read().decode()}") from None


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def download(url, dest, *, artifact=False, allow_missing=False):
    # curl strips Authorization on cross-host redirects. Never log redirect URLs.
    args = ["curl", "--silent", "--location", "--proto", "=https", "--proto-redir", "=https",
            "--max-time", "300", "--output", str(dest), "--write-out", "%{http_code}"]
    if artifact:
        args += ["--header", "Authorization: Bearer " + os.environ["GH_TOKEN"]]
    result = subprocess.run([*args, url], capture_output=True, text=True)
    if not result.returncode and allow_missing and result.stdout == "404":
        return False
    require(not result.returncode and result.stdout == "200",
            f"Download failed for {url}: curl {result.returncode}, HTTP {result.stdout}")
    return True


def verify_candidate(temp):
    require(re.fullmatch(r"[0-9a-f]{40}", SHA) and RUN > 0 and len(ARCHIVES) == 5, "Production pins missing")
    run = api(f"actions/runs/{RUN}")
    require((run["head_sha"], run["conclusion"], run["head_branch"], run["path"],
             run["actor"]["login"], run["triggering_actor"]["login"], run["event"]) ==
            (SHA, "success", "main", ".github/workflows/ci.yml",
             "ish4ra", "ish4ra", "push"), "Unexpected production run")
    inventory = api(f"actions/runs/{RUN}/artifacts?per_page=100")
    require(inventory["total_count"] == len(ARCHIVES), "Unexpected artifact count")
    require({a["name"] for a in inventory["artifacts"]} == set(ARCHIVES), "Unexpected artifact names")
    OUT.mkdir()
    offline = temp / "offline"
    offline.mkdir()
    for artifact in inventory["artifacts"]:
        name = artifact["name"]
        ident, expected = ARCHIVES[name]
        require((artifact["id"], artifact["digest"], artifact["expired"]) ==
                (ident, "sha256:" + expected, False), f"Unexpected artifact {name}")
        archive = temp / f"{ident}.zip"
        download(f"{API}/actions/artifacts/{ident}/zip", archive, artifact=True)
        require(digest(archive) == expected, f"Archive checksum mismatch: {name}")
        print(f"Verified {name}: {expected}", flush=True)
        with ZipFile(archive) as bundle:
            for entry in bundle.infolist():
                require(re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_.-]*", entry.filename),
                        "Unexpected archive member")
                target = (offline if name == "promotion-files" else OUT) / entry.filename
                with target.open("xb") as output, bundle.open(entry) as source:
                    shutil.copyfileobj(source, output)
    require(hashlib.sha256(os.environ["HUNTWICK_ARTIFACT_PUBLIC_KEY"].strip().encode()).hexdigest()
            == KEY_HASH, "Installed updater public-key fingerprint mismatch")
    subprocess.run(["python", "scripts/prepare_candidate.py"], cwd=APP, check=True,
                   env={**os.environ, "GITHUB_RUN_ID": str(RUN), "GITHUB_SHA": SHA})
    require(json.loads((offline / "candidate.json").read_bytes()) ==
            {"version": VERSION, "commit": SHA, "run": str(RUN), "updaterKeySha256": KEY_HASH},
            "Incorrect offline candidate binding")
    for name in ["latest.json", "SHA256SUMS", "candidate.json"]:
        require((offline / name).read_bytes() == (OUT / name).read_bytes(),
                f"Offline {name} differs from independently verified output")
    manifest = json.loads((offline / "latest.json").read_bytes())
    require(set(manifest["platforms"]) ==
            {"windows-x86_64", "darwin-aarch64", "darwin-x86_64", "linux-x86_64"},
            "Incorrect target set")
    payloads = {line.split("  ")[1] for line in (OUT / "SHA256SUMS").read_text().splitlines()}
    suffixes = {
        "aarch64-apple-darwin": (".dmg", ".app.tar.gz"),
        "x86_64-apple-darwin": (".dmg", ".app.tar.gz"),
        "x86_64-pc-windows-msvc": (".exe",),
        "x86_64-unknown-linux-gnu": (".deb", ".AppImage"),
    }
    expected_payloads = {f"HuntWick-{VERSION}-{target}{suffix}"
                         for target, extensions in suffixes.items() for suffix in extensions}
    require(payloads == expected_payloads, "Unexpected installer and updater inventory")
    require({f.name for f in offline.iterdir()} == {"latest.json", "SHA256SUMS", "candidate.json"},
            "Unexpected offline promotion inventory")
    require(manifest["version"] == VERSION, "Unexpected manifest version")
    signatures = {entry["url"].rsplit("/", 1)[1] + ".sig" for entry in manifest["platforms"].values()}
    return sorted(payloads | signatures | {"SHA256SUMS", "latest.json"}), manifest


def release(tag, names):
    refpath = "git/ref/tags/" + tag
    ref = api(refpath, missing=True)
    if ref:
        require(ref["object"]["type"] == "commit" and ref["object"]["sha"] == SHA,
                f"Conflicting existing tag {tag}")
    current = api("releases/tags/" + tag, missing=True)
    if current is None:
        # Drafts may only be visible in the authenticated release inventory.
        page = 1
        while True:
            releases = api(f"releases?per_page=100&page={page}")
            matches = [r for r in releases if r["tag_name"] == tag]
            if matches:
                require(len(matches) == 1, f"Ambiguous release {tag}")
                current = matches[0]
                break
            if len(releases) < 100:
                break
            page += 1
    if current is None:
        current = api("releases", "POST", {"tag_name": tag, "target_commitish": SHA,
                      "name": tag, "body": json.loads((OUT / "latest.json").read_bytes())["notes"],
                      "draft": True, "prerelease": False, "make_latest": "true"})
    rid = current["id"]
    print(f"{tag} release ID {rid}", flush=True)
    require(not current["prerelease"] and (ref or current["target_commitish"] == SHA),
            f"Unexpected release state for {tag}")
    existing = {a["name"]: a for a in current["assets"]}
    require(set(existing) <= set(names), f"Unexpected assets on {tag}")
    for name in names:
        if name in existing:
            require(existing[name]["state"] == "uploaded" and
                    existing[name]["digest"] == "sha256:" + digest(OUT / name),
                    f"Conflicting asset {name} on release {rid}")
        else:
            require(current["draft"], f"Missing asset on published release {rid}: {name}")
            subprocess.run(["gh", "release", "upload", tag, str(OUT / name), "--repo", REPO], check=True)
    staged = api(f"releases/{rid}")
    require({a["name"]: a["digest"] for a in staged["assets"] if a["state"] == "uploaded"} ==
            {name: "sha256:" + digest(OUT / name) for name in names}, "Staged asset mismatch")
    if current["draft"]:
        if not ref:
            api("git/refs", "POST", {"ref": "refs/tags/" + tag, "sha": SHA})
        require(api(refpath)["object"]["sha"] == SHA, f"Tag changed: {tag}")
        api(f"releases/{rid}", "PATCH", {"draft": False, "prerelease": False, "make_latest": "true"})
    require(api(refpath)["object"]["sha"] == SHA, f"Incorrect published tag {tag}")


def verify_public(temp, tag, names):
    for name in names:
        download(f"{PUBLIC}/{tag}/{name}", temp / name)
        require(digest(temp / name) == digest(OUT / name), f"Public asset mismatch for {name}")


PREVIEW = "updates-preview"
RC4 = ("latest-0.1.0-rc.4.json", 794590979, "98cdaa90f1fdef0ade2ff84d9d3489453f69022238b5597bbd1a33efaa3c37a4")
RC5 = ("latest-0.1.0-rc.5.json", 795831425, "26a150727f70e68ec5d6510e4f68a4e2362f43d103e7ef1bd1e5f8d33c26577a")


RC6 = ("latest-0.1.0-rc.6.json", 802764704, "733351e014ca4e14ae7f1981f4fb1b681b9da1284065e77e4a2e298fae91559b")


RC7 = ("latest-0.1.0-rc.7.json", 806760739, "19a90f451b25bd0f1299c1dd7a3a4f8316681036862cecb4110e2c6687f9eca3")


def preview_inventory():
    feed = api("releases/tags/" + PREVIEW)
    require(feed["id"] == 459033318 and feed["prerelease"] and not feed["draft"],
            "Unexpected preview release")
    return {a["name"]: a for a in feed["assets"]}


def matches(asset, pin):
    return (asset is not None and asset["id"] == pin[1] and asset["state"] == "uploaded"
            and asset["digest"] == "sha256:" + pin[2])


STABLE = "updates-stable"
OLD = ("latest-0.1.0.json", 807459987, "a88c95d9bf0ea3c18f8556a9deb54cd418a5a67a8544f052219198e378736858")
BETA = ("latest-0.1.1-beta.1.json", 809348227, "b81abe45e5e6fad7d2e391ee476aa8793639fa191659ff004c15601ba4ef32d3")


def public_hash(temp, tag, name, expected):
    path = temp / name
    download(f"{PUBLIC}/{tag}/{name}", path)
    require(digest(path) == expected, f"Public digest mismatch for {tag}/{name}")


def preview(temp, archive=False):
    assets = preview_inventory()
    pins = (RC4, RC5, RC6, RC7, ("latest.json", *BETA[1:]))
    require(set(assets) <= {p[0] for p in pins} | {BETA[0]}, "Unexpected preview asset")
    for pin in pins:
        require(matches(assets.get(pin[0]), pin), "Preview changed: " + pin[0])
        public_hash(temp, PREVIEW, pin[0], pin[2])
    if archive and BETA[0] not in assets:
        path = temp / BETA[0]
        shutil.copyfile(temp / "latest.json", path)
        subprocess.run(["gh", "release", "upload", PREVIEW, str(path), "--repo", REPO], check=True)
        assets = preview_inventory()
    if BETA[0] in assets:
        require(assets[BETA[0]]["digest"] == "sha256:" + BETA[2], "Unexpected beta backup")
        public_hash(temp, PREVIEW, BETA[0], BETA[2])


def stable_inventory():
    feed = api("releases/tags/" + STABLE)
    require(feed["id"] == 462140388 and feed["prerelease"] and not feed["draft"], "Stable feed changed")
    return {a["name"]: a for a in feed["assets"]}


def stable_state(temp):
    assets = stable_inventory()
    staged = "latest-" + VERSION + ".json"
    new = "sha256:" + digest(OUT / "latest.json")
    require(set(assets) <= {"latest.json", OLD[0], staged}, "Unexpected stable assets")
    if staged in assets:
        require(assets[staged]["digest"] == new and assets[staged]["state"] == "uploaded", "Staged manifest differs")
    live = assets.get("latest.json")
    if matches(live, OLD) and OLD[0] not in assets:
        public_hash(temp, STABLE, "latest.json", OLD[2])
        return "previous"
    require(matches(assets.get(OLD[0]), OLD), "Stable rollback differs")
    public_hash(temp, STABLE, OLD[0], OLD[2])
    if live is None and staged in assets:
        return "paused"
    require(live and live["digest"] == new and staged not in assets, "Unexpected stable state")
    return "active"


def update_stable(temp):
    state = stable_state(temp)
    if state == "active":
        return
    staged = "latest-" + VERSION + ".json"
    if staged not in stable_inventory():
        path = temp / staged
        shutil.copyfile(OUT / "latest.json", path)
        subprocess.run(["gh", "release", "upload", STABLE, str(path), "--repo", REPO], check=True)
    state = stable_state(temp)
    public_hash(temp, STABLE, staged, digest(OUT / "latest.json"))
    ident = stable_inventory()[staged]["id"]
    if state == "previous":
        api(f"releases/assets/{OLD[1]}", "PATCH", {"name": OLD[0]})
    try:
        api(f"releases/assets/{ident}", "PATCH", {"name": "latest.json"})
    except Exception:
        if "latest.json" not in stable_inventory():
            api(f"releases/assets/{OLD[1]}", "PATCH", {"name": "latest.json"})
        raise
    require(stable_state(temp) == "active", "Stable activation failed")


def promote(temp):
    names, manifest = verify_candidate(temp)
    preview(temp)
    stable_state(temp)
    release(TAG, names)
    verify_public(temp, TAG, names)
    for entry in manifest["platforms"].values():
        name = entry["url"].rsplit("/", 1)[1]
        require(entry["url"] == f"{PUBLIC}/{TAG}/{name}", "Unexpected manifest URL")
        subprocess.run(["node", "scripts/verify-update.mjs", temp / name, VERSION], cwd=APP, check=True)
    preview(temp, archive=True)
    update_stable(temp)
    for attempt in range(9):
        try:
            verify_public(temp, STABLE, ["latest.json"])
            break
        except ValueError:
            if attempt == 8:
                raise
            time.sleep(min(60, 10 * (attempt + 1)))
    require(api("releases/latest")["tag_name"] == TAG, "Unexpected latest release")
    print("Verified public versioned assets, stable manifest and retained rollback files.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--verify-only", action="store_true")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as directory:
        if args.verify_only:
            names, manifest = verify_candidate(Path(directory))
            preview(Path(directory))
            require(stable_state(Path(directory)) == "previous", "Stable feed must contain v0.1.0")
            require(api("releases/latest")["tag_name"] == "v0.1.0", "Unexpected previous stable release")
            print(f"::notice title=Verified stable manifest SHA-256::{digest(OUT / 'latest.json')}")
            for platform, entry in manifest["platforms"].items():
                print(f"::notice title=Verified {platform} updater signature::{entry['signature']}")
            for name in names:
                if name.endswith((".dmg", ".AppImage", ".deb", ".exe")):
                    print(f"::notice title=Verified installer::{name} {(OUT/name).stat().st_size} bytes")
        else:
            promote(Path(directory))
