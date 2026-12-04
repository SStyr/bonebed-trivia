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
