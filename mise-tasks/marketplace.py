"""Build native manifests from APM output, then let APM build both catalogs."""

import argparse
import json
from pathlib import Path
import shutil
import subprocess
import tempfile

import yaml


def manifests(entry):
    root = Path(entry["source"])
    if root.parent != Path("plugins") or root.name != entry["name"] or root.name == "..":
        raise ValueError(f"Expected ./plugins/<name> for {entry['name']}")
    manifest = yaml.safe_load((root / "apm.yml").read_text())
    interface = manifest["x-agent-marketplace-native-interface"]
    # Pack only the producer manifest in a clean directory. Existing native
    # manifests must never become inputs, even when checking committed files.
    with tempfile.TemporaryDirectory() as directory:
        stage = Path(directory)
        shutil.copyfile(root / "apm.yml", stage / "apm.yml")
        subprocess.run(["apm", "pack", "--offline"], cwd=stage, check=True)
        for product in ("claude", "codex"):
            path = Path(f".{product}-plugin/plugin.json")
            data = json.loads((stage / path).read_text())
            if data["name"] != entry["name"]:
                raise ValueError(f"Plugin name mismatch in {root}/apm.yml")
            data["skills"] = "./.apm/skills/"
            data["homepage"] = f"{data['repository']}/tree/main/{root}"
            data["keywords"] = entry["tags"]
            if product == "claude":
                data["displayName"] = interface["displayName"]
            else:
                data["interface"] = {
                    **interface,
                    "developerName": data["author"]["name"],
                    "category": entry["category"],
                    "capabilities": [],
                }
            yield root / path, data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    marketplace = yaml.safe_load(Path("apm.yml").read_text())["marketplace"]
    outputs = {}
    for entry in marketplace["packages"]:
        outputs.update(manifests(entry))
    pack = ["apm", "pack", "--offline", "--check-versions"]
    if args.check:
        stale = [
            str(path)
            for path, data in outputs.items()
            if not path.exists() or json.loads(path.read_text()) != data
        ]
        if stale:
            raise SystemExit("Run mise run marketplace-build to update " + ", ".join(stale))
        subprocess.run([*pack, "--check-clean"], check=True)
    else:
        for path, data in outputs.items():
            path.parent.mkdir(exist_ok=True)
            path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
        subprocess.run(pack, check=True)
        catalogs = [".agents/plugins/marketplace.json", ".claude-plugin/marketplace.json"]
        subprocess.run(["dprint", "fmt", *outputs, *catalogs], check=True)


if __name__ == "__main__":
    main()
