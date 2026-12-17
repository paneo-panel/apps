#!/usr/bin/env python3
"""Validate all manifests/*.yaml in paneo-panel/apps against Paneo's security rules."""
import glob
import os
import re
import sys
import yaml

files = sorted(glob.glob("manifests/*.yaml"))
if not files:
    print("ERROR: No manifests/*.yaml files found")
    sys.exit(1)

id_re = re.compile(r"^[a-z0-9][a-z0-9-]{1,47}$")
seen_ids = set()
errors = []

for path in files:
    if os.path.islink(path):
        errors.append(f"{path}: symlinks are forbidden")
        continue
    with open(path, "r", encoding="utf-8") as f:
        raw = f.read()
    try:
        m = yaml.safe_load(raw)
    except Exception as e:
        errors.append(f"{path}: invalid YAML: {e}")
        continue

    mid = str(m.get("id", "")).strip()
    if not id_re.match(mid):
        errors.append(f"{path}: invalid id {mid!r}")
    if mid in seen_ids:
        errors.append(f"{path}: duplicate id {mid!r}")
    seen_ids.add(mid)

    for req in ("name", "version", "category", "summary_de", "summary_en"):
        if not str(m.get(req, "")).strip():
            errors.append(f"{path}: missing required field {req!r}")

    d = m.get("docker")
    if not isinstance(d, dict):
        errors.append(f"{path}: missing docker section")
        continue

    mode = d.get("mode")
    if mode not in ("container", "compose"):
        errors.append(f"{path}: docker.mode must be 'container' or 'compose'")

    if mode == "container":
        img = str(d.get("image", ""))
        if ":" not in img or img.lower().endswith(":latest"):
            errors.append(f"{path}: container image {img!r} must use a pinned version tag")
    else:
        tpl = str(d.get("compose_template", ""))
        if ":latest" in tpl.lower():
            errors.append(f"{path}: compose_template must not reference :latest")
        for forbidden in ("privileged:", "docker.sock", "network_mode: host", "cap_add:", "pid: host"):
            if forbidden in tpl.lower():
                errors.append(f"{path}: forbidden directive {forbidden!r} in compose_template")

if errors:
    for e in errors:
        print("ERROR:", e)
    sys.exit(1)

print(f"OK: validated {len(files)} manifests ({len(seen_ids)} unique apps)")
