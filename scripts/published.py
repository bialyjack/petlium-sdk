"""Promote stable SDK releases only after the package can be downloaded."""
import argparse
import json
import re
import subprocess
import time
import urllib.error
import urllib.request
from pathlib import Path

MANIFEST = Path("published.json")
URLS = {
    "typescript": "https://registry.npmjs.org/petlium/-/petlium-{v}.tgz",
    "go": "https://proxy.golang.org/github.com/bialyjack/petlium-sdk/go/@v/v{v}.zip",
    "rust": "https://static.crates.io/crates/petlium/petlium-{v}.crate",
    "python": "https://pypi.org/pypi/petlium/{v}/json",
    "ruby": "https://rubygems.org/gems/petlium-{v}.gem",
    "php": "https://repo.packagist.org/p2/petlium/sdk.json",
    "java": "https://repo.maven.apache.org/maven2/dev/petlium/petlium/{v}/petlium-{v}.jar",
}


def version(value):
    if not re.fullmatch(r"(?:0|[1-9][0-9]*)(?:\.(?:0|[1-9][0-9]*)){2}", value):
        raise ValueError(value)
    return tuple(map(int, value.split(".")))


def available(sdk, v):
    version(v)
    req = urllib.request.Request(URLS[sdk].format(v=v), headers={"User-Agent": "Petlium-SDK-Release/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=30) as response:
            if sdk == "php":
                packages = json.load(response)["packages"]["petlium/sdk"]
                return any(p["version"].removeprefix("v") == v for p in packages)
            if sdk == "python":
                return any(not f["yanked"] and f["filename"].endswith(".whl")
                           for f in json.load(response)["urls"])
            header = response.read(4)
            if sdk == "ruby":
                return header == b"meta"
            return header.startswith(b"PK" if sdk in ("java", "go") else b"\x1f\x8b")
    except urllib.error.HTTPError as error:
        if error.code == 404:
            return False
        raise


def candidates(current, releases):
    result = current.copy()
    for release in releases:
        if release["draft"] or release["prerelease"]:
            continue
        sdk, _, value = release["tag_name"].partition("/v")
        if sdk not in current or not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", value):
            continue
        if version(value) > version(result[sdk]):
            result[sdk] = value
    return result


def sync():
    current = json.loads(MANIFEST.read_text())
    pages = json.loads(subprocess.check_output([
        "gh", "api", "--paginate", "--slurp", "repos/bialyjack/petlium-sdk/releases?per_page=100"
    ]))
    latest = candidates(current, (r for page in pages for r in page))
    readme = Path("README.md")
    lines = readme.read_text().splitlines(keepends=True)
    for sdk, value in latest.items():
        if current[sdk] == value:
            continue
        try:
            ready = available(sdk, value)
        except OSError as exc:
            print(f"::warning::{sdk} registry unavailable ({exc})")
            continue
        if not ready:
            print(f"{sdk} {value} awaiting registry")
            continue
        row, = [i for i, line in enumerate(lines) if line.lower().startswith(f"| [{sdk}]")]
        if current[sdk] not in lines[row]:
            raise ValueError(f"Unexpected install row for {sdk}")
        lines[row] = lines[row].replace(current[sdk], value)
        client = Path(sdk, "README.md")
        client.write_text(client.read_text().replace(current[sdk], value))
        current[sdk] = value
    readme.write_text("".join(lines))
    MANIFEST.write_text(json.dumps(current, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--verify", help="SDK release tag")
    parser.add_argument("--sync", action="store_true")
    args = parser.parse_args()
    if args.sync:
        sync()
    else:
        tags = [args.verify] if args.verify else [
            f"{sdk}/v{v}" for sdk, v in json.loads(MANIFEST.read_text()).items()
        ]
        for tag in tags:
            sdk, v = tag.split("/v")
            for attempt in range(31 if args.verify else 1):
                if attempt:
                    time.sleep(60)
                try:
                    if available(sdk, v):
                        print(f"Verified {tag}", flush=True)
                        break
                except (OSError, urllib.error.URLError) as exc:
                    print(f"{tag}: {exc}", flush=True)
            else:
                raise SystemExit(f"Registry did not confirm {tag}")
