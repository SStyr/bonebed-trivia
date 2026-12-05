// Loads game content from the published Google Sheet, or from the backup copy.
import { CONFIG, LEVELS } from "./config.js";

export function parseCSV(text) {
  const rows = [];
  let row = [], field = "", inQuotes = false;
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    if (inQuotes) {
      if (c === '"') {
        if (text[i + 1] === '"') { field += '"'; i++; } else inQuotes = false;
      } else field += c;
    } else if (c === '"') inQuotes = true;
    else if (c === ",") { row.push(field); field = ""; }
    else if (c === "\n" || c === "\r") {
      if (c === "\r" && text[i + 1] === "\n") i++;
      row.push(field); rows.push(row); row = []; field = "";
    } else field += c;
  }
  if (field !== "" || row.length) { row.push(field); rows.push(row); }
  return rows.filter((r) => r.some((v) => v.trim() !== ""));
}

export function rowsToObjects(rows) {
  const [header, ...rest] = rows;
  const keys = header.map((h) => h.trim());
  return rest.map((r) => Object.fromEntries(keys.map((k, i) => [k, (r[i] ?? "").trim()])));
}

const levelIds = LEVELS.map((l) => l.id);

// Turns sheet rows into the shape the game uses.
export function buildContent(creatureRows, clueRows, { onlyChecked = CONFIG.onlyCheckedClues } = {}) {
  const creatures = creatureRows
    .filter((r) => r["Creature"])
    .map((r) => ({
      name: r["Creature"],
      alts: (r["Accepted spellings"] || "").split(",").map((s) => s.trim()).filter(Boolean),
      group: r["Group"] || "",
      period: r["Period"] || "",
      where: r["Fossils found in"] || "",
      level: levelIds.includes(r["Lowest level"]) ? r["Lowest level"] : "Paleontologist",
      drawing: r["Drawing file"] || "",
      credit: r["Drawing credit"] || "",
      source: r["Image source"] || "",
      description: r["Description"] || "",
      clues: {},
    }));
  const byName = new Map(creatures.map((c) => [c.name.toLowerCase(), c]));
  for (const r of clueRows) {
    const c = byName.get(String(r["Creature"] || "").toLowerCase());
    const level = r["Level"];
    const n = Number(r["Clue number"]);
    const text = String(r["Clue text"] || "").trim();
    if (!c || !levelIds.includes(level) || !(n >= 1) || !text) continue;
    if (onlyChecked && String(r["Checked?"]).toLowerCase() !== "yes") continue;
    (c.clues[level] ||= []).push({ n, text });
  }
  for (const c of creatures) {
    for (const level of Object.keys(c.clues)) {
      c.clues[level] = c.clues[level].sort((a, b) => a.n - b.n).map((x) => x.text);
    }
  }
  return creatures;
}

async function fetchText(url, ms) {
  const ctrl = new AbortController();
  const t = setTimeout(() => ctrl.abort(), ms);
  try {
    const res = await fetch(url, { signal: ctrl.signal, cache: "no-store" });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return await res.text();
  } finally {
    clearTimeout(t);
  }
}

// Returns { creatures, source: "live" | "backup" }.
export async function loadContent() {
  if (CONFIG.creaturesCsvUrl && CONFIG.cluesCsvUrl) {
    try {
      const [a, b] = await Promise.all([
        fetchText(CONFIG.creaturesCsvUrl, CONFIG.liveTimeoutMs),
        fetchText(CONFIG.cluesCsvUrl, CONFIG.liveTimeoutMs),
      ]);
      const creatures = buildContent(rowsToObjects(parseCSV(a)), rowsToObjects(parseCSV(b)));
      if (creatures.length) return { creatures, source: "live" };
    } catch (e) {
      console.warn("Live sheet unavailable, using backup copy.", e);
    }
  }
  const res = await fetch("data/content.json");
  const data = await res.json();
  return { creatures: buildContent(data.creatures, data.clues), source: "backup" };
}
