#!/usr/bin/env python3
"""Check the Nomad egress inventory against this checkout.

An inventory of network surfaces is only useful while its anchors are real.
Engine trees move: an interface is removed, a component is renamed, a file
moves between directories. When that happens silently, the inventory keeps
listing a surface nobody can find and stops listing one that now exists, and
the integration is planned against a tree that no longer exists.

This does not prove anything about the browser's behaviour. It proves the
inventory still describes this source tree, which is the least a checklist owes
the person following it. Writing nsINetworkPredictor.idl into the first draft
and discovering it had been removed from Gecko is exactly the failure this
catches.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
INVENTORY = Path(__file__).resolve().parent / "egress-inventory.json"


def main() -> int:
    inventory = json.loads(INVENTORY.read_text(encoding="utf-8"))
    surfaces = inventory.get("surfaces", [])
    if not surfaces:
        print("the inventory lists no surfaces", file=sys.stderr)
        return 1

    errors = []
    seen = set()
    for entry in surfaces:
        identifier = entry.get("id", "")
        if identifier in seen:
            errors.append(f"duplicate surface id {identifier}")
        seen.add(identifier)
        for field in ("id", "path", "surface", "owed"):
            if not entry.get(field):
                errors.append(f"{identifier or '(unnamed)'}: missing {field}")
        path = entry.get("path")
        if path and not (ROOT / path).exists():
            errors.append(f"{identifier}: {path} does not exist in this checkout, so the "
                          f"inventory describes a tree this is not")

    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"egress inventory: {len(surfaces)} surfaces, every anchor present in this checkout")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
