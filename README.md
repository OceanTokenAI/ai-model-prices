# AI Model Prices

**Open, daily-updated official API prices for AI models, each checked against the publisher's own price page and linked to it: language models per 1M tokens, video per second.**
JSON and CSV. Free to use under CC BY 4.0. Maintained by [OceanToken](https://oceantoken.ai).

[![data: CC BY 4.0](https://img.shields.io/badge/data-CC%20BY%204.0-2359A8)](LICENSE-DATA)
[![code: MIT](https://img.shields.io/badge/code-MIT-blue)](LICENSE)
[![updated daily](https://img.shields.io/badge/updated-daily-157A41)](CHANGES.md)

Model prices change every week, and every provider writes them differently: per token, per 1K, per 1M,
per image, per second of video, per resolution. This repository keeps one clean, dated copy of them,
so you can compare models, budget a project, or feed real numbers to your own tools and agents.

- **Language models**: input, cached input and output price per 1M tokens, plus context window.
- **Video models**: price per second, by resolution where the publisher prices it that way (added as they are checked).
- **Speech, transcription and embedding models**: per 1M tokens where the publisher's price has been checked.
- **Every change is logged** in [CHANGES.md](CHANGES.md), and git history keeps every daily snapshot.

## Quick look

<!-- AUTO:START -->
_Last updated: **2026-12-18** (UTC). 14 models in `data/models.json`._

### Language models from the leading labs (USD per 1M tokens, publisher list price)

Every other model is in [`data/llm.csv`](data/llm.csv). **Checked** links the publisher's own price page each price was checked against.

| Model | Input | Cached input | Output | Context | Checked |
|---|---:|---:|---:|---:|:---:|
| [google/gemini-3-flash-preview](https://oceantoken.ai/models/google/gemini-3-flash-preview) | $0.50 | — | $3.00 | 1,048,576 | [yes](https://aistudio.google.com/docs/pricing) |
| [google/gemini-3.1-flash-lite](https://oceantoken.ai/models/google/gemini-3.1-flash-lite) | $0.25 | — | $1.50 | 1,048,576 | [yes](https://aistudio.google.com/docs/pricing) |
| [google/gemini-3.1-pro-preview](https://oceantoken.ai/models/google/gemini-3.1-pro-preview) | $2.00 | — | $12.00 | 1,048,576 | [yes](https://aistudio.google.com/docs/pricing) |
| [google/gemini-3.1-pro-preview-customtools](https://oceantoken.ai/models/google/gemini-3.1-pro-preview-customtools) | $2.00 | — | $12.00 | 1,048,576 | [yes](https://aistudio.google.com/docs/pricing) |
| [google/gemini-3.5-flash](https://oceantoken.ai/models/google/gemini-3.5-flash) | $1.50 | — | $9.00 | 1,048,576 | [yes](https://cloud.google.com/vertex-ai/generative-ai/pricing) |
| [google/gemini-3.5-flash-lite](https://oceantoken.ai/models/google/gemini-3.5-flash-lite) | $0.30 | — | $2.50 | 1,048,576 | [yes](https://aistudio.google.com/docs/pricing) |

### Video models (USD per second, lowest listed tier)

| Model | From / second | Resolutions |
|---|---:|---|
<!-- AUTO:END -->

Every price here is the model publisher's own official price, in USD, before tax, for standard
(non-batch) requests, checked by a person against the publisher's own pricing page. `price_source` links
that page. A model is added only once its price has been checked, so the dataset grows a batch at a time;
if a publisher's price later differs from the checked value, the model leaves the dataset until it is
checked again.

Market-average prices, free promotions and reseller-made variants are never included, and a model a
person took out (`scripts/blocklist.txt`) is never added back by the daily run. A price that goes back
to a value it had in the last 14 days is held at the published value until it settles; the daily run
reports it. Image models are not included yet, so `image.csv` holds only its header.

## Use the data

Raw files, always the latest:

```
https://raw.githubusercontent.com/OceanTokenAI/ai-model-prices/main/data/models.json
https://raw.githubusercontent.com/OceanTokenAI/ai-model-prices/main/data/llm.csv
https://raw.githubusercontent.com/OceanTokenAI/ai-model-prices/main/data/video.csv
https://raw.githubusercontent.com/OceanTokenAI/ai-model-prices/main/data/image.csv
```

Python:

```python
import json, urllib.request
url = "https://raw.githubusercontent.com/OceanTokenAI/ai-model-prices/main/data/models.json"
models = json.load(urllib.request.urlopen(url))["models"]
cheapest = sorted((m for m in models if m["type"] == "chat"),
                  key=lambda m: m["pricing"].get("output_per_1m_tokens", 1e9))[:5]
for m in cheapest:
    print(m["id"], m["pricing"])
```

JavaScript:

```js
const res = await fetch("https://raw.githubusercontent.com/OceanTokenAI/ai-model-prices/main/data/models.json");
const { as_of, models } = await res.json();
const video = models.filter(m => m.type === "video_generation");
console.log(as_of, video.map(m => [m.id, m.pricing.per_second_from]));
```

Estimate a bill: a request with 20,000 input tokens and 1,000 output tokens costs
`20000 / 1e6 * input_per_1m_tokens + 1000 / 1e6 * output_per_1m_tokens`.
A 5-second 720p clip costs `5 * per_second` for the 720p row.

## Record format

```json
{
  "id": "deepseek/deepseek-v4-pro",
  "publisher": "deepseek",
  "type": "chat",
  "price_basis": "official",
  "context_window": 1048576,
  "capabilities": ["function_calling", "prompt_caching", "reasoning"],
  "pricing": {
    "input_per_1m_tokens": 0.0,
    "cached_input_per_1m_tokens": 0.0,
    "output_per_1m_tokens": 0.0
  },
  "url": "https://oceantoken.ai/models/deepseek/deepseek-v4-pro"
}
```

(The numbers above are placeholders; see `data/models.json` for real values.)

## Try any of these models with one API key

Every model in this list can be called through [OceanToken](https://oceantoken.ai): one OpenAI-compatible API,
one key and one prepaid balance for language, image, video, speech and embedding models.
Change the base URL of the OpenAI SDK and keep your code:

```python
from openai import OpenAI
client = OpenAI(base_url="https://api.oceantoken.ai/v1", api_key="YOUR_OCEANTOKEN_KEY")
print(client.chat.completions.create(
    model="deepseek/deepseek-v4-pro",
    messages=[{"role": "user", "content": "Hello"}],
).choices[0].message.content)
```

More: [all models and live prices](https://oceantoken.ai/models) ·
[video models](https://oceantoken.ai/video) ·
[runnable examples](https://github.com/OceanTokenAI/oceantoken-examples) ·
[plugins for Claude Code, Codex, Cursor and Gemini CLI](https://github.com/OceanTokenAI/oceantoken-plugins)

## How the data is built

`scripts/build.py` reads OceanToken's public model catalog (the same data behind
[oceantoken.ai/models](https://oceantoken.ai/models)), keeps only public fields, converts every
price to one unit per model type, and writes the files in `data/`. A scheduled job runs it once a day
and commits only when something changed. Run it yourself:

```
python3 scripts/build.py
```

**Video priced per token.** Seedance is billed per 1M video tokens. Per-second prices use the
publisher's formula, `tokens = width x height x 24 fps x seconds / 1024`, at the publisher's 16:9
output sizes: 1280x720, 1920x1080 and 3840x2160 for every Seedance model, and at 480p 864x496 for the
Seedance 2.0 series (2.0, 2.0 fast, 2.0 mini) but 854x480 for the Seedance 2.5 series. These sizes
reproduce the per-video examples on the BytePlus ModelArk pricing page. Audio is included: Seedance
charges the same with or without generated audio. Video-to-video requests also bill the length of the
input clip, so they are not listed per second.

**Audio priced per token.** Where a model charges more for audio input than for text (for example
Gemini 2.5 Flash, 3 Flash and 3.1 Flash-Lite), `audio_input_per_1m_tokens` gives the audio price; an
empty cell means audio input costs the same as text. Token-priced text-to-speech models (such as Gemini
TTS) list `input_per_1m_tokens` (text in) and `audio_output_per_1m_tokens` (audio out) in
`data/models.json`.

**Spot checks.** Before release and then monthly, a sample of popular models is checked by hand
against the publishers' own pricing pages. Last check: 2026-12-02 (Gemini text, audio, TTS,
transcription and embedding prices; Seedance per-token and per-second prices).

Found a wrong price? Open an issue with a link to the publisher's pricing page and we will fix it.

## Cite

If you use this data in an article, a paper or a tool, please link back:

> AI Model Prices, OceanToken, https://github.com/OceanTokenAI/ai-model-prices (accessed YYYY-MM-DD).

## License

Data (`data/`, `CHANGES.md`): [CC BY 4.0](LICENSE-DATA). Code (`scripts/`): [MIT](LICENSE).
Model names are trademarks of their owners and are used only to identify each model.
