import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { isCorrectGuess, editDistance, normalize } from "../js/match.js";
import { buildContent, parseCSV, rowsToObjects } from "../js/content.js";
import { poolForLevel, pickCreatures, roundScore } from "../js/game.js";

const data = JSON.parse(readFileSync(new URL("../data/content.json", import.meta.url)));
const creatures = buildContent(data.creatures, data.clues);
const get = (n) => creatures.find((c) => c.name === n);

test("content: 50 creatures, sample clues in order", () => {
  assert.equal(creatures.length, 50);
  const t = get("Tyrannosaurus");
  assert.equal(t.clues.Novice.length, 10);
  assert.match(t.clues.Novice[9], /tyrant lizard king/);
});

test("scoring: clue number, or 11 when missed", () => {
  assert.equal(roundScore(1), 1);
  assert.equal(roundScore(7), 7);
  assert.equal(roundScore(null), 11);
});

test("matching: exact, case, spaces and accepted spellings", () => {
  const t = get("Tyrannosaurus");
  for (const g of ["Tyrannosaurus", "tyrannosaurus", "T. rex", "t rex", "T-Rex", "trex", "Tyrannosaurus rex"]) {
    assert.ok(isCorrectGuess(g, t, creatures), g);
  }
  assert.ok(isCorrectGuess("Brontosaurus", get("Apatosaurus"), creatures));
});

test("matching: close misspellings count", () => {
  assert.ok(isCorrectGuess("Tyranosaurus", get("Tyrannosaurus"), creatures));
  assert.ok(isCorrectGuess("Stegasaurus", get("Stegosaurus"), creatures));
  assert.ok(isCorrectGuess("Triceritops", get("Triceratops"), creatures));
  assert.ok(isCorrectGuess("Velociraptr", get("Velociraptor"), creatures));
});

test("matching: wrong or other creatures do not count", () => {
  assert.ok(!isCorrectGuess("Allosaurus", get("Tyrannosaurus"), creatures));
  assert.ok(!isCorrectGuess("Pteranodon", get("Pterodactylus"), creatures));
  assert.ok(!isCorrectGuess("dinosaur", get("Stegosaurus"), creatures));
  assert.ok(!isCorrectGuess("", get("Stegosaurus"), creatures));
  assert.ok(!isCorrectGuess("rex", get("Tyrannosaurus"), creatures));
});

test("matching helpers", () => {
  assert.equal(normalize(" T. Rex! "), "trex");
  assert.equal(editDistance("abcd", "abdc"), 1);
});

test("levels limit creatures and need a full set of clues", () => {
  const all = creatures.map((c) => ({ ...c, clues: { Novice: Array(10).fill("x"), Apprentice: Array(10).fill("x"), Paleontologist: Array(10).fill("x") } }));
  assert.equal(poolForLevel(all, "Novice").length, 20);
  assert.equal(poolForLevel(all, "Apprentice").length, 36);
  assert.equal(poolForLevel(all, "Paleontologist").length, 50);
  assert.equal(poolForLevel(creatures, "Novice").length, 20);
  assert.equal(poolForLevel(creatures, "Apprentice").length, 36);
  assert.equal(poolForLevel(creatures, "Paleontologist").length, 50);
});

test("picking: different creatures, recent ones avoided", () => {
  const pool = poolForLevel(creatures, "Novice");
  for (let i = 0; i < 50; i++) {
    const picks = pickCreatures(pool, 5, ["Tyrannosaurus"]);
    assert.equal(new Set(picks.map((c) => c.name)).size, 5);
    assert.ok(!picks.some((c) => c.name === "Tyrannosaurus"));
  }
  const picks = pickCreatures(pool, 5, pool.map((c) => c.name));
  assert.equal(picks.length, 5);
  assert.equal(picks[0].name, pool[0].name); // oldest recent first
});

test("only-checked setting drops unchecked clues", () => {
  const strict = buildContent(data.creatures, data.clues, { onlyChecked: true });
  assert.equal(poolForLevel(strict, "Novice").length, 0);
});

test("CSV parsing handles quotes, commas and line breaks", () => {
  const rows = rowsToObjects(parseCSV('Creature,Clue text\r\nA,"Its name means ""x"", y"\r\nB,"two\nlines"\r\n'));
  assert.deepEqual(rows, [{ Creature: "A", "Clue text": 'Its name means "x", y' }, { Creature: "B", "Clue text": "two\nlines" }]);
});
