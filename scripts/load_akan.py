"""Load the Akan subsets used by BOAFO from their upstream sources.

No data is redistributed by this repository and no non-commercial (NC)
data is loaded. Only the allow-listed subsets below are used:

- WaxalNLP (google/WaxalNLP), Akan/Twi/Fante subsets, CC BY 4.0
  (University of Ghana data; see NOTICE.md). Other WaxalNLP languages
  carry other terms and are deliberately not loaded here.
- SMOL (google/smol), English-Akan configs, CC BY 4.0.
- xP3 (bigscience/xP3), Akan config ``ak``, Apache License 2.0.
"""

from __future__ import annotations

import argparse

# (dataset id, config, licence) -- keep in sync with NOTICE.md and
# scripts/check_licences.py. Do not add NC-licensed sources.
SOURCES = {
    "waxal": ("google/WaxalNLP", "aka_asr", "CC BY 4.0"),
    "waxal_tts_twi": ("google/WaxalNLP", "twi_tts", "CC BY 4.0"),
    "waxal_tts_fante": ("google/WaxalNLP", "fat_tts", "CC BY 4.0"),
    "smol_sent": ("google/smol", "smolsent__en_ak", "CC BY 4.0"),
    "smol_doc": ("google/smol", "smoldoc__en_ak", "CC BY 4.0"),
    "smol_gatitos": ("google/smol", "gatitos__en_ak", "CC BY 4.0"),
    "xp3": ("bigscience/xP3", "ak", "Apache License 2.0"),
}


def _load(key, split="train", streaming=False):
    from datasets import load_dataset

    dataset_id, config, licence = SOURCES[key]
    print(f"Loading {dataset_id} config={config} split={split} licence={licence}")
    return load_dataset(dataset_id, config, split=split, streaming=streaming)


def load_waxal_akan(split="train", streaming=False, tts=None):
    """WaxalNLP Akan ASR (``aka_asr``), or Twi/Fante TTS if ``tts`` is set.

    ``tts`` may be ``"twi"`` or ``"fante"``. CC BY 4.0; credit WaxalNLP /
    Google and the University of Ghana (see NOTICE.md).
    """
    if tts is None:
        return _load("waxal", split=split, streaming=streaming)
    if tts not in {"twi", "fante"}:
        raise ValueError("tts must be None, 'twi' or 'fante'")
    return _load(f"waxal_tts_{tts}", split=split, streaming=streaming)


def load_smol_akan(split="train", streaming=False):
    """SMOL English-Akan configs as a dict. CC BY 4.0; credit SMOL / Google."""
    return {
        name: _load(key, split=split, streaming=streaming)
        for name, key in (
            ("smolsent__en_ak", "smol_sent"),
            ("smoldoc__en_ak", "smol_doc"),
            ("gatitos__en_ak", "smol_gatitos"),
        )
    }


def load_xp3_akan(split="train", streaming=False):
    """xP3 Akan config (``ak``). Apache License 2.0; credit xP3 / BigScience."""
    return _load("xp3", split=split, streaming=streaming)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--source",
        choices=["waxal", "waxal-tts-twi", "waxal-tts-fante", "smol", "xp3", "all"],
        default="all",
    )
    parser.add_argument("--split", default="train")
    parser.add_argument("--streaming", action="store_true")
    args = parser.parse_args()

    loaders = {
        "waxal": lambda: load_waxal_akan(args.split, args.streaming),
        "waxal-tts-twi": lambda: load_waxal_akan(args.split, args.streaming, tts="twi"),
        "waxal-tts-fante": lambda: load_waxal_akan(args.split, args.streaming, tts="fante"),
        "smol": lambda: load_smol_akan(args.split, args.streaming),
        "xp3": lambda: load_xp3_akan(args.split, args.streaming),
    }
    chosen = loaders if args.source == "all" else {args.source: loaders[args.source]}
    for name, loader in chosen.items():
        dataset = loader()
        if isinstance(dataset, dict):
            for config, subset in dataset.items():
                print(f"{name}/{config}: {subset}")
        else:
            print(f"{name}: {dataset}")


if __name__ == "__main__":
    main()
