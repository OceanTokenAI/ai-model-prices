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

## Files

| File | What it is | Best for |
|---|---|---|
| [`data/prices.csv`](data/prices.csv) / [`data/prices.json`](data/prices.json) | One row per price point: `id, publisher, type, price, resolution, usd, unit, source_url, checked_on`. Every row links the publisher's own price page and the date it was checked. | Agents and programs: filter by `id` and `price`, no unit conversion needed. |
| [`data/history.csv`](data/history.csv) | Every dated change: `date, id, event, field, old, new` (event = added, removed or changed). | "When did this price change, and from what to what?" |
| [`data/models.json`](data/models.json) | The full record per model, including context window and link. | Apps that want one object per model. |
| [`data/llm.csv`](data/llm.csv), [`data/video.csv`](data/video.csv), [`data/image.csv`](data/image.csv) | Wide tables by model type. | Spreadsheets. |

Raw URLs are stable, so a script can read them directly, for example
`https://raw.githubusercontent.com/OceanTokenAI/ai-model-prices/main/data/prices.csv`.

**Only checked official prices are included.** A price is published only when every figure equals the
publisher's own price page; anything we could not match, or that the page does not show, is left out.

## Look up a price from the command line

![Terminal demo: looking up Claude Opus prices and the cost of a request, then the cost of a Seedance clip](assets/cli.gif)

No install and no account needed, only Node.js 18 or later:

```
npx github:OceanTokenAI/ai-model-prices claude opus
npx github:OceanTokenAI/ai-model-prices gpt-6 --in 20000 --out 1000 --cached 15000
npx github:OceanTokenAI/ai-model-prices seedance --seconds 5
npx github:OceanTokenAI/ai-model-prices --sort output --json
```

It reads the latest data from this repository and works offline with the bundled copy (`--offline`).
Token costs use the standard list price; long-context, batch and regional prices are not modelled.
If no cached price is listed for a model, `--cached` tokens are charged at its input price.

## Quick look

<!-- AUTO:START -->
_Last updated: **2026-12-30** (UTC). 87 models in `data/models.json`._

### Latest changes

No listed price changed in the last 30 days.

