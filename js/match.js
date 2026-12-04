// Decides whether a typed guess names the right creature, allowing small misspellings.

export function normalize(s) {
  return String(s)
    .toLowerCase()
    .normalize("NFD")
    .replace(/[̀-ͯ]/g, "")
    .replace(/[^a-z]/g, "");
}

// Optimal string alignment distance: insertions, deletions, substitutions and swapped neighbours.
export function editDistance(a, b) {
  const m = a.length, n = b.length;
  const d = Array.from({ length: m + 1 }, (_, i) => [i, ...Array(n).fill(0)]);
  for (let j = 0; j <= n; j++) d[0][j] = j;
  for (let i = 1; i <= m; i++) {
    for (let j = 1; j <= n; j++) {
      const cost = a[i - 1] === b[j - 1] ? 0 : 1;
      d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + cost);
      if (i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) {
        d[i][j] = Math.min(d[i][j], d[i - 2][j - 2] + 1);
      }
    }
  }
  return d[m][n];
}

// About one mistake allowed per five letters; short names must be exact.
export function tolerance(name) {
  return Math.floor(normalize(name).length / 5);
}

function namesOf(creature) {
  return [creature.name, ...(creature.alts || [])];
}

// Distance from the guess to the closest of a creature's accepted names, and whether it is within tolerance.
function closeness(guess, creature) {
  let best = { dist: Infinity, ok: false };
  for (const name of namesOf(creature)) {
    const dist = editDistance(guess, normalize(name));
    const ok = dist <= tolerance(name);
    if (dist < best.dist || (dist === best.dist && ok)) best = { dist, ok };
  }
  return best;
}

// True when the guess is close enough to the answer and not closer to another creature.
export function isCorrectGuess(guess, answer, allCreatures = []) {
  const g = normalize(guess);
  if (!g) return false;
  const mine = closeness(g, answer);
  if (!mine.ok) return false;
  for (const other of allCreatures) {
    if (other.name === answer.name) continue;
    if (closeness(g, other).dist < mine.dist) return false;
  }
  return true;
}
