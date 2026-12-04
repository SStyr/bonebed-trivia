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
