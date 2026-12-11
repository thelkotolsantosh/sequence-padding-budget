"""Compare sequence batch plans under a padded-token cap."""
import argparse
import json
from pathlib import Path


def pack(items, budget):
    batches = []
    ids = []
    width = 0
    for key, length in items:
        candidate = max(width, length)
        if ids and candidate * (len(ids) + 1) > budget:
            batches.append(dict(ids=ids, width=width, tokens=len(ids) * width))
            ids = []
            width = 0
        ids.append(key)
        width = max(width, length)
    if ids:
        batches.append(dict(ids=ids, width=width, tokens=len(ids) * width))
    return batches


def compare(lengths, budget):
    if type(budget) is not int or budget < 1 or not isinstance(lengths, dict):
        raise ValueError("provide an object of lengths and a positive integer budget")
    for key, length in lengths.items():
        if not key.strip() or type(length) is not int or not 1 <= length <= budget:
            raise ValueError(f"invalid ID or length outside batch budget: {key!r}")
    result = {}
    used = sum(lengths.values())
    for label, items in (("input_order", lengths.items()),
                         ("length_order", sorted(lengths.items(), key=lambda item: item[1]))):
        batches = pack(items, budget)
        total = sum(batch["tokens"] for batch in batches)
        result[label] = dict(batches=batches, allocated=total, padding=total - used)
    return result


def unique_object(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("duplicate sequence ID")
    return obj


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lengths", type=Path)
    parser.add_argument("--budget", type=int, required=True)
    args = parser.parse_args()
    try:
        lengths = json.loads(args.lengths.read_text(encoding="utf8"), object_pairs_hook=unique_object)
        print(json.dumps(compare(lengths, args.budget), indent=2))
    except (ValueError, OSError) as error:
        parser.exit(2, f"Invalid input: {error}\n")
