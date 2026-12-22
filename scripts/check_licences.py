"""Fail if BOAFO's loaders reference a non-allow-listed or NC source.

BOAFO policy: no non-commercial (NC) data. Only CC BY 4.0 (WaxalNLP Akan
subsets, SMOL) and Apache License 2.0 (xP3) sources are allow-listed;
see NOTICE.md. Run before adding or changing a source.
"""

from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from load_akan import SOURCES  # noqa: E402

ALLOWED_LICENCES = {"CC BY 4.0", "Apache License 2.0"}
NC_MARKERS = ("-NC", "BY-NC", "NON-COMMERCIAL", "NONCOMMERCIAL")


def main() -> int:
    problems = []
    for key, (dataset_id, config, licence) in sorted(SOURCES.items()):
        label = f"{key}: {dataset_id} config={config} licence={licence}"
        if any(marker in licence.upper() for marker in NC_MARKERS):
            problems.append(f"NC licence not allowed - {label}")
        elif licence not in ALLOWED_LICENCES:
            problems.append(f"Licence not allow-listed - {label}")
        else:
            print(f"OK  {label}")
    if problems:
        print("\n".join(problems), file=sys.stderr)
        return 1
    print("All BOAFO sources are allow-listed; no NC data.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
