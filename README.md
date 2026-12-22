# BOAFO dataset

BOAFO is a small, licence-clean starting point for Akan (including Twi and Fante) language data. This repository contains **loaders and licence notices only**: it does not redistribute any dataset, audio or text. The scripts download the Akan subsets directly from their upstream sources at run time.

## No non-commercial (NC) data

No data under a non-commercial licence (for example CC BY-NC, CC BY-NC-SA or CC BY-NC-ND) is included, vendored, mirrored or loaded by the scripts in this repository. Only the allow-listed subsets below are used. If you add a source, it must not carry an NC restriction, and its licence and attribution must be recorded in [`NOTICE.md`](NOTICE.md) first. Run `python scripts/check_licences.py` to verify the allow-list.

## Sources and credits

| Source | Akan subset(s) loaded | Licence | Credit |
| --- | --- | --- | --- |
| [WaxalNLP](https://huggingface.co/datasets/google/WaxalNLP) (`google/WaxalNLP`) | `aka_asr` (Akan ASR); optionally `twi_tts` and `fat_tts` (Twi/Fante TTS) | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) for the University of Ghana Akan data | WaxalNLP / Google; Akan data provided by the University of Ghana. Please cite the WaxalNLP dataset card and paper linked from the upstream page. |
| [SMOL](https://huggingface.co/datasets/google/smol) (`google/smol`) | `smolsent__en_ak`, `smoldoc__en_ak`, `gatitos__en_ak` (English-Akan) | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | SMOL / Google. Please cite SMOL as requested on the upstream dataset card. |
| [xP3](https://huggingface.co/datasets/bigscience/xP3) (`bigscience/xP3`) | `ak` (Akan) | [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0) | xP3 / BigScience. Please cite xP3 as requested on the upstream dataset card. |

Important: the wider WaxalNLP release also contains other languages under other terms (including CC BY-SA 4.0). BOAFO deliberately loads only the Akan/Twi/Fante subsets listed above, which the upstream card lists as CC BY 4.0 (University of Ghana). Do not widen the WaxalNLP configs without re-checking the licence for that language/provider.

## Quick start

```bash
pip install -r requirements.txt
python scripts/check_licences.py
python scripts/load_akan.py --source all --split train --streaming
```

Load one source at a time:

```bash
python scripts/load_akan.py --source waxal --split train --streaming
python scripts/load_akan.py --source smol --split train
python scripts/load_akan.py --source xp3 --split train --streaming
```

In Python:

```python
from scripts.load_akan import load_waxal_akan, load_smol_akan, load_xp3_akan

waxal = load_waxal_akan(split="train", streaming=True)   # aka_asr
smol = load_smol_akan(split="train")                     # en-ak configs
xp3 = load_xp3_akan(split="train", streaming=True)       # ak
```

Downloaded data stays in your Hugging Face cache (or wherever you save it); `data/` and dataset artefacts are git-ignored so data is not accidentally committed here.

## Licence notices

- Code in this repository: Apache License 2.0 (see [`LICENSE`](LICENSE)).
- Data: **not** covered by this repository's code licence. Each upstream dataset keeps its own licence: WaxalNLP Akan subsets CC BY 4.0, SMOL CC BY 4.0, xP3 Apache License 2.0. Full attribution and notice text is in [`NOTICE.md`](NOTICE.md).
- If you redistribute data or derivatives, preserve the upstream attribution and licence notices and indicate any changes, as CC BY 4.0 and Apache 2.0 require.

## Layout

- `scripts/load_akan.py` - loaders for the Akan subsets listed above.
- `scripts/check_licences.py` - fails if a non-allow-listed or NC source is added.
- `NOTICE.md` - attribution and licence notices.
- `requirements.txt` - Python dependencies (`datasets`).
