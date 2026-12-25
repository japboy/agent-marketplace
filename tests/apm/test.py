#!/usr/bin/env python3
"""Verify local plugin delivery and frozen replay without changing user settings."""

from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

import yaml


REPOSITORY = Path(__file__).resolve().parents[2]
CLAUDE_CATALOG = Path(".claude-plugin/marketplace.json")
CODEX_CATALOG = Path(".agents/plugins/marketplace.json")
DISTRIBUTION_PATHS = (Path("apm.yml"), Path("plugins"), CLAUDE_CATALOG, CODEX_CATALOG)
TARGETS = (Path(".claude/skills"), Path(".agents/skills"))


def snapshot(root: Path, paths: tuple[Path, ...]) -> dict[str, str]:
    result = {}
    for relative in paths:
        source = root / relative
        files = sorted(source.rglob("*")) if source.is_dir() else [source]
        for file in files:
            if file.is_file():
                result[file.relative_to(root).as_posix()] = hashlib.sha256(
                    file.read_bytes()
                ).hexdigest()
    return result


def run(
    arguments: list[str], directory: Path, environment: dict[str, str], expected_exit: int = 0
) -> None:
    result = subprocess.run(
        arguments,
        cwd=directory,
        env=environment,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        timeout=180,
        check=False,
    )
    if result.returncode != expected_exit:
        raise AssertionError(
            f"Expected exit {expected_exit}, got {result.returncode}: {arguments!r}\n{result.stdout}"
        )


def verify_skills(consumer: Path, expected: dict[str, bytes]) -> None:
    for target in TARGETS:
        root = consumer / target
        actual = {
            file.relative_to(root).as_posix(): file.read_bytes()
            for file in root.rglob("*")
            if file.is_file()
        }
        if actual != expected:
            missing = sorted(expected.keys() - actual.keys())
            extra = sorted(actual.keys() - expected.keys())
            changed = sorted(
                key for key in expected.keys() & actual.keys()
                if expected[key] != actual[key]
            )
            raise AssertionError(
                f"{target}: missing={missing}, extra={extra}, changed={changed}"
            )


def main() -> None:
    apm = shutil.which("apm")
    if apm is None:
        raise SystemExit("apm is required; run mise install first")
    original = snapshot(REPOSITORY, DISTRIBUTION_PATHS)
    with tempfile.TemporaryDirectory(prefix="agent-marketplace-apm-") as temporary:
        workspace = Path(temporary).resolve()
        publisher = workspace / "publisher"
        consumer = workspace / "consumer"
        consumer.mkdir()
        for relative in DISTRIBUTION_PATHS:
            source, destination = REPOSITORY / relative, publisher / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            if source.is_dir():
                shutil.copytree(source, destination)
            else:
                shutil.copy2(source, destination)
        copied = snapshot(publisher, DISTRIBUTION_PATHS)
        assert copied == original, "Publisher fixture differs from repository"

        marketplace = yaml.safe_load((publisher / "apm.yml").read_text())["marketplace"]
        assert marketplace["versioning"]["strategy"] == "per_package"
        entries = marketplace["packages"]
        declared = [(entry["name"], entry["source"]) for entry in entries]
        roots = {path.name for path in (publisher / "plugins").iterdir() if path.is_dir()}
        assert {name for name, _ in declared} == roots, "Marketplace and plugin roots differ"
        expected: dict[str, bytes] = {}
        packages = []
        interface_key = "x-agent-marketplace-native-interface"
        interfaces = {}
        for name, source in declared:
            package = (publisher / source).resolve()
            assert package.parent == publisher / "plugins" and package.name == name, source
            packages.append(os.path.relpath(package, consumer))
            manifest = yaml.safe_load((package / "apm.yml").read_text())
            assert manifest["name"] == name, source
            interfaces[name] = manifest[interface_key]
            skills = package / ".apm/skills"
            for product in ("claude", "codex"):
                native = json.loads((package / f".{product}-plugin/plugin.json").read_text())
                for field in ("name", "version", "description"):
                    assert native[field] == manifest[field], f"{name}: {product} {field}"
                assert (package / native["skills"]).resolve() == skills, f"{name}: {product} skills"
            assert any(skills.glob("*/SKILL.md")), f"No skills in {name}"
            for skill in sorted(skills.iterdir()):
                if not skill.is_dir() or not (skill / "SKILL.md").is_file():
                    continue
                for file in sorted(skill.rglob("*")):
                    if file.is_file():
                        key = file.relative_to(skills).as_posix()
                        assert key not in expected, f"Duplicate skill file: {key}"
                        expected[key] = file.read_bytes()
        assert packages and expected, "No plugins or skills discovered"

        (consumer / "apm.yml").write_text(
            "name: distribution-test\nversion: 0.1.0\n"
            "description: Isolated plugin delivery test\n"
            "dependencies:\n  apm: []\n"
        )
        environment = os.environ.copy()
        environment.update({
            "APM_HOME": str(workspace / "apm-home"),
            "APM_CACHE_DIR": str(workspace / "apm-cache"),
            "CI": "true",
        })
        check = [apm, "pack", "--offline", "--check-versions", "--check-clean"]
        run(check, publisher, environment)
        codex_sources = [(name, {"source": "local", "path": path}) for name, path in declared]
        for relative, sources in ((CLAUDE_CATALOG, declared), (CODEX_CATALOG, codex_sources)):
            catalog_path = publisher / relative
            generated = catalog_path.read_bytes()
            catalog = json.loads(generated)
            actual = [(plugin["name"], plugin["source"]) for plugin in catalog["plugins"]]
            assert actual == sources, f"Catalog differs from apm.yml: {relative}"
            catalog["plugins"].pop()
            catalog_path.write_text(json.dumps(catalog))
            run(check, publisher, environment, expected_exit=4)
            catalog_path.write_bytes(generated)

        manifest_path = publisher / entries[0]["source"] / "apm.yml"
        original_manifest = manifest_path.read_bytes()
        invalid = yaml.safe_load(original_manifest)
        del invalid["version"]
        manifest_path.write_text(yaml.safe_dump(invalid))
        run(check, publisher, environment, expected_exit=3)
        manifest_path.write_bytes(original_manifest)

        run([apm, "install", *packages, "--target", "claude,codex"], consumer, environment)
        verify_skills(consumer, expected)
        lock = consumer / "apm.lock.yaml"
        locked = lock.read_bytes()
        locked_interfaces = {
            dep["name"]: dep["extensions"][interface_key]
            for dep in yaml.safe_load(locked)["dependencies"]
        }
        assert locked_interfaces == interfaces, "Native interface metadata changed in the lockfile"
        for target in TARGETS:
            shutil.rmtree(consumer / target)
        shutil.rmtree(consumer / "apm_modules")
        run([apm, "install", "--frozen", "--target", "claude,codex"], consumer, environment)
        verify_skills(consumer, expected)
        assert lock.read_bytes() == locked, "Frozen install changed the lockfile"
        assert snapshot(publisher, DISTRIBUTION_PATHS) == copied, "Publisher changed"
    assert snapshot(REPOSITORY, DISTRIBUTION_PATHS) == original, "Repository changed"
    print(f"APM delivery verified: {len(packages)} plugins, {len(expected)} files per target; frozen replay passed")


if __name__ == "__main__":
    main()
