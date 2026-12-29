#!/usr/bin/env python3
"""Build the ai-model-prices dataset from OceanToken's public model catalog.

Standard library only. Reads the public catalog endpoint (the same one that
powers https://oceantoken.ai/models), keeps an explicit allow-list of public
fields, and writes:

  data/models.json   every model, one record each
  data/llm.csv       chat / reasoning models, USD per 1M tokens
  data/video.csv     video models, USD per second (by resolution when known)
  data/image.csv     image models, USD per image
  CHANGES.md         price changes against the previous data/models.json
  README.md          the tables between the AUTO markers are regenerated

Nothing else from the catalog is copied. Discount factors, tier prices and any
routing fields are dropped on purpose (see ALLOWED / DROP below).

Usage:
  python3 scripts/build.py                 # fetch live catalog
  python3 scripts/build.py --input hub.json  # build from a saved copy
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

HUB_URL = "https://api.oceantoken.ai/public/model_hub"
SITE = "https://oceantoken.ai/models/"
ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

# Publishers that are internal routing entries, not model makers.
SKIP_PUBLISHERS = {"auto_router"}
# Publishers shown in the README table (the full list is in data/).
LEADING = {"openai", "anthropic", "google", "deepseek", "qwen", "x-ai", "moonshotai", "z-ai",
           "minimax", "meta", "meta-llama", "mistralai", "xiaomi", "tencent", "bytedance-seed"}
# Modes we publish in v1.
MODES = {
    "chat", "video_generation", "image_generation", "embedding", "rerank",
    "audio_speech", "audio_transcription",
}
# Official prices only: no market-average "reference"
# prices, no free promos and no reseller-made SKUs such as upscaled video.
SKIP_BASIS = {"reference"}
SKIP_ID = re.compile(r"(:free$|--free$|-upscaled)")
# Seedance is priced per 1M video tokens. The publisher's formula is
# tokens = width * height * fps * seconds / 1024 at 24 fps (BytePlus ModelArk
# "Model pricing" + "Video generation tutorial"). Per-second prices are derived
# from it at the 16:9 output size, which differs by series at 480p:
#   Seedance 2.0 / 2.0 fast / 2.0 mini -> 864x496, Seedance 2.5 / 2.5 flash -> 854x480.
# Check: these sizes reproduce every per-video example on the ModelArk pricing
# page (e.g. 2.0 480p 5 s = $0.35, 2.5 480p 5 s = $0.514). Do not use the
# catalog's billing_tokens_per_second: it assumes 24.2 fps and 864x496 for every series.
SEEDANCE_DIMS = {"480p": (854, 480), "720p": (1280, 720), "1080p": (1920, 1080), "4k": (3840, 2160)}
SEEDANCE_DIMS_BY_SERIES = {"bytedance/seedance-2.0": {"480p": (864, 496)}}
SEEDANCE_FPS = 24


def seedance_dims(mid: str, res) -> tuple[int, int] | None:
    res = str(res).lower()
    for prefix, dims in SEEDANCE_DIMS_BY_SERIES.items():
        if mid.startswith(prefix) and res in dims:
            return dims[res]
    return SEEDANCE_DIMS.get(res)
# Audio-input prices are published only for models checked against the publisher's
# own price page. Add a model here after checking it.
AUDIO_VERIFIED = {
    "google/gemini-2.5-flash", "google/gemini-2.5-flash-lite", "google/gemini-3-flash-preview",
    "google/gemini-3.1-flash-lite", "google/gemini-3.1-flash-lite-preview",
}
# Models without an "official" catalog basis are published only when a person has
# checked them against the publisher's own price page. Each entry: source URL and the
# checked prices. If the catalog value drifts from the checked value, the model is left
# out until it is checked again. Cached-input prices were not part of the check and
# are not published for these models.
AI_STUDIO = "https://aistudio.google.com/docs/pricing"
VERTEX = "https://cloud.google.com/vertex-ai/generative-ai/pricing"
VERIFIED_LIST = {  # checked 2026-12-02
    "google/gemini-2.5-flash": (VERTEX, {"input_per_1m_tokens": 0.3, "output_per_1m_tokens": 2.5, "audio_input_per_1m_tokens": 1.0}),
    "google/gemini-2.5-flash-lite": (AI_STUDIO, {"input_per_1m_tokens": 0.1, "output_per_1m_tokens": 0.4, "audio_input_per_1m_tokens": 0.3}),
    "google/gemini-2.5-pro": (VERTEX, {"input_per_1m_tokens": 1.25, "output_per_1m_tokens": 10.0}),
    "google/gemini-3-flash-preview": (AI_STUDIO, {"input_per_1m_tokens": 0.5, "output_per_1m_tokens": 3.0, "audio_input_per_1m_tokens": 1.0}),
    "google/gemini-3.1-flash-lite": (AI_STUDIO, {"input_per_1m_tokens": 0.25, "output_per_1m_tokens": 1.5, "audio_input_per_1m_tokens": 0.5}),
    "google/gemini-3.1-pro-preview": (AI_STUDIO, {"input_per_1m_tokens": 2.0, "output_per_1m_tokens": 12.0}),
    "google/gemini-3.1-pro-preview-customtools": (AI_STUDIO, {"input_per_1m_tokens": 2.0, "output_per_1m_tokens": 12.0}),
    "google/gemini-3.5-flash": (VERTEX, {"input_per_1m_tokens": 1.5, "output_per_1m_tokens": 9.0}),
    "google/gemini-3.5-flash-lite": (AI_STUDIO, {"input_per_1m_tokens": 0.3, "output_per_1m_tokens": 2.5}),
    "google/gemini-4-argon": (AI_STUDIO, {"input_per_1m_tokens": 4.0, "output_per_1m_tokens": 20.0}),
    "google/gemini-embedding-001": (AI_STUDIO, {"input_per_1m_tokens": 0.15}),
    "google/gemini-embedding-2": (AI_STUDIO, {"input_per_1m_tokens": 0.2}),
    "google/gemini-3.1-flash-tts-preview": (AI_STUDIO, {"input_per_1m_tokens": 1.0, "audio_output_per_1m_tokens": 20.0}),
    "google/gemini-3.5-transcribe": (AI_STUDIO, {"audio_input_per_1m_tokens": 2.0, "output_per_1m_tokens": 12.0}),
}



# Models a person took out of the dataset. The daily run never adds them back, whatever the catalog says.
# One id a line in scripts/blocklist.txt ("#" starts a comment); delete the line to let the model back in.
BLOCKLIST_FILE = Path(__file__).resolve().parent / "blocklist.txt"


def blocklist() -> set[str]:
    if not BLOCKLIST_FILE.exists():
        return set()
    return {l.split("#", 1)[0].strip() for l in BLOCKLIST_FILE.read_text().splitlines()} - {""}


# A price is published as "official" only when it matches a checked source link (VERIFIED_LIST above, or
# scripts/sources.json: {"<id>": {"url": "...", "checked": "YYYY-MM-DD", "pricing": {<field>: <value>, ...}}}).
# Every other catalog price is left out of the dataset until a person checks it and adds its source link.
# To add a model: check the publisher's own price page, then add id, url, date and the checked prices to sources.json.
SOURCES_FILE = Path(__file__).resolve().parent / "sources.json"
UNVERIFIED = "list_unverified"


def sources() -> dict:
    out = {mid: {"url": url, "checked": "2026-12-02", "pricing": checked} for mid, (url, checked) in VERIFIED_LIST.items()}
    if SOURCES_FILE.exists():
        out.update(json.loads(SOURCES_FILE.read_text()))
    return out


def matches(rec: dict, checked: dict) -> bool:
    """Every checked figure equals the catalog's. Video: every published resolution was checked and matches."""
    by_res = checked.get("per_1m_tokens_by_resolution")
    if by_res is not None:
        rows = rec["pricing"].get("by_resolution") or []
        return bool(rows) and all(by_res.get(r.get("resolution")) == r.get("per_1m_tokens") for r in rows)
    return bool(checked) and all(rec["pricing"].get(k) == v for k, v in checked.items())


