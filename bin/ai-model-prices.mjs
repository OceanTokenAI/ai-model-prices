#!/usr/bin/env node
// Look up official AI model prices and estimate a cost. No dependencies.
// Reads the latest data/models.json from GitHub and falls back to the copy next to this file.
import { readFileSync, realpathSync } from "node:fs";
import { fileURLToPath } from "node:url";

const URL_LATEST = "https://raw.githubusercontent.com/OceanTokenAI/ai-model-prices/main/data/models.json";
const LOCAL = new URL("../data/models.json", import.meta.url);

export const HELP = `Official AI model API prices, checked against each publisher's own price page.

  ai-model-prices <words>             find models, e.g. "claude opus" or "seedance"
  ai-model-prices <words> --in 20000 --out 1000 [--cached 15000]
                                      cost of one request, in tokens (cached is part of --in)
  ai-model-prices <words> --seconds 5 cost of one video clip, per resolution

  --requests N    multiply the cost by N requests
  --sort output   sort by input or output price (lowest first)
  --json          print JSON
  --offline       use the bundled copy, no network`;

export function parse(argv) {
  const o = { words: [], requests: 1 };
  const nums = { "--in": "in", "--out": "out", "--cached": "cached", "--seconds": "seconds", "--requests": "requests" };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (nums[a]) {
      const raw = argv[++i];
      const n = Number(raw);
      if (raw === undefined || raw.trim() === "" || !Number.isFinite(n) || n < 0) throw new Error(`${a} needs a number, 0 or more`);
      o[nums[a]] = n;
    } else if (a === "--sort") {
      o.sort = argv[++i];
      if (!["input", "output"].includes(o.sort)) throw new Error("--sort takes input or output");
    } else if (a === "--json" || a === "--offline") o[a.slice(2)] = true;
    else if (a === "--help" || a === "-h") o.help = true;
    else if (a.startsWith("-")) throw new Error(`Unknown option ${a}`);
    else o.words.push(...a.toLowerCase().split(/\s+/).filter(Boolean));
  }
  if ((o.cached || 0) > (o.in || 0)) throw new Error("--cached cannot be more than --in");
  return o;
}

export const find = (models, words) => models.filter((m) => words.every((w) => m.id.toLowerCase().includes(w)));

/** USD for one model, or null when the dataset has no price that covers the request. */
export function cost(m, o) {
  const p = m.pricing;
  if (o.seconds !== undefined) {
    const rows = (p.by_resolution || []).filter((r) => r.per_second != null);
    return rows.length ? rows.map((r) => ({ resolution: r.resolution, usd: r.per_second * o.seconds * o.requests })) : null;
  }
  if (o.in && p.input_per_1m_tokens == null) return null;
  if (o.out && p.output_per_1m_tokens == null) return null;
  const cached = o.cached || 0;
  const cachedRate = p.cached_input_per_1m_tokens ?? p.input_per_1m_tokens;
  const usd = (((o.in || 0) - cached) * (p.input_per_1m_tokens || 0) + cached * (cachedRate || 0) + (o.out || 0) * (p.output_per_1m_tokens || 0)) / 1e6;
  return usd * o.requests;
}

export const usd = (n) => (n == null ? "-" : "$" + (n >= 1 ? n.toFixed(2) : n.toFixed(6).replace(/0+$/, "").replace(/\.(\d?)$/, (_, d) => "." + d.padEnd(2, "0"))));

function table(head, rows) {
  const w = head.map((h, i) => Math.max(h.length, ...rows.map((r) => r[i].length)));
  const line = (r) => r.map((c, i) => (i ? c.padStart(w[i]) : c.padEnd(w[i]))).join("  ").trimEnd();
  return [line(head), line(w.map((n) => "-".repeat(n))), ...rows.map(line)].join("\n");
}

export function run(data, o) {
  const video = o.seconds !== undefined;
  const tokens = o.in !== undefined || o.out !== undefined;
  let models = find(data.models, o.words);
  if (video) models = models.filter((m) => m.type === "video_generation");
  else if (tokens) models = models.filter((m) => m.type === "chat" || m.type === "embedding");
  if (o.sort) {
    const key = `${o.sort}_per_1m_tokens`;
    models = [...models].sort((a, b) => (a.pricing[key] ?? Infinity) - (b.pricing[key] ?? Infinity));
  }
  if (o.json) return JSON.stringify({ as_of: data.as_of, models: models.map((m) => (video || tokens ? { ...m, cost_usd: cost(m, o) } : m)) }, null, 2);
  if (!models.length) return "No model matches. Not every model is listed: only prices checked against the publisher's page are.";
  const foot = `\nUSD, official list price as of ${data.as_of}. Sources: https://github.com/OceanTokenAI/ai-model-prices`;
  if (video) {
    const rows = models.flatMap((m) => (cost(m, o) || []).map((c) => [m.id, c.resolution, usd(c.usd)]));
    return table(["model", "resolution", "cost"], rows) + foot;
  }
  const parts = [];
  const text = models.filter((m) => m.type !== "video_generation");
  const clips = models.filter((m) => m.type === "video_generation");
  if (text.length) {
    const head = ["model", "input/1M", "cached/1M", "output/1M", ...(tokens ? ["cost"] : [])];
    parts.push(table(head, text.map((m) => {
      const p = m.pricing;
      return [m.id, usd(p.input_per_1m_tokens), usd(p.cached_input_per_1m_tokens), usd(p.output_per_1m_tokens ?? p.audio_output_per_1m_tokens), ...(tokens ? [usd(cost(m, o))] : [])];
    })));
  }
  if (clips.length) parts.push(table(["model", "resolution", "per second"], clips.flatMap((m) => (m.pricing.by_resolution || []).map((r) => [m.id, r.resolution, usd(r.per_second)]))));
  return parts.join("\n\n") + foot;
}

async function load(offline) {
  if (!offline) {
    try {
      const res = await fetch(URL_LATEST, { signal: AbortSignal.timeout(5000) });
      if (res.ok) return await res.json();
    } catch {
      // no network: use the bundled copy
    }
    console.error("Could not reach GitHub, using the bundled prices.");
  }
  return JSON.parse(readFileSync(LOCAL, "utf8"));
}

if (process.argv[1] && realpathSync(process.argv[1]) === fileURLToPath(import.meta.url)) {
  try {
    const o = parse(process.argv.slice(2));
    const asked = o.words.length || o.sort || o.json || o.in !== undefined || o.out !== undefined || o.seconds !== undefined;
    console.log(o.help || !asked ? HELP : run(await load(o.offline), o));
  } catch (e) {
    console.error(e.message);
    process.exitCode = 1;
  }
}
