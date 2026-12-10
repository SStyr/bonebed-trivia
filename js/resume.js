// Turning a game in progress into plain data that can be saved on the device, and back again.
// Creatures are saved by name and looked up again on load, so a save never holds clue text.

export const SAVE_VERSION = 1;

// screen: "turn" (between or during a turn) or "reveal" (the answer screen after a turn).
export function toSaved(game, screen, now = Date.now()) {
  return {
    v: SAVE_VERSION,
    savedAt: now,
    screen,
    level: game.level,
    multi: game.multi,
    round: game.round,
    turn: game.turn,
    clueCount: game.clueCount,
    wrong: game.wrong,
    picks: game.picks.map((row) => row.map((c) => c.name)),
    players: game.players.map((p) => ({ name: p.name, results: p.results })),
  };
}

// Returns { game, screen }, or null when the save is missing, too old, or no longer matches the content.
export function fromSaved(saved, creatures, { now = Date.now(), maxAgeMs, rounds } = {}) {
  if (!saved || saved.v !== SAVE_VERSION) return null;
  if (typeof saved.savedAt !== "number" || now - saved.savedAt > maxAgeMs || now < saved.savedAt) return null;
  const byName = new Map(creatures.map((c) => [c.name, c]));
  const picks = [];
  for (const row of saved.picks || []) {
    const out = [];
    for (const name of row) {
      const c = byName.get(name);
      if (!c || !c.clues || !c.clues[saved.level] || !c.clues[saved.level].length) return null;
      out.push(c);
    }
    picks.push(out);
  }
  const players = saved.players || [];
  if (picks.length !== rounds || !players.length || picks.some((row) => row.length !== players.length)) return null;
  if (!(saved.round >= 0 && saved.round < rounds && saved.turn >= 0 && saved.turn < players.length)) return null;
  if (saved.screen !== "turn" && saved.screen !== "reveal") return null;
  return {
    screen: saved.screen,
    game: {
      level: saved.level,
      multi: Boolean(saved.multi),
      picks,
      round: saved.round,
      turn: saved.turn,
      clueCount: saved.clueCount || 1,
      wrong: Array.isArray(saved.wrong) ? saved.wrong : [],
      players: players.map((p) => ({ name: String(p.name ?? ""), results: Array.isArray(p.results) ? p.results : [] })),
    },
  };
}