def with_source(rec: dict, src: dict | None) -> dict:
    """Official when every checked figure matches the catalog; otherwise list_unverified, no source.
    Only the checked figures are published (a figure the publisher's page does not show is left out)."""
    if src and matches(rec, src["pricing"]):
        if "per_1m_tokens_by_resolution" not in src["pricing"]:
            rec["pricing"] = dict(src["pricing"])
        rec["price_basis"] = "official"
        rec["price_source"] = src["url"]
        if src.get("checked"):
            rec["price_checked"] = src["checked"]
    else:
        rec["price_basis"] = UNVERIFIED
        rec.pop("price_source", None)
    return rec


# A price that goes back to a value it had in the last FLAP_DAYS days (A -> B -> A) is held at the
# published value and reported, not published, until it settles.
FLAP_DAYS = 14


# Keys that must never appear in the output, even by accident.
DROP = re.compile(r"(discount|tier|supplier|upstream|route|routing|cost_basis|margin)", re.I)

PER_M = 1_000_000
SOURCES: dict = {}
HEADER = "# Price changes\n\nEvery price change, newest first. Generated by `scripts/build.py`.\n\n"


def changes_body(text: str) -> str:
    """CHANGES.md without its header, however many times an older run wrote it (the duplicated-header bug)."""
    body = text.replace(HEADER, "")
    body = re.sub(r"^# Price changes\n+(Every price change, newest first\. Generated by `scripts/build\.py`\.\n+)?", "",
                  body, flags=re.M)
    return body.lstrip("\n")


