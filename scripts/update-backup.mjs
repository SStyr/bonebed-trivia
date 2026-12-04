// Refreshes data/content.json (the backup copy) from the published Google Sheet.
// Run with: npm run backup
import { writeFileSync } from "node:fs";
import { CONFIG } from "../js/config.js";
import { parseCSV, rowsToObjects } from "../js/content.js";

if (!CONFIG.creaturesCsvUrl || !CONFIG.cluesCsvUrl) {
  console.error("Set creaturesCsvUrl and cluesCsvUrl in js/config.js first.");
  process.exit(1);
}
const get = async (url) => {
  const res = await fetch(url);
  if (!res.ok) throw new Error(`${res.status} for ${url}`);
  return rowsToObjects(parseCSV(await res.text()));
};
const [creatures, clues] = await Promise.all([get(CONFIG.creaturesCsvUrl), get(CONFIG.cluesCsvUrl)]);
writeFileSync(new URL("../data/content.json", import.meta.url), JSON.stringify({ creatures, clues }, null, 1) + "\n");
console.log(`Saved ${creatures.length} creatures and ${clues.length} clues to data/content.json`);
