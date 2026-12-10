// Progress saved on this device only. Nothing is sent anywhere.
import { CONFIG } from "./config.js";

const KEY = "bonebed-trivia-v1";

function read() {
  try {
    return JSON.parse(localStorage.getItem(KEY)) || {};
  } catch {
    return {};
  }
}

function write(data) {
  try {
    localStorage.setItem(KEY, JSON.stringify(data));
  } catch {
    /* storage full or disabled: the game still works, it just doesn't remember */
  }
}

export function getRecent() {
  return read().recent || [];
}

export function addRecent(names) {
  const data = read();
  const recent = (data.recent || []).filter((n) => !names.includes(n)).concat(names);
  data.recent = recent.slice(-CONFIG.recentMemory);
  write(data);
}

export function getStats() {
  const s = read().stats || {};
  return { gamesPlayed: s.gamesPlayed || 0, best: s.best || {} };
}

// Records a finished single-player game. Returns true if it is a new best for the level.
export function recordGame(level, total) {
  const data = read();
  const stats = data.stats || { gamesPlayed: 0, best: {} };
  stats.gamesPlayed = (stats.gamesPlayed || 0) + 1;
  stats.best = stats.best || {};
  const isBest = stats.best[level] === undefined || total < stats.best[level];
  if (isBest) stats.best[level] = total;
  data.stats = stats;
  write(data);
  return isBest;
}

// ---------- Game in progress ----------
// Kept separately so a broken save can never affect stats. Removed when the game ends.
const GAME_KEY = "bonebed-trivia-game-v1";

export function saveGame(saved) {
  try {
    localStorage.setItem(GAME_KEY, JSON.stringify(saved));
  } catch {
    /* no storage: the game still works, it just can't be resumed */
  }
}

export function loadGame() {
  try {
    return JSON.parse(localStorage.getItem(GAME_KEY));
  } catch {
    return null;
  }
}

export function clearGame() {
  try {
    localStorage.removeItem(GAME_KEY);
  } catch {
    /* nothing to clear */
  }
}