def per_million(v):
    return None if v in (None, 0) else round(float(v) * PER_M, 6)


def num(v):
    return None if v in (None, "") else round(float(v), 6)


def load(path: str | None):
    if path:
        return json.loads(Path(path).read_text())
    req = urllib.request.Request(HUB_URL, headers={"User-Agent": "ai-model-prices-builder"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def record(m: dict) -> dict | None:
    mid = m.get("model_group")
    mode = m.get("mode")
    pubs = [p for p in (m.get("providers") or []) if p not in SKIP_PUBLISHERS]
    if not mid or mode not in MODES or not pubs:
        return None
    if m.get("catalog_alias_target"):
        return None  # aliases point at another row
    if m.get("catalog_price_basis") in SKIP_BASIS or SKIP_ID.search(mid):
        return None
    pricing: dict = {}
    if mode in ("chat", "embedding", "rerank"):
        pricing = {
            "input_per_1m_tokens": per_million(m.get("input_cost_per_token")),
            "output_per_1m_tokens": per_million(m.get("output_cost_per_token")),
            "cached_input_per_1m_tokens": per_million(m.get("cache_read_input_token_cost")),
        }
        # Some publishers (Google Gemini 2.5 Flash / Flash-Lite, 3 Flash, 3.1 Flash-Lite,
        # OpenAI gpt-audio) charge more for audio input than for text. Publish it only
        # when it differs, so an empty cell means "same as input".
        aud = per_million(m.get("input_cost_per_audio_token"))
        if mid in AUDIO_VERIFIED and aud is not None and aud != pricing["input_per_1m_tokens"]:
            pricing["audio_input_per_1m_tokens"] = aud
        pricing["audio_output_per_1m_tokens"] = per_million(m.get("output_cost_per_audio_token"))
    elif mode == "video_generation":
        table = []
        token_priced = mid.startswith("bytedance/seedance")
        for row in m.get("catalog_video_price_table") or []:
            if row.get("usd_per_second") is None:
                continue
            res = row.get("resolution")
            if token_priced:
                # Video-to-video rows also bill the input clip's length, so a
                # per-second figure would understate them: publish text/image
                # to video only, recomputed from the publisher's formula.
                dims = seedance_dims(mid, res)
                if row.get("input") or not dims or row.get("usd_per_token") is None:
                    continue
                w, h = dims
                per_tok = float(row["usd_per_token"])
                table.append({
                    "resolution": res,
                    "per_1m_tokens": num(per_tok * PER_M),
                    "per_second": round(per_tok * w * h * SEEDANCE_FPS / 1024, 6),
                })
                continue
            table.append({
                "resolution": res,
                "audio": row.get("audio"),
                "input": row.get("input"),
                "per_second": num(row.get("usd_per_second")),
            })
        table = [{k: v for k, v in t.items() if v is not None} for t in table]
        if token_priced and table:
            start = min(t["per_second"] for t in table)
        else:
            start = num(m.get("catalog_cost_per_video_second_from")
                        or m.get("output_cost_per_video_per_second"))
        pricing = {"per_second_from": start, "by_resolution": table or None}
    elif mode == "image_generation":
        pricing = {
            "per_image_from": num(m.get("catalog_cost_per_image_from") or m.get("output_cost_per_image")),
            "per_megapixel": num(m.get("catalog_cost_per_megapixel")),
        }
    elif mode == "audio_speech":
        pricing = {"per_1m_characters": per_million(m.get("catalog_cost_per_character"))}
        if pricing["per_1m_characters"] is None:
            # Token-priced TTS (e.g. Gemini TTS): text tokens in, audio tokens out.
            pricing = {"input_per_1m_tokens": per_million(m.get("input_cost_per_token")),
                       "audio_output_per_1m_tokens": per_million(m.get("output_cost_per_token"))}
    elif mode == "audio_transcription":
        sec = m.get("catalog_cost_per_audio_second")
        pricing = {"per_minute": None if sec is None else round(float(sec) * 60, 6)}
        if sec is None:
            # Token-priced transcription (e.g. Gemini transcribe): audio tokens in, text out.
            pricing = {"audio_input_per_1m_tokens": per_million(m.get("input_cost_per_audio_token")
                                                                or m.get("input_cost_per_token")),
                       "output_per_1m_tokens": per_million(m.get("output_cost_per_token"))}
    pricing = {k: v for k, v in pricing.items() if v is not None}
    if not pricing:
        return None
    rec = {
        "id": mid,
        "publisher": pubs[0],
        "type": mode,
        "price_basis": m.get("catalog_price_basis") or "list",
        "context_window": m.get("context_window") or m.get("max_input_tokens"),
        "max_output_tokens": m.get("max_output_tokens"),
        "input_modalities": m.get("input_modalities"),
        "output_modalities": m.get("output_modalities"),
        "capabilities": sorted(k[len("supports_"):] for k, v in m.items()
                               if k.startswith("supports_") and v is True),
        "knowledge_cutoff": m.get("knowledge_cutoff"),
        "added": m.get("catalog_created"),
        "retires": m.get("catalog_expiration_date"),
        "pricing": pricing,
        "url": SITE + mid,
    }
    rec = {k: v for k, v in rec.items() if v not in (None, [], "")}
    # Candidates: the catalog's "official" basis, or a model with a checked source. Anything else stays out.
    if rec["price_basis"] != "official" and mid not in SOURCES:
        return None
    rec = with_source(rec, SOURCES.get(mid))
    if rec["price_basis"] != "official":
        return None  # official prices only: no checked source link, or the price drifted from it -> not published
    bad = [k for k in json.dumps(rec) .split('"') if DROP.search(k)]
    if bad:
        raise SystemExit(f"blocked key in output for {mid}: {bad[:3]}")
    return rec


def write_csv(path: Path, rows: list[dict], cols: list[str]):
    with path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow(r)


def flat(r: dict) -> dict:
    out = {k: r.get(k) for k in ("id", "publisher", "price_basis", "price_source", "context_window", "url")}
    for k, v in r["pricing"].items():
        if not isinstance(v, list):
            out[k] = v
    return out


def changes(old: list[dict], new: list[dict], today: str) -> list[str]:
    o = {r["id"]: r for r in old}
    n = {r["id"]: r for r in new}
    lines = []
    for mid in sorted(n.keys() - o.keys()):
        lines.append(f"- added `{mid}`")
    for mid in sorted(o.keys() - n.keys()):
        lines.append(f"- removed `{mid}`")
    for mid in sorted(n.keys() & o.keys()):
        a, b = o[mid]["pricing"], n[mid]["pricing"]
        for k in sorted(set(a) | set(b)):
            if isinstance(a.get(k), list) or isinstance(b.get(k), list):
                continue
            if a.get(k) != b.get(k):
                lines.append(f"- `{mid}` {k}: {a.get(k)} -> {b.get(k)}")
    return [f"## {today}", ""] + lines + [""] if lines else []


def history(text: str) -> list[tuple[str, str, str, str, str]]:
    """(date, id, field, old, new) for every price line of CHANGES.md."""
    out, day = [], None
    for line in text.splitlines():
        m = re.match(r"## (\d{4}-\d{2}-\d{2})", line)
        if m:
            day = m.group(1)
            continue
        m = re.match(r"- `([^`]+)` (\S+): (\S+) -> (\S+)$", line)
        if m and day:
            out.append((day, *m.groups()))
    return out


def hold_flaps(prev: list[dict], rows: list[dict], past: list, today: str) -> list[str]:
    """Keep the published value where today's change undoes one from the last FLAP_DAYS days."""
    since = (dt.date.fromisoformat(today) - dt.timedelta(days=FLAP_DAYS)).isoformat()
    undone = {(mid, k, new, old) for day, mid, k, old, new in past if day >= since}
    o = {r["id"]: r for r in prev}
    held = []
    for r in rows:
        a = o.get(r["id"])
        if not a:
            continue
        for k, v in list(r["pricing"].items()):
            was = a["pricing"].get(k)
            if isinstance(v, list) or was is None or was == v:
                continue
            if (r["id"], k, str(was), str(v)) in undone:
                r["pricing"][k] = was
                held.append(f"`{r['id']}` {k}: catalog says {v} again, held at {was}")
    return held


UNITS = {
    "input_per_1m_tokens": ("input", "USD per 1M tokens"),
    "cached_input_per_1m_tokens": ("cached_input", "USD per 1M tokens"),
    "output_per_1m_tokens": ("output", "USD per 1M tokens"),
    "audio_input_per_1m_tokens": ("audio_input", "USD per 1M tokens"),
    "audio_output_per_1m_tokens": ("audio_output", "USD per 1M tokens"),
    "per_second_from": ("per_second_from", "USD per second"),
    "per_image_from": ("per_image_from", "USD per image"),
    "per_megapixel": ("per_megapixel", "USD per megapixel"),
    "per_1m_characters": ("per_1m_characters", "USD per 1M characters"),
    "per_minute": ("per_minute", "USD per minute"),
}
PRICE_COLS = ["id", "publisher", "type", "price", "resolution", "usd", "unit", "source_url", "checked_on", "model_url"]


def price_rows(rows: list[dict]) -> list[dict]:
    """One row per price point: the long, machine-friendly form (data/prices.csv, data/prices.json)."""
    out = []
    for r in rows:
        base = {"id": r["id"], "publisher": r["publisher"], "type": r["type"], "source_url": r.get("price_source"),
                "checked_on": r.get("price_checked"), "model_url": r["url"]}
        for k, v in r["pricing"].items():
            if k == "by_resolution":
                for t in v:
                    if t.get("per_second") is not None:
                        out.append({**base, "price": "per_second", "resolution": t.get("resolution"), "usd": t["per_second"], "unit": "USD per second"})
                    if t.get("per_1m_tokens") is not None:
                        out.append({**base, "price": "video_tokens", "resolution": t.get("resolution"), "usd": t["per_1m_tokens"], "unit": "USD per 1M video tokens"})
            elif k in UNITS:
                name, unit = UNITS[k]
                out.append({**base, "price": name, "resolution": None, "usd": v, "unit": unit})
    return out


HISTORY_COLS = ["date", "id", "event", "field", "old", "new"]


def history_rows(text: str) -> list[dict]:
    """Every dated change in CHANGES.md as rows (data/history.csv): added, removed, or a price changed from old to new."""
    out, day = [], None
    for line in text.splitlines():
        m = re.match(r"## (\d{4}-\d{2}-\d{2})", line)
        if m:
            day = m.group(1)
            continue
        if not day:
            continue
        m = re.match(r"- (added|removed) `([^`]+)`", line)
        if m:
            out.append({"date": day, "id": m.group(2), "event": m.group(1), "field": None, "old": None, "new": None})
            continue
        m = re.match(r"- `([^`]+)` (\S+): (\S+) -> (\S+)$", line)
        if m:
            out.append({"date": day, "id": m.group(1), "event": "changed", "field": m.group(2), "old": m.group(3), "new": m.group(4)})
    return out


def fmt(v):
    if v is None:
        return "—"
    if v >= 1 or v == 0:
        return f"${v:,.2f}"
    s = f"{v:.4f}".rstrip("0")
    if len(s.split(".")[1]) < 2:
        s = f"{v:.2f}"
    return "$" + s


RECENT_DAYS = 30
NEW_DAYS = 7


def readme_recent(hist: list[dict], rows: list[dict], today: str) -> list[str]:
    """What moved lately: price changes of the last RECENT_DAYS days and models added in the last NEW_DAYS days."""
    live = {r["id"]: r["url"] for r in rows}
    now = {(r["id"], k, str(v)) for r in rows for k, v in r["pricing"].items()}  # checked figures only
    ago = lambda n: (dt.date.fromisoformat(today) - dt.timedelta(days=n)).isoformat()
    moved = [h for h in hist if h["event"] == "changed" and h["date"] >= ago(RECENT_DAYS)
             and h["field"] in UNITS and h["old"] != "None" and (h["id"], h["field"], h["new"]) in now]
    fresh = sorted({h["id"] for h in hist if h["event"] == "added" and h["date"] >= ago(NEW_DAYS) and h["id"] in live})
    out = ["### Latest changes", ""]
    if moved:
        out += [f"Price changes in the last {RECENT_DAYS} days:", "",
                "| Date | Model | Price | Old | New |", "|---|---|---|---:|---:|"]
        for h in moved[:10]:
            name, unit = UNITS[h["field"]]
            out.append(f"| {h['date']} | [{h['id']}]({live[h['id']]}) | {name.replace('_', ' ')}, {unit} | "
                       f"{fmt(float(h['old']))} | {fmt(float(h['new']))} |")
        out.append("")
    else:
        out += [f"No listed price changed in the last {RECENT_DAYS} days.", ""]
    if fresh:
        more = f" and {len(fresh) - 20} more" if len(fresh) > 20 else ""
        out += [f"Added in the last {NEW_DAYS} days: " + ", ".join(f"[{i}]({live[i]})" for i in fresh[:20]) + more + ".", ""]
    return out + ["Full log: [CHANGES.md](CHANGES.md) · [`data/history.csv`](data/history.csv)", ""]


def readme_tables(rows: list[dict], today: str, hist: list[dict] | None = None) -> str:
    llm = [r for r in rows if r["type"] == "chat" and r["price_basis"] == "official"
           and r["publisher"] in LEADING and not r.get("retires")]
    llm.sort(key=lambda r: (r["publisher"], r["id"]))
    vid = [r for r in rows if r["type"] == "video_generation"]
    vid.sort(key=lambda r: r["pricing"].get("per_second_from") or 9e9)
    out = [f"_Last updated: **{today}** (UTC). {len(rows)} models in `data/models.json`._", "",
           *readme_recent(hist or [], rows, today),
           "### Language models from the leading labs (USD per 1M tokens, publisher list price)", "",
           "Every other model is in [`data/llm.csv`](data/llm.csv). **Checked** links the publisher's own price page "
           "each price was checked against.", "",
           "| Model | Input | Cached input | Output | Context | Checked |", "|---|---:|---:|---:|---:|:---:|"]
    for r in llm:
        p = r["pricing"]
        ctx = r.get("context_window")
        chk = f"[yes]({r['price_source']})" if r.get("price_source") else "—"
        out.append(f"| [{r['id']}]({r['url']}) | {fmt(p.get('input_per_1m_tokens'))} | "
                   f"{fmt(p.get('cached_input_per_1m_tokens'))} | {fmt(p.get('output_per_1m_tokens'))} | "
                   f"{int(ctx):,} | {chk} |" if ctx else
                   f"| [{r['id']}]({r['url']}) | {fmt(p.get('input_per_1m_tokens'))} | "
                   f"{fmt(p.get('cached_input_per_1m_tokens'))} | {fmt(p.get('output_per_1m_tokens'))} | — | {chk} |")
    out += ["", "### Video models (USD per second, lowest listed tier)", "",
            "| Model | From / second | Resolutions |", "|---|---:|---|"]
    for r in vid:
        p = r["pricing"]
        res = ", ".join(sorted({t["resolution"] for t in p.get("by_resolution") or [] if t.get("resolution")})) or "—"
        out.append(f"| [{r['id']}]({r['url']}) | {fmt(p.get('per_second_from'))} | {res} |")
    return "\n".join(out)


def main():
    global SOURCES
    SOURCES = sources()
    ap = argparse.ArgumentParser()
    ap.add_argument("--input")
    args = ap.parse_args()
    hub = load(args.input)
    blocked = blocklist()
    rows = [r for r in (record(m) for m in hub) if r and r["id"] not in blocked]
    rows.sort(key=lambda r: r["id"])
    today = dt.datetime.now(dt.timezone.utc).date().isoformat()
    DATA.mkdir(exist_ok=True)
    prev_path = DATA / "models.json"
    prev = json.loads(prev_path.read_text())["models"] if prev_path.exists() else []
    cp = ROOT / "CHANGES.md"
    held = hold_flaps(prev, rows, history(cp.read_text()) if cp.exists() else [], today)
    prev_path.write_text(json.dumps({"as_of": today, "source": "https://oceantoken.ai/models",
                                     "license": "CC-BY-4.0", "models": rows}, indent=1) + "\n")
    write_csv(DATA / "llm.csv", [flat(r) for r in rows if r["type"] == "chat"],
              ["id", "publisher", "price_basis", "price_source", "input_per_1m_tokens", "cached_input_per_1m_tokens",
               "output_per_1m_tokens", "audio_input_per_1m_tokens", "context_window", "url"])
    write_csv(DATA / "video.csv", [flat(r) for r in rows if r["type"] == "video_generation"],
              ["id", "publisher", "price_basis", "price_source", "per_second_from", "url"])
    write_csv(DATA / "image.csv", [flat(r) for r in rows if r["type"] == "image_generation"],
              ["id", "publisher", "price_basis", "price_source", "per_image_from", "per_megapixel", "url"])
    if prev:
        ch = changes(prev, rows, today)
        if ch or (cp.exists() and cp.read_text().count("# Price changes") > 1):
            body = changes_body(cp.read_text() if cp.exists() else "")
            if ch and body.startswith(ch[0] + "\n"):
                # A second run the same day: one heading for the day, today's new lines first.
                body = body[len(ch[0]) + 1:].lstrip("\n")
                ch = ch[:-1] if ch[-1] == "" else ch
            cp.write_text(HEADER + "\n".join(ch) + ("\n" if ch else "") + body)
    pr = price_rows(rows)
    write_csv(DATA / "prices.csv", pr, PRICE_COLS)
    (DATA / "prices.json").write_text(json.dumps({"as_of": today, "license": "CC-BY-4.0", "columns": PRICE_COLS,
                                                  "prices": pr}, indent=1) + "\n")
    if cp.exists():
        write_csv(DATA / "history.csv", history_rows(cp.read_text()), HISTORY_COLS)
    rd = ROOT / "README.md"
    if rd.exists():
        txt = rd.read_text()
        txt = re.sub(r"(<!-- AUTO:START -->).*?(<!-- AUTO:END -->)",
                     lambda m: m.group(1) + "\n" + readme_tables(rows, today, history_rows(cp.read_text()) if cp.exists() else []) + "\n" + m.group(2),
                     txt, flags=re.S)
        rd.write_text(txt)
    for line in held:
        print(f"::warning::price went back and forth, held: {line}", file=sys.stderr)
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a") as f:
            f.write("## Daily self-check\n\n" + ("\n".join(f"- {l}" for l in held) if held else
                    f"No price went back and forth in the last {FLAP_DAYS} days.") + "\n")
    by = {}
    for r in rows:
        by[r["type"]] = by.get(r["type"], 0) + 1
    print(f"{len(rows)} models written ({by})", file=sys.stderr)


if __name__ == "__main__":
    main()
