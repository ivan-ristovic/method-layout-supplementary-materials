#!/usr/bin/env python3

import json
from pathlib import Path

# Fields to redact (exact key names)
SENSITIVE_KEYS = {
    "branch",
    "build.url",
    "commit.author",
    "commit.committer",
    "commit.repo-url",
    "compiler.commit.author",
    "compiler.commit.committer",
    "compiler.commit.repo-url",
    "graal-enterprise.commit.author",
    "graal-enterprise.commit.committer",
    "graal-enterprise.commit.repo-url",
    "substratevm-enterprise.commit.author",
    "substratevm-enterprise.commit.committer",
    "substratevm-enterprise.commit.repo-url",
    "substratevm-enterprise-gcs.commit.author",
    "substratevm-enterprise-gcs.commit.committer",
    "substratevm-enterprise-gcs.commit.repo-url",
    "machine.hostname",
    "machine.ip",
    "machine.name",
    "machine.node",
    "load-tester.id",
    "load-tester.options",
    "metric.uuid",
}

REDACTED = "<REDACTED>"


def redact(obj):
    if isinstance(obj, dict):
        return {
            key: REDACTED if key in SENSITIVE_KEYS else redact(value)
            for key, value in obj.items()
        }

    if isinstance(obj, list):
        return [redact(item) for item in obj]

    return obj


def main():
    root = Path(".")
    files = list(root.rglob("results.json"))

    for path in files:
        try:
            with path.open("r", encoding="utf-8") as f:
                data = json.load(f)

            redacted = redact(data)

            with path.open("w", encoding="utf-8") as f:
                json.dump(redacted, f, indent=2, ensure_ascii=False)
                f.write("\n")

            print(f"Redacted: {path}")

        except (json.JSONDecodeError, OSError) as e:
            print(f"ERROR: {path}: {e}")


if __name__ == "__main__":
    main()