Added in the last 7 days: [anthropic/claude-opus-5.6](https://oceantoken.ai/models/anthropic/claude-opus-5.6), [anthropic/claude-sonnet-5.6](https://oceantoken.ai/models/anthropic/claude-sonnet-5.6), [google/gemini-4-carbon](https://oceantoken.ai/models/google/gemini-4-carbon), [google/gemini-4-neon](https://oceantoken.ai/models/google/gemini-4-neon), [minimax/minimax-m4](https://oceantoken.ai/models/minimax/minimax-m4), [openai/gpt-4.1](https://oceantoken.ai/models/openai/gpt-4.1), [openai/gpt-4o](https://oceantoken.ai/models/openai/gpt-4o), [openai/gpt-5](https://oceantoken.ai/models/openai/gpt-5), [openai/gpt-5-mini](https://oceantoken.ai/models/openai/gpt-5-mini), [openai/gpt-5-nano](https://oceantoken.ai/models/openai/gpt-5-nano), [openai/gpt-5-pro](https://oceantoken.ai/models/openai/gpt-5-pro), [openai/gpt-5.1](https://oceantoken.ai/models/openai/gpt-5.1), [openai/gpt-5.4-nano](https://oceantoken.ai/models/openai/gpt-5.4-nano), [qwen/qwen4-max](https://oceantoken.ai/models/qwen/qwen4-max), [z-ai/glm-4.7](https://oceantoken.ai/models/z-ai/glm-4.7), [z-ai/glm-5.4](https://oceantoken.ai/models/z-ai/glm-5.4).

Full log: [CHANGES.md](CHANGES.md) · [`data/history.csv`](data/history.csv)

### Language models from the leading labs (USD per 1M tokens, publisher list price)

Every other model is in [`data/llm.csv`](data/llm.csv). **Checked** links the publisher's own price page each price was checked against.

| Model | Input | Cached input | Output | Context | Checked |
|---|---:|---:|---:|---:|:---:|
| [anthropic/claude-fable-5](https://oceantoken.ai/models/anthropic/claude-fable-5) | $10.00 | $1.00 | $50.00 | 1,000,000 | [yes](https://platform.claude.com/docs/en/about-claude/pricing) |
| [anthropic/claude-fable-5.1](https://oceantoken.ai/models/anthropic/claude-fable-5.1) | $10.00 | $0.25 | $50.00 | 1,000,000 | [yes](https://platform.claude.com/docs/en/about-claude/pricing) |
| [anthropic/claude-fable-5.2](https://oceantoken.ai/models/anthropic/claude-fable-5.2) | $8.00 | $0.20 | $40.00 | 1,000,000 | [yes](https://platform.claude.com/docs/en/about-claude/pricing) |
| [anthropic/claude-haiku-4.5](https://oceantoken.ai/models/anthropic/claude-haiku-4.5) | $1.00 | $0.10 | $5.00 | 200,000 | [yes](https://platform.claude.com/docs/en/about-claude/pricing) |
| [anthropic/claude-haiku-5.5](https://oceantoken.ai/models/anthropic/claude-haiku-5.5) | $0.10 | $0.01 | $0.50 | 1,000,000 | [yes](https://platform.claude.com/docs/en/about-claude/pricing) |
| [anthropic/claude-opus-4.5](https://oceantoken.ai/models/anthropic/claude-opus-4.5) | $5.00 | $0.50 | $25.00 | 200,000 | [yes](https://platform.claude.com/docs/en/about-claude/pricing) |
| [anthropic/claude-opus-4.6](https://oceantoken.ai/models/anthropic/claude-opus-4.6) | $5.00 | $0.50 | $25.00 | 1,000,000 | [yes](https://platform.claude.com/docs/en/about-claude/pricing) |
| [anthropic/claude-opus-4.7](https://oceantoken.ai/models/anthropic/claude-opus-4.7) | $5.00 | $0.50 | $25.00 | 1,000,000 | [yes](https://platform.claude.com/docs/en/about-claude/pricing) |
| [anthropic/claude-opus-4.8](https://oceantoken.ai/models/anthropic/claude-opus-4.8) | $5.00 | $0.50 | $25.00 | 1,000,000 | [yes](https://platform.claude.com/docs/en/about-claude/pricing) |
| [anthropic/claude-opus-5](https://oceantoken.ai/models/anthropic/claude-opus-5) | $5.00 | $0.50 | $25.00 | 1,000,000 | [yes](https://platform.claude.com/docs/en/about-claude/pricing) |
| [anthropic/claude-opus-5.5](https://oceantoken.ai/models/anthropic/claude-opus-5.5) | $4.00 | $0.20 | $20.00 | 1,000,000 | [yes](https://platform.claude.com/docs/en/about-claude/pricing) |
| [anthropic/claude-opus-5.6](https://oceantoken.ai/models/anthropic/claude-opus-5.6) | $4.00 | $0.20 | $20.00 | 1,000,000 | [yes](https://platform.claude.com/docs/en/about-claude/pricing) |
| [anthropic/claude-sonnet-4.6](https://oceantoken.ai/models/anthropic/claude-sonnet-4.6) | $3.00 | $0.30 | $15.00 | 1,000,000 | [yes](https://platform.claude.com/docs/en/about-claude/pricing) |
| [anthropic/claude-sonnet-5](https://oceantoken.ai/models/anthropic/claude-sonnet-5) | $2.00 | $0.20 | $10.00 | 1,000,000 | [yes](https://platform.claude.com/docs/en/about-claude/pricing) |
| [anthropic/claude-sonnet-5.5](https://oceantoken.ai/models/anthropic/claude-sonnet-5.5) | $2.00 | $0.10 | $10.00 | 1,000,000 | [yes](https://platform.claude.com/docs/en/about-claude/pricing) |
| [anthropic/claude-sonnet-5.6](https://oceantoken.ai/models/anthropic/claude-sonnet-5.6) | $2.00 | $0.10 | $10.00 | 1,000,000 | [yes](https://platform.claude.com/docs/en/about-claude/pricing) |
| [deepseek/deepseek-v4-pro](https://oceantoken.ai/models/deepseek/deepseek-v4-pro) | $1.32 | $0.044 | $3.96 | 1,048,576 | [yes](https://api-docs.deepseek.com/quick_start/pricing) |
| [google/gemini-3-flash-preview](https://oceantoken.ai/models/google/gemini-3-flash-preview) | $0.50 | — | $3.00 | 1,048,576 | [yes](https://aistudio.google.com/docs/pricing) |
| [google/gemini-3.1-flash-lite](https://oceantoken.ai/models/google/gemini-3.1-flash-lite) | $0.25 | — | $1.50 | 1,048,576 | [yes](https://aistudio.google.com/docs/pricing) |
| [google/gemini-3.1-pro-preview](https://oceantoken.ai/models/google/gemini-3.1-pro-preview) | $2.00 | — | $12.00 | 1,048,576 | [yes](https://aistudio.google.com/docs/pricing) |
| [google/gemini-3.1-pro-preview-customtools](https://oceantoken.ai/models/google/gemini-3.1-pro-preview-customtools) | $2.00 | — | $12.00 | 1,048,576 | [yes](https://aistudio.google.com/docs/pricing) |
| [google/gemini-3.5-flash](https://oceantoken.ai/models/google/gemini-3.5-flash) | $1.50 | — | $9.00 | 1,048,576 | [yes](https://cloud.google.com/vertex-ai/generative-ai/pricing) |
| [google/gemini-3.5-flash-lite](https://oceantoken.ai/models/google/gemini-3.5-flash-lite) | $0.30 | — | $2.50 | 1,048,576 | [yes](https://aistudio.google.com/docs/pricing) |
| [google/gemini-4-carbon](https://oceantoken.ai/models/google/gemini-4-carbon) | $4.00 | $0.20 | $20.00 | 1,048,576 | [yes](https://aistudio.google.com/docs/pricing) |
| [google/gemini-4-neon](https://oceantoken.ai/models/google/gemini-4-neon) | $3.00 | $0.15 | $15.00 | 1,048,576 | [yes](https://aistudio.google.com/docs/pricing) |
| [minimax/minimax-m3](https://oceantoken.ai/models/minimax/minimax-m3) | $0.30 | $0.06 | $1.20 | 524,288 | [yes](https://platform.minimax.io/docs/guides/pricing) |
| [minimax/minimax-m3.1-flash](https://oceantoken.ai/models/minimax/minimax-m3.1-flash) | $0.15 | $0.015 | $0.60 | 1,048,576 | [yes](https://platform.minimax.io/docs/guides/pricing) |
| [minimax/minimax-m4](https://oceantoken.ai/models/minimax/minimax-m4) | $0.80 | $0.05 | $3.10 | 1,048,576 | [yes](https://platform.minimax.io/docs/guides/pricing) |
| [mistralai/mistral-large-4-0](https://oceantoken.ai/models/mistralai/mistral-large-4-0) | $0.70 | $0.07 | $2.10 | 1,048,576 | [yes](https://docs.mistral.ai/inference/pricing) |
| [moonshotai/kimi-k3](https://oceantoken.ai/models/moonshotai/kimi-k3) | $3.00 | $0.30 | $15.00 | 1,048,576 | [yes](https://platform.kimi.ai/docs/pricing/chat) |
| [moonshotai/kimi-k3.1-pro](https://oceantoken.ai/models/moonshotai/kimi-k3.1-pro) | $2.00 | $0.20 | $10.00 | 1,048,576 | [yes](https://platform.kimi.ai/docs/pricing/chat) |
| [openai/gpt-4.1](https://oceantoken.ai/models/openai/gpt-4.1) | $2.00 | $0.50 | $8.00 | 1,047,576 | [yes](https://developers.openai.com/api/docs/models/gpt-4.1) |
| [openai/gpt-4o](https://oceantoken.ai/models/openai/gpt-4o) | $2.50 | $1.25 | $10.00 | 128,000 | [yes](https://developers.openai.com/api/docs/models/gpt-4o) |
| [openai/gpt-5-mini](https://oceantoken.ai/models/openai/gpt-5-mini) | $0.25 | — | $2.00 | 400,000 | [yes](https://developers.openai.com/api/docs/models/gpt-5-mini) |
| [openai/gpt-5.1](https://oceantoken.ai/models/openai/gpt-5.1) | $1.25 | $0.125 | $10.00 | 400,000 | [yes](https://developers.openai.com/api/docs/models/gpt-5.1) |
| [openai/gpt-5.2](https://oceantoken.ai/models/openai/gpt-5.2) | $1.75 | $0.175 | $14.00 | 400,000 | [yes](https://developers.openai.com/api/docs/pricing) |
| [openai/gpt-5.3-codex](https://oceantoken.ai/models/openai/gpt-5.3-codex) | $1.75 | $0.175 | $14.00 | 400,000 | [yes](https://developers.openai.com/api/docs/models/gpt-5.3-codex) |
| [openai/gpt-5.4](https://oceantoken.ai/models/openai/gpt-5.4) | $2.50 | $0.25 | $15.00 | 1,050,000 | [yes](https://developers.openai.com/api/docs/pricing) |
| [openai/gpt-5.4-mini](https://oceantoken.ai/models/openai/gpt-5.4-mini) | $0.75 | $0.075 | $4.50 | 400,000 | [yes](https://developers.openai.com/api/docs/pricing) |
| [openai/gpt-5.4-nano](https://oceantoken.ai/models/openai/gpt-5.4-nano) | $0.20 | $0.02 | $1.25 | 400,000 | [yes](https://developers.openai.com/api/docs/models/gpt-5.4-nano) |
| [openai/gpt-5.5](https://oceantoken.ai/models/openai/gpt-5.5) | $5.00 | $0.50 | $30.00 | 1,050,000 | [yes](https://developers.openai.com/api/docs/pricing) |
| [openai/gpt-5.5-pro](https://oceantoken.ai/models/openai/gpt-5.5-pro) | $30.00 | — | $180.00 | 1,050,000 | [yes](https://developers.openai.com/api/docs/pricing) |
| [openai/gpt-5.6-luna](https://oceantoken.ai/models/openai/gpt-5.6-luna) | $0.20 | $0.02 | $1.20 | 1,050,000 | [yes](https://developers.openai.com/api/docs/pricing) |
| [openai/gpt-5.6-sol](https://oceantoken.ai/models/openai/gpt-5.6-sol) | $5.00 | $0.50 | $30.00 | 1,050,000 | [yes](https://developers.openai.com/api/docs/pricing) |
| [openai/gpt-5.6-terra](https://oceantoken.ai/models/openai/gpt-5.6-terra) | $2.00 | $0.20 | $12.00 | 1,050,000 | [yes](https://developers.openai.com/api/docs/pricing) |
| [openai/gpt-6-astra](https://oceantoken.ai/models/openai/gpt-6-astra) | $10.00 | $1.00 | $50.00 | 1,050,000 | [yes](https://developers.openai.com/api/docs/pricing) |
| [openai/gpt-6-luna](https://oceantoken.ai/models/openai/gpt-6-luna) | $0.10 | $0.01 | $0.50 | 1,050,000 | [yes](https://developers.openai.com/api/docs/pricing) |
| [openai/gpt-6-sol](https://oceantoken.ai/models/openai/gpt-6-sol) | $2.00 | $0.20 | $10.00 | 1,050,000 | [yes](https://developers.openai.com/api/docs/pricing) |
| [openai/gpt-6.1-sol](https://oceantoken.ai/models/openai/gpt-6.1-sol) | $2.00 | $0.10 | $10.00 | 1,050,000 | [yes](https://developers.openai.com/api/docs/pricing) |
| [openai/gpt-6.1-terra](https://oceantoken.ai/models/openai/gpt-6.1-terra) | $1.00 | $0.05 | $5.00 | 1,050,000 | [yes](https://developers.openai.com/api/docs/pricing) |
| [openai/gpt-6.2-astra](https://oceantoken.ai/models/openai/gpt-6.2-astra) | $8.00 | $0.40 | $40.00 | 1,050,000 | [yes](https://developers.openai.com/api/docs/pricing) |
| [openai/gpt-6.2-sol](https://oceantoken.ai/models/openai/gpt-6.2-sol) | $2.00 | $0.10 | $10.00 | 1,050,000 | [yes](https://developers.openai.com/api/docs/pricing) |
| [openai/gpt-6.3-astra](https://oceantoken.ai/models/openai/gpt-6.3-astra) | $8.00 | $0.40 | $40.00 | 1,050,000 | [yes](https://developers.openai.com/api/docs/pricing) |
| [qwen/qwen3.8-omni-flash](https://oceantoken.ai/models/qwen/qwen3.8-omni-flash) | $0.15 | $0.016 | $0.47 | 983,616 | [yes](https://www.alibabacloud.com/help/en/model-studio/model-pricing) |
| [qwen/qwen4-max](https://oceantoken.ai/models/qwen/qwen4-max) | $1.50 | — | $4.50 | 1,000,000 | [yes](https://www.alibabacloud.com/help/en/model-studio/model-pricing) |
| [x-ai/grok-4.20](https://oceantoken.ai/models/x-ai/grok-4.20) | $1.25 | $0.20 | $2.50 | 2,000,000 | [yes](https://docs.grok.com/docs/models) |
| [x-ai/grok-4.20-multi-agent](https://oceantoken.ai/models/x-ai/grok-4.20-multi-agent) | $1.25 | $0.20 | $2.50 | 2,000,000 | [yes](https://docs.grok.com/docs/models) |
| [x-ai/grok-4.3](https://oceantoken.ai/models/x-ai/grok-4.3) | $1.25 | $0.20 | $2.50 | 1,000,000 | [yes](https://docs.grok.com/docs/models) |
| [x-ai/grok-4.5](https://oceantoken.ai/models/x-ai/grok-4.5) | $2.00 | $0.30 | $6.00 | 500,000 | [yes](https://docs.grok.com/docs/models) |
| [x-ai/grok-4.6](https://oceantoken.ai/models/x-ai/grok-4.6) | $2.00 | $0.50 | $6.00 | 500,000 | [yes](https://docs.grok.com/docs/models) |
| [x-ai/grok-4.7](https://oceantoken.ai/models/x-ai/grok-4.7) | $2.00 | $0.50 | $6.00 | 500,000 | [yes](https://docs.grok.com/docs/models) |
| [z-ai/glm-4.6](https://oceantoken.ai/models/z-ai/glm-4.6) | $0.60 | $0.11 | $2.20 | 202,752 | [yes](https://docs.z.ai/guides/overview/pricing) |
| [z-ai/glm-4.7](https://oceantoken.ai/models/z-ai/glm-4.7) | $0.60 | $0.11 | $2.20 | 202,752 | [yes](https://docs.z.ai/guides/overview/pricing) |
| [z-ai/glm-5](https://oceantoken.ai/models/z-ai/glm-5) | $1.00 | $0.20 | $3.20 | 204,800 | [yes](https://docs.z.ai/guides/overview/pricing) |
| [z-ai/glm-5.1](https://oceantoken.ai/models/z-ai/glm-5.1) | $1.40 | $0.26 | $4.40 | 202,752 | [yes](https://docs.z.ai/guides/overview/pricing) |
| [z-ai/glm-5.2](https://oceantoken.ai/models/z-ai/glm-5.2) | $1.40 | $0.26 | $4.40 | 1,048,576 | [yes](https://docs.z.ai/guides/overview/pricing) |
| [z-ai/glm-5.3](https://oceantoken.ai/models/z-ai/glm-5.3) | $1.40 | $0.26 | $4.40 | 1,048,576 | [yes](https://docs.z.ai/guides/overview/pricing) |
| [z-ai/glm-5.3-flash](https://oceantoken.ai/models/z-ai/glm-5.3-flash) | $0.15 | $0.03 | $0.50 | 1,048,576 | [yes](https://docs.z.ai/guides/overview/pricing) |
| [z-ai/glm-5.3-flashx](https://oceantoken.ai/models/z-ai/glm-5.3-flashx) | $0.37 | $0.075 | $1.25 | 1,048,576 | [yes](https://docs.z.ai/guides/overview/pricing) |
| [z-ai/glm-5.4](https://oceantoken.ai/models/z-ai/glm-5.4) | $1.40 | $0.26 | $4.40 | 1,048,576 | [yes](https://docs.z.ai/guides/overview/pricing) |

### Video models (USD per second, lowest listed tier)

| Model | From / second | Resolutions |
|---|---:|---|
| [bytedance/seedance-2.0-mini](https://oceantoken.ai/models/bytedance/seedance-2.0-mini) | $0.0352 | 480p, 720p |
| [bytedance/seedance-2.0-fast](https://oceantoken.ai/models/bytedance/seedance-2.0-fast) | $0.0562 | 480p, 720p |
| [bytedance/seedance-2.5-flash](https://oceantoken.ai/models/bytedance/seedance-2.5-flash) | $0.0673 | 480p, 720p |
| [bytedance/seedance-2.0](https://oceantoken.ai/models/bytedance/seedance-2.0) | $0.0703 | 1080p, 480p, 4k, 720p |
| [bytedance/seedance-2.5](https://oceantoken.ai/models/bytedance/seedance-2.5) | $0.1028 | 1080p, 480p, 720p |
| [bytedance/seedance-2.6](https://oceantoken.ai/models/bytedance/seedance-2.6) | $0.2527 | 1080p, 4k, 720p |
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
[plugins for Claude Code, Codex, Cursor and Gemini CLI](https://github.com/OceanTokenAI/oceantoken-plugins-clean)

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
transcription and embedding prices; Seedance per-token and per-second prices). `checked_on` in
`data/prices.csv` gives the date for each model.

Found a wrong price, or missing a model? [Open an issue](https://github.com/OceanTokenAI/ai-model-prices/issues/new/choose)
with a link to the publisher's pricing page and we will check it.

## Cite

If you use this data in an article, a paper or a tool, please link back:

> AI Model Prices, OceanToken, https://github.com/OceanTokenAI/ai-model-prices (accessed YYYY-MM-DD).

## License

Data (`data/`, `CHANGES.md`): [CC BY 4.0](LICENSE-DATA). Code (`scripts/`): [MIT](LICENSE).
Model names are trademarks of their owners and are used only to identify each model.
