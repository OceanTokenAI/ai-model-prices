# AI Model Prices

**Open, daily-updated API list prices for leading AI models: language models per 1M tokens, video per second. Each price says whether it was checked against the publisher's own price page (`official`, with the link) or not yet (`list_unverified`).**
JSON and CSV. Free to use under CC BY 4.0. Maintained by [OceanToken](https://oceantoken.ai).

[![data: CC BY 4.0](https://img.shields.io/badge/data-CC%20BY%204.0-2359A8)](LICENSE-DATA)
[![code: MIT](https://img.shields.io/badge/code-MIT-blue)](LICENSE)
[![updated daily](https://img.shields.io/badge/updated-daily-157A41)](CHANGES.md)

Model prices change every week, and every provider writes them differently: per token, per 1K, per 1M,
per image, per second of video, per resolution. This repository keeps one clean, dated copy of them,
so you can compare models, budget a project, or feed real numbers to your own tools and agents.

- **Language models**: input, cached input and output price per 1M tokens, plus context window.
- **Video models**: price per second, by resolution where the publisher prices it that way.
- **Speech, transcription and embedding models**: per 1M tokens where the publisher's price has been checked.
- **Every change is logged** in [CHANGES.md](CHANGES.md), and git history keeps every daily snapshot.

## Quick look

<!-- AUTO:START -->
_Last updated: **2026-12-18** (UTC). 178 models in `data/models.json`._

### Language models from the leading labs (USD per 1M tokens, publisher list price)

Every other model is in [`data/llm.csv`](data/llm.csv). **Checked** links the publisher's own price page for prices checked against it (`price_basis: official`); the rest are list prices not yet checked (`price_basis: list_unverified`).

| Model | Input | Cached input | Output | Context | Checked |
|---|---:|---:|---:|---:|:---:|
| [anthropic/claude-fable-5](https://oceantoken.ai/models/anthropic/claude-fable-5) | $10.00 | $1.00 | $50.00 | 1,000,000 | — |
| [anthropic/claude-fable-5.1](https://oceantoken.ai/models/anthropic/claude-fable-5.1) | $10.00 | $0.25 | $50.00 | 1,000,000 | — |
| [anthropic/claude-fable-5.2](https://oceantoken.ai/models/anthropic/claude-fable-5.2) | $8.00 | $0.20 | $40.00 | 1,000,000 | — |
| [anthropic/claude-haiku-4.5](https://oceantoken.ai/models/anthropic/claude-haiku-4.5) | $1.00 | $0.10 | $5.00 | 200,000 | — |
| [anthropic/claude-haiku-5.5](https://oceantoken.ai/models/anthropic/claude-haiku-5.5) | $0.10 | $0.01 | $0.50 | 1,000,000 | — |
| [anthropic/claude-opus-4.5](https://oceantoken.ai/models/anthropic/claude-opus-4.5) | $5.00 | $0.50 | $25.00 | 200,000 | — |
| [anthropic/claude-opus-4.6](https://oceantoken.ai/models/anthropic/claude-opus-4.6) | $5.00 | $0.50 | $25.00 | 1,000,000 | — |
| [anthropic/claude-opus-4.7](https://oceantoken.ai/models/anthropic/claude-opus-4.7) | $5.00 | $0.50 | $25.00 | 1,000,000 | — |
| [anthropic/claude-opus-4.8](https://oceantoken.ai/models/anthropic/claude-opus-4.8) | $5.00 | $0.50 | $25.00 | 1,000,000 | — |
| [anthropic/claude-opus-5](https://oceantoken.ai/models/anthropic/claude-opus-5) | $5.00 | $0.50 | $25.00 | 1,000,000 | — |
| [anthropic/claude-opus-5.5](https://oceantoken.ai/models/anthropic/claude-opus-5.5) | $4.00 | $0.20 | $20.00 | 1,000,000 | — |
| [anthropic/claude-sonnet-4.6](https://oceantoken.ai/models/anthropic/claude-sonnet-4.6) | $3.00 | $0.30 | $15.00 | 1,000,000 | — |
| [anthropic/claude-sonnet-5](https://oceantoken.ai/models/anthropic/claude-sonnet-5) | $2.00 | $0.20 | $10.00 | 1,000,000 | — |
| [anthropic/claude-sonnet-5.5](https://oceantoken.ai/models/anthropic/claude-sonnet-5.5) | $2.00 | $0.10 | $10.00 | 1,000,000 | — |
| [bytedance-seed/seed-2-1-turbo](https://oceantoken.ai/models/bytedance-seed/seed-2-1-turbo) | $0.50 | — | $2.50 | 262,144 | — |
| [bytedance-seed/seed-2.0-lite](https://oceantoken.ai/models/bytedance-seed/seed-2.0-lite) | $0.25 | — | $2.00 | 262,144 | — |
| [bytedance-seed/seed-2.0-mini](https://oceantoken.ai/models/bytedance-seed/seed-2.0-mini) | $0.10 | — | $0.40 | 262,144 | — |
| [deepseek/deepseek-chat](https://oceantoken.ai/models/deepseek/deepseek-chat) | $0.27 | $0.07 | $1.10 | 128,000 | — |
| [deepseek/deepseek-chat-v3.1](https://oceantoken.ai/models/deepseek/deepseek-chat-v3.1) | $0.56 | $0.07 | $1.68 | 163,840 | — |
| [deepseek/deepseek-r1-0528](https://oceantoken.ai/models/deepseek/deepseek-r1-0528) | $0.55 | $0.14 | $2.19 | 163,840 | — |
| [deepseek/deepseek-v3.2](https://oceantoken.ai/models/deepseek/deepseek-v3.2) | $0.28 | $0.028 | $0.42 | 163,840 | — |
| [deepseek/deepseek-v4-flash](https://oceantoken.ai/models/deepseek/deepseek-v4-flash) | $0.44 | $0.014 | $1.32 | 1,048,576 | — |
| [deepseek/deepseek-v4-pro](https://oceantoken.ai/models/deepseek/deepseek-v4-pro) | $1.32 | $0.044 | $3.96 | 1,048,576 | — |
| [deepseek/deepseek-v4.1-flash-1017](https://oceantoken.ai/models/deepseek/deepseek-v4.1-flash-1017) | $0.30 | $0.006 | $1.20 | 1,048,576 | — |
| [google/gemini-3-flash-preview](https://oceantoken.ai/models/google/gemini-3-flash-preview) | $0.50 | — | $3.00 | 1,048,576 | [yes](https://aistudio.google.com/docs/pricing) |
| [google/gemini-3.1-flash-lite](https://oceantoken.ai/models/google/gemini-3.1-flash-lite) | $0.25 | — | $1.50 | 1,048,576 | [yes](https://aistudio.google.com/docs/pricing) |
| [google/gemini-3.1-pro-preview](https://oceantoken.ai/models/google/gemini-3.1-pro-preview) | $2.00 | — | $12.00 | 1,048,576 | [yes](https://aistudio.google.com/docs/pricing) |
| [google/gemini-3.1-pro-preview-customtools](https://oceantoken.ai/models/google/gemini-3.1-pro-preview-customtools) | $2.00 | — | $12.00 | 1,048,576 | [yes](https://aistudio.google.com/docs/pricing) |
| [google/gemini-3.5-flash](https://oceantoken.ai/models/google/gemini-3.5-flash) | $1.50 | — | $9.00 | 1,048,576 | [yes](https://cloud.google.com/vertex-ai/generative-ai/pricing) |
| [google/gemini-3.5-flash-lite](https://oceantoken.ai/models/google/gemini-3.5-flash-lite) | $0.30 | — | $2.50 | 1,048,576 | [yes](https://aistudio.google.com/docs/pricing) |
| [google/gemma-4-26b-a4b-it](https://oceantoken.ai/models/google/gemma-4-26b-a4b-it) | $0.15 | — | $0.60 | 262,144 | — |
| [meta/muse-spark-1.3](https://oceantoken.ai/models/meta/muse-spark-1.3) | $1.25 | $0.15 | $4.25 | 1,048,576 | — |
| [minimax/minimax-m2.5](https://oceantoken.ai/models/minimax/minimax-m2.5) | $0.30 | $0.03 | $1.20 | 65,536 | — |
| [minimax/minimax-m3](https://oceantoken.ai/models/minimax/minimax-m3) | $0.30 | $0.06 | $1.20 | 524,288 | — |
| [minimax/minimax-m3.1-flash](https://oceantoken.ai/models/minimax/minimax-m3.1-flash) | $0.15 | $0.015 | $0.60 | 1,048,576 | — |
| [mistralai/ministral-14b-2512](https://oceantoken.ai/models/mistralai/ministral-14b-2512) | $0.20 | $0.02 | $0.20 | 262,144 | — |
| [mistralai/ministral-3b-2512](https://oceantoken.ai/models/mistralai/ministral-3b-2512) | $0.10 | $0.01 | $0.10 | 131,072 | — |
| [mistralai/ministral-8b-2512](https://oceantoken.ai/models/mistralai/ministral-8b-2512) | $0.15 | $0.015 | $0.15 | 262,144 | — |
| [mistralai/mistral-large-4-0](https://oceantoken.ai/models/mistralai/mistral-large-4-0) | $0.70 | $0.07 | $2.10 | 1,048,576 | — |
| [mistralai/mistral-medium-3-5](https://oceantoken.ai/models/mistralai/mistral-medium-3-5) | $1.50 | — | $7.50 | 262,144 | — |
| [mistralai/mistral-saba](https://oceantoken.ai/models/mistralai/mistral-saba) | $0.20 | $0.02 | $0.60 | 32,768 | — |
| [mistralai/mistral-small-2603](https://oceantoken.ai/models/mistralai/mistral-small-2603) | $0.15 | $0.015 | $0.60 | 262,144 | — |
| [moonshotai/kimi-k2.5](https://oceantoken.ai/models/moonshotai/kimi-k2.5) | $0.60 | $0.10 | $3.00 | 262,144 | — |
| [moonshotai/kimi-k2.6](https://oceantoken.ai/models/moonshotai/kimi-k2.6) | $0.95 | $0.16 | $4.00 | 262,144 | — |
| [moonshotai/kimi-k2.7-code](https://oceantoken.ai/models/moonshotai/kimi-k2.7-code) | $0.95 | $0.19 | $4.00 | 262,144 | — |
| [moonshotai/kimi-k3](https://oceantoken.ai/models/moonshotai/kimi-k3) | $3.00 | $0.30 | $15.00 | 1,048,576 | — |
| [moonshotai/kimi-k3.1-pro](https://oceantoken.ai/models/moonshotai/kimi-k3.1-pro) | $2.00 | $0.20 | $10.00 | 1,048,576 | — |
| [openai/gpt-4.1](https://oceantoken.ai/models/openai/gpt-4.1) | $2.00 | $0.50 | $8.00 | 1,047,576 | — |
| [openai/gpt-4.1-nano](https://oceantoken.ai/models/openai/gpt-4.1-nano) | $0.10 | $0.03 | $0.40 | 1,047,576 | — |
| [openai/gpt-4o](https://oceantoken.ai/models/openai/gpt-4o) | $2.50 | $1.25 | $10.00 | 128,000 | — |
| [openai/gpt-4o-2024-11-20](https://oceantoken.ai/models/openai/gpt-4o-2024-11-20) | $2.50 | $1.25 | $10.00 | 128,000 | — |
| [openai/gpt-5-mini](https://oceantoken.ai/models/openai/gpt-5-mini) | $0.25 | $0.03 | $2.00 | 400,000 | — |
| [openai/gpt-5.1](https://oceantoken.ai/models/openai/gpt-5.1) | $1.25 | $0.125 | $10.00 | 400,000 | — |
| [openai/gpt-5.2](https://oceantoken.ai/models/openai/gpt-5.2) | $1.75 | $0.175 | $14.00 | 400,000 | — |
| [openai/gpt-5.3-codex](https://oceantoken.ai/models/openai/gpt-5.3-codex) | $1.75 | $0.175 | $14.00 | 400,000 | — |
| [openai/gpt-5.4](https://oceantoken.ai/models/openai/gpt-5.4) | $2.50 | $0.25 | $15.00 | 1,050,000 | — |
| [openai/gpt-5.4-mini](https://oceantoken.ai/models/openai/gpt-5.4-mini) | $0.75 | $0.075 | $4.50 | 400,000 | — |
| [openai/gpt-5.4-nano](https://oceantoken.ai/models/openai/gpt-5.4-nano) | $0.20 | $0.02 | $1.25 | 400,000 | — |
| [openai/gpt-5.4-pro](https://oceantoken.ai/models/openai/gpt-5.4-pro) | $30.00 | $3.00 | $180.00 | 1,050,000 | — |
| [openai/gpt-5.5](https://oceantoken.ai/models/openai/gpt-5.5) | $5.00 | $0.50 | $30.00 | 1,050,000 | — |
| [openai/gpt-5.5-pro](https://oceantoken.ai/models/openai/gpt-5.5-pro) | $30.00 | — | $180.00 | 1,050,000 | — |
| [openai/gpt-5.6-luna](https://oceantoken.ai/models/openai/gpt-5.6-luna) | $0.20 | $0.02 | $1.20 | 1,050,000 | — |
| [openai/gpt-5.6-luna-pro](https://oceantoken.ai/models/openai/gpt-5.6-luna-pro) | $0.20 | $0.02 | $1.20 | 1,050,000 | — |
| [openai/gpt-5.6-sol](https://oceantoken.ai/models/openai/gpt-5.6-sol) | $5.00 | $0.50 | $30.00 | 1,050,000 | — |
| [openai/gpt-5.6-sol-pro](https://oceantoken.ai/models/openai/gpt-5.6-sol-pro) | $5.00 | $0.50 | $30.00 | 1,050,000 | — |
| [openai/gpt-5.6-terra](https://oceantoken.ai/models/openai/gpt-5.6-terra) | $2.00 | $0.20 | $12.00 | 1,050,000 | — |
| [openai/gpt-5.6-terra-pro](https://oceantoken.ai/models/openai/gpt-5.6-terra-pro) | $2.00 | $0.20 | $12.00 | 1,050,000 | — |
| [openai/gpt-6-astra](https://oceantoken.ai/models/openai/gpt-6-astra) | $10.00 | $1.00 | $50.00 | 1,050,000 | — |
| [openai/gpt-6-astra-pro](https://oceantoken.ai/models/openai/gpt-6-astra-pro) | $10.00 | $1.00 | $50.00 | 1,050,000 | — |
| [openai/gpt-6-luna](https://oceantoken.ai/models/openai/gpt-6-luna) | $0.10 | $0.01 | $0.50 | 1,050,000 | — |
| [openai/gpt-6-luna-pro](https://oceantoken.ai/models/openai/gpt-6-luna-pro) | $0.10 | $0.01 | $0.50 | 1,050,000 | — |
| [openai/gpt-6-sol](https://oceantoken.ai/models/openai/gpt-6-sol) | $2.00 | $0.20 | $10.00 | 1,050,000 | — |
| [openai/gpt-6-sol-pro](https://oceantoken.ai/models/openai/gpt-6-sol-pro) | $2.00 | $0.20 | $10.00 | 1,050,000 | — |
| [openai/gpt-6.1-sol](https://oceantoken.ai/models/openai/gpt-6.1-sol) | $2.00 | $0.10 | $10.00 | 1,050,000 | — |
| [openai/gpt-6.1-sol-pro](https://oceantoken.ai/models/openai/gpt-6.1-sol-pro) | $2.00 | $0.10 | $10.00 | 1,050,000 | — |
| [openai/gpt-6.1-terra](https://oceantoken.ai/models/openai/gpt-6.1-terra) | $1.00 | $0.05 | $5.00 | 1,050,000 | — |
| [openai/gpt-6.2-astra](https://oceantoken.ai/models/openai/gpt-6.2-astra) | $8.00 | $0.40 | $40.00 | 1,050,000 | — |
| [openai/gpt-6.2-sol](https://oceantoken.ai/models/openai/gpt-6.2-sol) | $2.00 | $0.10 | $10.00 | 1,050,000 | — |
| [openai/gpt-6.3-astra](https://oceantoken.ai/models/openai/gpt-6.3-astra) | $8.00 | $0.40 | $40.00 | 1,050,000 | — |
| [openai/gpt-chat-latest](https://oceantoken.ai/models/openai/gpt-chat-latest) | $5.00 | $0.50 | $30.00 | 400,000 | — |
| [qwen/qwen-plus](https://oceantoken.ai/models/qwen/qwen-plus) | $0.26 | $0.052 | $0.78 | 995,904 | — |
| [qwen/qwen3-coder-flash](https://oceantoken.ai/models/qwen/qwen3-coder-flash) | $0.195 | $0.039 | $0.975 | 997,952 | — |
| [qwen/qwen3.5-27b](https://oceantoken.ai/models/qwen/qwen3.5-27b) | $0.195 | — | $1.56 | 258,048 | — |
| [qwen/qwen3.5-35b-a3b](https://oceantoken.ai/models/qwen/qwen3.5-35b-a3b) | $0.1625 | — | $1.30 | 258,048 | — |
| [qwen/qwen3.5-plus-20260420](https://oceantoken.ai/models/qwen/qwen3.5-plus-20260420) | $0.30 | — | $1.80 | 983,616 | — |
| [qwen/qwen3.6-27b](https://oceantoken.ai/models/qwen/qwen3.6-27b) | $0.45 | — | $2.70 | 258,048 | — |
| [qwen/qwen3.6-flash](https://oceantoken.ai/models/qwen/qwen3.6-flash) | $0.1875 | — | $1.12 | 983,616 | — |
| [qwen/qwen3.6-plus](https://oceantoken.ai/models/qwen/qwen3.6-plus) | $0.325 | — | $1.95 | 983,616 | — |
| [qwen/qwen3.7-flash](https://oceantoken.ai/models/qwen/qwen3.7-flash) | $0.03 | $0.006 | $0.13 | 983,616 | — |
| [qwen/qwen3.7-max](https://oceantoken.ai/models/qwen/qwen3.7-max) | $1.48 | $0.295 | $4.42 | 983,616 | — |
| [qwen/qwen3.7-plus](https://oceantoken.ai/models/qwen/qwen3.7-plus) | $0.40 | $0.08 | $1.60 | 983,616 | — |
| [qwen/qwen3.8-2.4t-a95b](https://oceantoken.ai/models/qwen/qwen3.8-2.4t-a95b) | $2.00 | $0.25 | $6.00 | 1,000,000 | — |
| [qwen/qwen3.8-27b](https://oceantoken.ai/models/qwen/qwen3.8-27b) | $0.425 | $0.085 | $2.55 | 1,024,000 | — |
| [qwen/qwen3.8-flash](https://oceantoken.ai/models/qwen/qwen3.8-flash) | $0.15 | $0.016 | $0.47 | 983,616 | — |
| [qwen/qwen3.8-max-0902](https://oceantoken.ai/models/qwen/qwen3.8-max-0902) | $2.00 | $0.25 | $6.00 | 983,616 | — |
| [qwen/qwen3.8-max-prime](https://oceantoken.ai/models/qwen/qwen3.8-max-prime) | $4.00 | $0.50 | $12.00 | 983,616 | — |
| [qwen/qwen3.8-omni-flash](https://oceantoken.ai/models/qwen/qwen3.8-omni-flash) | $0.15 | $0.016 | $0.47 | 983,616 | — |
| [qwen/qwen4-max](https://oceantoken.ai/models/qwen/qwen4-max) | $1.50 | $0.075 | $4.50 | 1,000,000 | — |
| [tencent/hy-mt2-1.8b](https://oceantoken.ai/models/tencent/hy-mt2-1.8b) | $0.044 | — | $0.177 | 8,192 | — |
| [tencent/hy-mt2-30b-a3b](https://oceantoken.ai/models/tencent/hy-mt2-30b-a3b) | $0.074 | — | $0.295 | 8,192 | — |
| [tencent/hy-mt2-7b](https://oceantoken.ai/models/tencent/hy-mt2-7b) | $0.074 | — | $0.295 | 8,192 | — |
| [tencent/hy4](https://oceantoken.ai/models/tencent/hy4) | $0.834 | $0.042 | $2.50 | 1,048,576 | — |
| [x-ai/grok-4.20](https://oceantoken.ai/models/x-ai/grok-4.20) | $1.25 | $0.20 | $2.50 | 2,000,000 | — |
| [x-ai/grok-4.20-multi-agent](https://oceantoken.ai/models/x-ai/grok-4.20-multi-agent) | $1.25 | $0.20 | $2.50 | 2,000,000 | — |
| [x-ai/grok-4.3](https://oceantoken.ai/models/x-ai/grok-4.3) | $1.25 | $0.20 | $2.50 | 1,000,000 | — |
| [x-ai/grok-4.5](https://oceantoken.ai/models/x-ai/grok-4.5) | $2.00 | $0.30 | $6.00 | 500,000 | — |
| [x-ai/grok-4.6](https://oceantoken.ai/models/x-ai/grok-4.6) | $2.00 | $0.50 | $6.00 | 500,000 | — |
| [x-ai/grok-4.7](https://oceantoken.ai/models/x-ai/grok-4.7) | $2.00 | $0.50 | $6.00 | 500,000 | — |
| [xiaomi/mimo-v2.6-flash](https://oceantoken.ai/models/xiaomi/mimo-v2.6-flash) | $0.14 | $0.0028 | $0.28 | 1,048,576 | — |
| [xiaomi/mimo-v2.6-pro](https://oceantoken.ai/models/xiaomi/mimo-v2.6-pro) | $0.435 | $0.0036 | $0.87 | 1,048,576 | — |
| [xiaomi/mimo-v2.6-pro-ultraspeed](https://oceantoken.ai/models/xiaomi/mimo-v2.6-pro-ultraspeed) | $4.35 | $0.036 | $8.70 | 1,048,576 | — |
| [z-ai/glm-4.6](https://oceantoken.ai/models/z-ai/glm-4.6) | $0.60 | $0.11 | $2.20 | 202,752 | — |
| [z-ai/glm-5](https://oceantoken.ai/models/z-ai/glm-5) | $1.00 | $0.20 | $3.20 | 204,800 | — |
| [z-ai/glm-5-turbo](https://oceantoken.ai/models/z-ai/glm-5-turbo) | $1.20 | $0.24 | $4.00 | 202,752 | — |
| [z-ai/glm-5.1](https://oceantoken.ai/models/z-ai/glm-5.1) | $1.40 | $0.26 | $4.40 | 202,752 | — |
| [z-ai/glm-5.2](https://oceantoken.ai/models/z-ai/glm-5.2) | $1.40 | $0.26 | $4.40 | 1,048,576 | — |
| [z-ai/glm-5.3](https://oceantoken.ai/models/z-ai/glm-5.3) | $1.40 | $0.26 | $4.40 | 1,048,576 | — |
| [z-ai/glm-5.3-flash](https://oceantoken.ai/models/z-ai/glm-5.3-flash) | $0.15 | $0.03 | $0.50 | 1,048,576 | — |
| [z-ai/glm-5.3-flashx](https://oceantoken.ai/models/z-ai/glm-5.3-flashx) | $0.37 | $0.075 | $1.25 | 1,048,576 | — |
| [z-ai/glm-5v-turbo](https://oceantoken.ai/models/z-ai/glm-5v-turbo) | $1.20 | $0.24 | $4.00 | 202,752 | — |

### Video models (USD per second, lowest listed tier)

| Model | From / second | Resolutions |
|---|---:|---|
| [bytedance/seedance-2.0-mini](https://oceantoken.ai/models/bytedance/seedance-2.0-mini) | $0.0352 | 480p, 720p |
| [bytedance/seedance-2.0-fast](https://oceantoken.ai/models/bytedance/seedance-2.0-fast) | $0.0562 | 480p, 720p |
| [bytedance/seedance-2.5-flash](https://oceantoken.ai/models/bytedance/seedance-2.5-flash) | $0.0673 | 480p, 720p |
| [bytedance/seedance-2.0](https://oceantoken.ai/models/bytedance/seedance-2.0) | $0.0703 | 1080p, 480p, 4k, 720p |
| [bytedance/seedance-2.5](https://oceantoken.ai/models/bytedance/seedance-2.5) | $0.1028 | 1080p, 480p, 720p |
<!-- AUTO:END -->

Every price here is the model publisher's own list price, in USD, before tax, for standard
(non-batch) requests. `price_basis` says how far it has been checked:

- `official`: checked against the publisher's own pricing page; `price_source` links that page. If the
  publisher's price later differs from the checked value, the record drops back to `list_unverified`
  (or leaves the dataset) until it is checked again.
- `list_unverified`: the list price as our catalog carries it, not yet checked against the publisher's page.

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
