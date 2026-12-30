import test from "node:test";
import assert from "node:assert/strict";
import { execFileSync, spawnSync } from "node:child_process";
import { symlinkSync, mkdtempSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { fileURLToPath } from "node:url";
import { parse, find, cost, usd, run } from "../bin/ai-model-prices.mjs";

const BIN = fileURLToPath(new URL("../bin/ai-model-prices.mjs", import.meta.url));
const chat = { id: "a/chat-1", type: "chat", pricing: { input_per_1m_tokens: 2, cached_input_per_1m_tokens: 0.2, output_per_1m_tokens: 10 } };
const noCache = { id: "a/chat-2", type: "chat", pricing: { input_per_1m_tokens: 2, output_per_1m_tokens: 5 } };
const video = { id: "b/video-1", type: "video_generation", pricing: { by_resolution: [{ resolution: "720p", per_second: 0.1 }, { resolution: "4k", per_second: null }] } };
const data = { as_of: "2026-01-01", models: [chat, noCache, video] };
const o = (...a) => parse(a);

test("token cost, with and without a cached price", () => {
  assert.equal(cost(chat, o("--in", "20000", "--out", "1000")).toFixed(6), "0.050000");
  assert.equal(cost(chat, o("--in", "20000", "--out", "1000", "--cached", "10000")).toFixed(6), "0.032000");
  assert.equal(cost(noCache, o("--in", "1000000", "--cached", "1000000")), 2, "no cached price: the input price, never free");
  assert.equal(cost(chat, o("--in", "1000000", "--requests", "3")), 6);
});
test("video cost per resolution, skipping a missing price", () => {
  assert.deepEqual(cost(video, o("--seconds", "5")), [{ resolution: "720p", usd: 0.5 }]);
  assert.equal(cost(chat, o("--seconds", "5")), null);
});
test("bad input is refused", () => {
  for (const a of [["--in"], ["--in", "x"], ["--in", "-1"], ["--sort", "x"], ["--nope"], ["--in", "1", "--cached", "2"]]) assert.throws(() => parse(a));
});
test("search needs every word; sort is lowest first; price format", () => {
  assert.deepEqual(find(data.models, ["a/", "2"]), [noCache]);
  assert.match(run(data, o("a/", "--sort", "output")), /chat-2[\s\S]*chat-1/);
  assert.deepEqual([0.1, 0.028, 0.0703, 2, 0.000005, 0, null].map(usd), ["$0.10", "$0.028", "$0.0703", "$2.00", "$0.000005", "$0.00", "-"]);
});
test("runs on the real data, also through a symlink as npx does", () => {
  const link = join(mkdtempSync(join(tmpdir(), "amp-")), "ai-model-prices");
  symlinkSync(BIN, link);
  const out = JSON.parse(execFileSync(process.execPath, [link, "--json", "--offline"], { encoding: "utf8" }));
  assert.ok(out.models.length > 50);
  for (const m of out.models) assert.ok(m.pricing && m.price_source, m.id);
  assert.equal(spawnSync(process.execPath, [BIN, "--in", "x"]).status, 1);
});
