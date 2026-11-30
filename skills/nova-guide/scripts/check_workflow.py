"""Validate the structural identifiers in a Studio workflow-state JSON file."""

import argparse
import json
from pathlib import Path


def dictionary_blocks(blocks):
    errors = []
    for key, block in blocks.items():
        if not isinstance(block, dict):
            errors.append(f"Block {key} must be an object.")
        elif block.get("id", key) != key:
            errors.append(f"Block key {key} does not match its id.")
    return list(blocks), errors


def list_blocks(blocks):
    ids, errors = [], []
    for index, block in enumerate(blocks):
        if not isinstance(block, dict) or not isinstance(block.get("id"), str):
            errors.append(f"Block at index {index} lacks a string id.")
        else:
            ids.append(block["id"])
    return ids, errors


def block_ids(blocks):
    if isinstance(blocks, dict):
        return dictionary_blocks(blocks)
    if isinstance(blocks, list):
        return list_blocks(blocks)
    return [], ["blocks must be an object or array."]


def check_edges(edges, known):
    if not isinstance(edges, list):
        return ["edges must be an array."], 0
    errors = []
    for index, edge in enumerate(edges):
        if not isinstance(edge, dict):
            errors.append(f"Edge at index {index} must be an object.")
            continue
        for key in ("source", "target"):
            value = edge.get(key)
            if not isinstance(value, str) or value not in known:
                errors.append(f"Edge at index {index} has an unknown {key} block.")
    return errors, len(edges)


def validate(state):
    if not isinstance(state, dict):
        return ["State must be a JSON object."], 0, 0
    if "state" in state:
        state = state["state"]
        if not isinstance(state, dict):
            return ["Export state must be an object."], 0, 0
    ids, errors = block_ids(state.get("blocks"))
    if len(ids) != len(set(ids)):
        errors.append("Duplicate block IDs found.")
    edge_errors, count = check_edges(state.get("edges"), set(ids))
    return errors + edge_errors, len(ids), count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("state_file", type=Path)
    args = parser.parse_args()
    try:
        state = json.loads(args.state_file.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError):
        parser.error("Unable to read valid UTF-8 workflow JSON. Check file access and format locally.")
    errors, blocks, edges = validate(state)
    print(json.dumps({"valid": not errors, "blocks": blocks, "edges": edges, "errors": errors}))
    raise SystemExit(1 if errors else 0)


if __name__ == "__main__":
    main()
