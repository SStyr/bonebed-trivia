// Game rules that don't depend on the screen: which creatures can come up, picking them, scoring.
import { CONFIG, LEVELS } from "./config.js";

export function levelRank(level) {
  return LEVELS.findIndex((l) => l.id === level);
}

// Creatures that can appear at a level: allowed at that level and with a full set of clues for it.
export function poolForLevel(creatures, level) {
  const rank = levelRank(level);
  return creatures.filter(
    (c) => levelRank(c.level) <= rank && (c.clues[level] || []).length >= CONFIG.cluesPerRound
  );
}

function shuffle(list, rng) {
  const a = [...list];
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(rng() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
}

// Picks `count` different creatures, preferring ones not in `recent` (most recent last).
export function pickCreatures(pool, count, recent = [], rng = Math.random) {
  const recentSet = new Set(recent);
  const fresh = shuffle(pool.filter((c) => !recentSet.has(c.name)), rng);
  // Recently played ones come back oldest first, only if there aren't enough fresh ones.
  const stale = recent
    .map((name) => pool.find((c) => c.name === name))
    .filter(Boolean);
  return [...fresh, ...stale].slice(0, count);
}

// Points for a round: the clue number the creature was guessed on, or the miss score.
export function roundScore(guessedOnClue) {
  return guessedOnClue ? guessedOnClue : CONFIG.missScore;
}

// Pass-the-phone: picks a creature for every player in every round.
// Returns picks[round][player]. In a round, every player gets a different creature, and no player
// gets the same creature twice. Creatures nobody has had yet in this game come first (fresh ones before
// recently played ones), so the whole game has no repeats whenever the level has enough creatures.
export function pickMultiplayer(pool, players, rounds, recent = [], rng = Math.random) {
  const order = pickCreatures(pool, pool.length, recent, rng); // preferred order
  const timesUsed = new Map(order.map((c) => [c.name, 0]));
  const mine = Array.from({ length: players }, () => new Set());
  const picks = [];
  for (let r = 0; r < rounds; r++) {
    const thisRound = new Set();
    const row = [];
    for (let p = 0; p < players; p++) {
      const options = order.filter((c) => !thisRound.has(c.name) && !mine[p].has(c.name));
      if (!options.length) throw new Error("Not enough creatures for this many players");
      // Least-used first; ties keep the preferred order.
      const least = Math.min(...options.map((c) => timesUsed.get(c.name)));
      const choice = options.find((c) => timesUsed.get(c.name) === least);
      timesUsed.set(choice.name, least + 1);
      thisRound.add(choice.name);
      mine[p].add(choice.name);
      row.push(choice);
    }
    picks.push(row);
  }
  return picks;
}

// Standings, lowest total first. Players on the same total share a place (1, 1, 3...).
export function standings(players) {
  const rows = players
    .map((p, i) => ({ index: i, name: p.name, total: p.results.reduce((s, r) => s + r.score, 0) }))
    .sort((a, b) => a.total - b.total || a.index - b.index);
  rows.forEach((row, i) => { row.place = i > 0 && row.total === rows[i - 1].total ? rows[i - 1].place : i + 1; });
  return rows;
}
