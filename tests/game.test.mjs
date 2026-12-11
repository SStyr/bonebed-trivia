import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { isCorrectGuess, editDistance, normalize } from "../js/match.js";
import { buildContent, parseCSV, rowsToObjects } from "../js/content.js";
import { poolForLevel, pickCreatures, pickMultiplayer, roundScore, standings } from "../js/game.js";

const data = JSON.parse(readFileSync(new URL("../data/content.json", import.meta.url)));
const creatures = buildContent(data.creatures, data.clues);
const get = (n) => creatures.find((c) => c.name === n);

test("content: 50 creatures, sample clues in order", () => {
  assert.equal(creatures.length, 50);
  const t = get("Tyrannosaurus");
  assert.equal(t.clues.Novice.length, 10);
  assert.match(t.clues.Novice[8], /tyrant lizard king/);
  assert.match(t.clues.Novice[9], /nickname/);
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

test("pass the phone: different creatures in a round, no repeats for a player", () => {
  for (const level of ["Novice", "Apprentice", "Paleontologist"]) {
    const pool = poolForLevel(creatures, level);
    for (let players = 2; players <= 6; players++) {
      for (let i = 0; i < 20; i++) {
        const picks = pickMultiplayer(pool, players, 5, ["Tyrannosaurus"]);
        assert.equal(picks.length, 5);
        for (const row of picks) {
          assert.equal(row.length, players);
          assert.equal(new Set(row.map((c) => c.name)).size, players, "same creature twice in a round");
        }
        for (let p = 0; p < players; p++) {
          assert.equal(new Set(picks.map((row) => row[p].name)).size, 5, "player got a creature twice");
        }
        const all = picks.flat().map((c) => c.name);
        // No repeats anywhere in the game when the level has enough creatures.
        if (pool.length >= players * 5) assert.equal(new Set(all).size, all.length);
        else assert.equal(new Set(all).size, pool.length);
        // Recent creatures are only used once fresh ones run out.
        if (pool.length > players * 5) assert.ok(!all.includes("Tyrannosaurus"));
      }
    }
  }
});

test("pass the phone: standings, lowest first, ties share a place", () => {
  const p = (name, ...scores) => ({ name, results: scores.map((score) => ({ score })) });
  const rows = standings([p("Ann", 3, 4), p("Ben", 2, 2), p("Cal", 1, 6), p("Dee", 11, 11)]);
  assert.deepEqual(rows.map((r) => [r.name, r.total, r.place]), [["Ben", 4, 1], ["Ann", 7, 2], ["Cal", 7, 2], ["Dee", 22, 4]]);
});

import { toSaved, fromSaved } from "../js/resume.js";

test("a game in progress survives saving and loading", () => {
  const pool = creatures.filter((c) => c.clues.Novice && c.clues.Novice.length);
  const picks = [0, 1, 2, 3, 4].map((r) => [pool[r * 2], pool[r * 2 + 1]]);
  const g = { level: "Novice", multi: true, picks, round: 2, turn: 1, clueCount: 4, wrong: ["T. rex"],
    players: [{ name: "Ava", results: [{ name: "x", guessedOn: 2, score: 2 }] }, { name: "Ben", results: [] }] };
  const saved = JSON.parse(JSON.stringify(toSaved(g, "turn", 1000)));
  const opts = { now: 1000 + 60_000, maxAgeMs: 24 * 3600_000, rounds: 5 };
  const back = fromSaved(saved, creatures, opts);
  assert.equal(back.screen, "turn");
  assert.deepEqual(back.game.picks.map((row) => row.map((c) => c.name)), picks.map((row) => row.map((c) => c.name)));
  assert.equal(back.game.picks[0][0], picks[0][0]);
  assert.deepEqual(back.game.players, g.players);
  assert.equal(back.game.clueCount, 4);
  assert.deepEqual(back.game.wrong, ["T. rex"]);
  // Too old, from the future, unknown creature, or junk: nothing to resume.
  assert.equal(fromSaved(saved, creatures, { ...opts, now: 1000 + 25 * 3600_000 }), null);
  assert.equal(fromSaved(saved, creatures, { ...opts, now: 0 }), null);
  assert.equal(fromSaved({ ...saved, picks: [["Nope", "Nope"], ...saved.picks.slice(1)] }, creatures, opts), null);
  assert.equal(fromSaved(null, creatures, opts), null);
  assert.equal(fromSaved({ v: 1 }, creatures, opts), null);
});
