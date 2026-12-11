// Screens and game flow. Single-player is a game with one player; pass-the-phone has 2 to 6.
import { CONFIG, LEVELS } from "./config.js";
import { loadContent } from "./content.js";
import { isCorrectGuess } from "./match.js";
import { poolForLevel, pickCreatures, pickMultiplayer, roundScore, standings } from "./game.js";
import { getRecent, addRecent, getStats, recordGame, saveGame, loadGame, clearGame } from "./storage.js";
import { toSaved, fromSaved } from "./resume.js";

const app = document.getElementById("app");
let creatures = [];
let selectedLevel = "Novice";
let selectedMode = "single"; // "single" or "pass"
let playerCount = 2;
let playerNames = []; // what is typed on the start screen; only a game in progress is saved (see persist)
let game = null;

const esc = (s) =>
  String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);

const homeButton = document.getElementById("home-button");

// onHome: true only for the start screen, where the Home button is hidden.
function render(html, focusSelector, onHome = false) {
  homeButton.hidden = onHome;
  app.innerHTML = html;
  window.scrollTo(0, 0);
  const el = focusSelector && app.querySelector(focusSelector);
  if (el) el.focus();
}

const defaultName = (i) => `Player ${i + 1}`;
const totalOf = (player) => player.results.reduce((s, r) => s + r.score, 0);
const listNames = (names) => (names.length < 3 ? names.join(" and ") : `${names.slice(0, -1).join(", ")} and ${names.at(-1)}`);
const points = (n) => `${n} ${n === 1 ? "point" : "points"}`;

// ---------- Saving a game in progress ----------
// The game is saved after every step, so pressing Back, following a picture credit link or
// reloading never loses it. It can be resumed from the start screen for CONFIG.resumeHours.
const maxAgeMs = () => CONFIG.resumeHours * 60 * 60 * 1000;
const inProgress = () => Boolean(game && !game.over);

function persist(screen) {
  if (inProgress()) saveGame(toSaved(game, screen));
}

function savedGame() {
  const restored = fromSaved(loadGame(), creatures, { maxAgeMs: maxAgeMs(), rounds: CONFIG.roundsPerGame });
  if (!restored) clearGame();
  return restored;
}

function resumeGame(restored) {
  game = restored.game;
  guardBack();
  if (restored.screen === "reveal") return showReveal();
  if (game.multi) return showHandoff();
  showRound();
}

// Back button: during a game, an extra history entry catches the first Back press so it
// asks before leaving instead of closing the game.
function guardBack() {
  if (!(history.state && history.state.bonebedGame)) history.pushState({ bonebedGame: true }, "");
}

window.addEventListener("popstate", () => {
  if (inProgress()) {
    if (confirm(`Leave this game? It's saved, so you can resume it from the start screen for the next ${CONFIG.resumeHours} hours.`)) {
      showHome();
    } else {
      guardBack();
    }
  } else if (game) {
    showHome(); // Back from the final scores goes to the start screen
  }
});

function resumeCard(restored) {
  const g = restored.game;
  const p = g.players[g.turn];
  const where = `Round ${g.round + 1} of ${CONFIG.roundsPerGame}`;
  const detail = g.multi
    ? `${g.players.length} players · ${where} · ${esc(p.name)}'s turn`
    : `${where} · Score ${totalOf(p)}`;
  return `
    <div class="resume">
      <p class="resume-title">You have an unfinished ${esc(g.level)} game</p>
      <p class="small muted">${detail}</p>
      <div class="actions">
        <button type="button" id="resume" class="primary">Resume game</button>
        <button type="button" id="discard" class="secondary">Discard it</button>
      </div>
    </div>`;
}

// ---------- Home ----------
function playerFields() {
  return Array.from({ length: playerCount }, (_, i) => `
    <label class="player-field">
      <span class="visually-hidden">Name of player ${i + 1}</span>
      <input type="text" name="player" maxlength="20" placeholder="${defaultName(i)}" value="${esc(playerNames[i] || "")}"
        autocomplete="off" autocapitalize="words" spellcheck="false">
    </label>`).join("");
}

function showHome() {
  game = null;
  const restored = savedGame();
  const stats = getStats();
  const levels = LEVELS.map((l) => {
    const count = poolForLevel(creatures, l.id).length;
    const playable = count >= CONFIG.roundsPerGame;
    const best = stats.best[l.id];
    return `
      <label class="level ${playable ? "" : "is-disabled"}">
        <input type="radio" name="level" value="${l.id}" ${l.id === selectedLevel && playable ? "checked" : ""} ${playable ? "" : "disabled"}>
        <span class="level-body">
          <span class="level-name">${l.id}</span>
          <span class="level-blurb">${esc(l.blurb)}</span>
          <span class="level-meta">${playable ? `${count} creatures${best !== undefined ? ` · Your best: ${best}` : ""}` : "Clues coming soon"}</span>
        </span>
      </label>`;
  }).join("");

  const counts = [];
  for (let n = CONFIG.minPlayers; n <= CONFIG.maxPlayers; n++) {
    counts.push(`<label class="count"><input type="radio" name="count" value="${n}" ${n === playerCount ? "checked" : ""}><span>${n}</span></label>`);
  }

  render(`
    <section class="home">
      ${restored ? resumeCard(restored) : ""}
      <p class="lede">Name the prehistoric creature in as few clues as possible. Lowest score wins.</p>
      <h2 class="label">Choose a level</h2>
      <form id="start-form">
        <div class="levels">${levels}</div>
        <h2 class="label">Players</h2>
        <div class="modes" role="radiogroup" aria-label="Players">
          <label class="mode"><input type="radio" name="mode" value="single" ${selectedMode === "single" ? "checked" : ""}><span>Single player</span></label>
          <label class="mode"><input type="radio" name="mode" value="pass" ${selectedMode === "pass" ? "checked" : ""}><span>Pass the phone</span></label>
        </div>
        <div class="players" ${selectedMode === "pass" ? "" : "hidden"}>
          <p class="small muted">Share one phone and take turns. Everyone plays ${CONFIG.roundsPerGame} rounds, each with their own creature. Lowest total wins.</p>
          <fieldset class="counts">
            <legend class="small muted">How many players?</legend>
            ${counts.join("")}
          </fieldset>
          <p class="small muted">Names (optional)</p>
          <div class="player-fields">${playerFields()}</div>
        </div>
        <button type="submit" class="primary">Start game</button>
      </form>
      ${stats.gamesPlayed ? `<p class="small muted">Games played on this device: ${stats.gamesPlayed}</p>` : ""}
    </section>`, null, true);

  if (restored) {
    document.getElementById("resume").addEventListener("click", () => resumeGame(restored));
    document.getElementById("discard").addEventListener("click", () => { clearGame(); showHome(); });
  }

  const form = document.getElementById("start-form");
  const saveNames = () => {
    form.querySelectorAll('input[name="player"]').forEach((input, i) => { playerNames[i] = input.value; });
  };
  form.addEventListener("input", (e) => { if (e.target.name === "player") saveNames(); });
  form.addEventListener("change", (e) => {
    if (e.target.name === "level") selectedLevel = e.target.value;
    if (e.target.name === "mode") {
      selectedMode = e.target.value;
      form.querySelector(".players").hidden = selectedMode !== "pass";
    }
    if (e.target.name === "count") {
      saveNames();
      playerCount = Number(e.target.value);
      form.querySelector(".player-fields").innerHTML = playerFields();
    }
  });
  form.addEventListener("submit", (e) => {
    e.preventDefault();
    const chosen = form.querySelector('input[name="level"]:checked');
    if (!chosen) return;
    if (selectedMode === "pass") {
      saveNames();
      const names = Array.from({ length: playerCount }, (_, i) => (playerNames[i] || "").trim() || defaultName(i));
      // Same name twice: number the repeats so turns are never ambiguous ("Sam", "Sam 2").
      const seen = new Map();
      names.forEach((n, i) => {
        const key = n.toLowerCase();
        const count = (seen.get(key) || 0) + 1;
        seen.set(key, count);
        if (count > 1) names[i] = `${n} ${count}`;
      });
      startGame(chosen.value, names);
    } else {
      startGame(chosen.value, [""]);
    }
  });
}

// ---------- Game ----------
// game.players[i] = { name, results: [] }; game.picks[round][player] = creature.
function startGame(level, names) {
  const pool = poolForLevel(creatures, level);
  const recent = getRecent();
  const multi = names.length > 1;
  const picks = multi
    ? pickMultiplayer(pool, names.length, CONFIG.roundsPerGame, recent)
    : pickCreatures(pool, CONFIG.roundsPerGame, recent).map((c) => [c]);
  addRecent([...new Set(picks.flat().map((c) => c.name))]);
  game = { level, multi, picks, round: 0, turn: 0, players: names.map((name) => ({ name, results: [] })) };
  guardBack();
  startTurn();
}

const player = () => game.players[game.turn];
const current = () => game.picks[game.round][game.turn];

function startTurn() {
  game.clueCount = 1;
  game.wrong = [];
  persist("turn");
  if (game.multi) showHandoff();
  else showRound();
}

// Between turns: hides the clues until the right player has the phone.
function showHandoff() {
  const p = player();
  const table = standings(game.players);
  const firstTurn = game.round === 0 && game.turn === 0;
  render(`
    <section class="handoff">
      <p class="label">Round ${game.round + 1} of ${CONFIG.roundsPerGame} · ${esc(game.level)}</p>
      <p class="pass-to">${firstTurn ? "First up:" : "Pass the phone to"}</p>
      <p class="pass-name">${esc(p.name)}</p>
      <button id="ready" class="primary">I'm ${esc(p.name)}, start my turn</button>
      ${firstTurn ? "" : `
      <table class="results standings">
        <thead><tr><th>Place</th><th>Player</th><th>Total</th></tr></thead>
        <tbody>${table.map((r) => `<tr class="${r.index === game.turn ? "is-current" : ""}"><td>${r.place}</td><td>${esc(r.name)}</td><td>${r.total}</td></tr>`).join("")}</tbody>
      </table>`}
    </section>`, "#ready");
  document.getElementById("ready").addEventListener("click", () => showRound());
}

function showRound(feedback = "") {
  const c = current();
  const clues = c.clues[game.level].slice(0, game.clueCount);
  render(`
    <section class="round">
      <div class="status">
        <span>Round ${game.round + 1} of ${CONFIG.roundsPerGame}</span>
        <span>${esc(game.multi ? player().name : game.level)}</span>
        <span>Score ${totalOf(player())}</span>
      </div>
      <ol class="clues" aria-live="polite">
        ${clues.map((t, i) => `<li class="${i === clues.length - 1 ? "is-new" : ""}"><span class="num">Clue ${i + 1}</span>${esc(t)}</li>`).join("")}
      </ol>
      ${game.wrong.length ? `<p class="wrong-list">Not: ${game.wrong.map(esc).join(", ")}</p>` : ""}
      <p class="feedback" role="status">${esc(feedback)}</p>
      <form id="guess-form" class="guess" autocomplete="off">
        <label for="guess" class="visually-hidden">Your guess</label>
        <input id="guess" name="guess" type="text" placeholder="Type your guess" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" enterkeyhint="go" required>
        <button type="submit" class="primary">Guess</button>
      </form>
      <p class="small muted">Clue ${game.clueCount} of ${CONFIG.cluesPerRound}. A right guess now scores ${game.clueCount}.</p>
    </section>`, "#guess");

  document.getElementById("guess-form").addEventListener("submit", (e) => {
    e.preventDefault();
    const guess = e.target.guess.value.trim();
    if (!guess) return;
    handleGuess(guess);
  });
}

function handleGuess(guess) {
  const c = current();
  if (isCorrectGuess(guess, c, creatures)) return endTurn(game.clueCount);
  game.wrong.push(guess);
  if (game.clueCount >= CONFIG.cluesPerRound) return endTurn(null);
  game.clueCount++;
  persist("turn");
  showRound(`"${guess}" is not right. Here is another clue.`);
}

function creditHtml(c) {
  if (!c.credit) return "";
  const safe = /^https:\/\//.test(c.source) ? c.source : "";
  const text = esc(c.credit);
  return `<span class="credit">${safe ? `<a href="${esc(safe)}" target="_blank" rel="noopener">${text}</a>` : text}</span>`;
}

function drawingHtml(c) {
  if (c.drawing) {
    return `<img class="drawing" src="images/${encodeURIComponent(c.drawing)}" alt="Illustration of ${esc(c.name)}">`;
  }
  return `<div class="drawing placeholder" role="img" aria-label="Drawing coming soon"><span>Drawing coming soon</span></div>`;
}

function endTurn(guessedOn) {
  const c = current();
  player().results.push({ name: c.name, guessedOn, score: roundScore(guessedOn) });
  persist("reveal");
  showReveal();
}

// The answer screen. Shown after a turn, or again when a game is resumed at this point.
function showReveal() {
  const c = current();
  const { guessedOn, score } = player().results.at(-1);
  const lastTurn = game.turn === game.players.length - 1;
  const lastRound = game.round === CONFIG.roundsPerGame - 1;
  const gameOver = lastTurn && lastRound;
  const who = game.multi ? `${esc(player().name)}: ` : "";
  let next;
  if (gameOver) next = game.multi ? "See final scores" : "See final score";
  else if (game.multi) next = `Next: ${esc(game.players[(game.turn + 1) % game.players.length].name)}`;
  else next = "Next round";
  render(`
    <section class="reveal">
      <p class="result ${guessedOn ? "is-right" : "is-missed"}">
        ${who}${guessedOn ? `Correct on clue ${guessedOn}. ${points(score)}.` : `Not guessed this time. ${points(score)}.`}
      </p>
      <figure class="specimen">
        ${drawingHtml(c)}
        <figcaption>
          <span class="specimen-name">${esc(c.name)}</span>
          <span class="specimen-meta">${esc([c.group, c.period, c.where].filter(Boolean).join(" · "))}</span>
          ${c.description ? `<span class="specimen-desc">${esc(c.description)}</span>` : ""}
          ${creditHtml(c)}
        </figcaption>
      </figure>
      <button id="next" class="primary">${next}</button>
    </section>`, "#next");
  document.getElementById("next").addEventListener("click", () => {
    if (gameOver) return showSummary();
    if (lastTurn) { game.round++; game.turn = 0; } else game.turn++;
    startTurn();
  });
}

function showSummary() {
  game.over = true;
  clearGame();
  if (game.multi) return showMultiSummary();
  const p = game.players[0];
  const total = totalOf(p);
  const isBest = recordGame(game.level, total);
  render(`
    <section class="summary">
      <p class="label">${esc(game.level)} · Final score</p>
      <p class="total">${total}</p>
      ${isBest ? `<p class="best">New best score for ${esc(game.level)} on this device.</p>` : ""}
      <table class="results">
        <thead><tr><th>Round</th><th>Creature</th><th>Clue</th><th>Points</th></tr></thead>
        <tbody>
          ${p.results.map((r, i) => `<tr><td>${i + 1}</td><td>${esc(r.name)}</td><td>${r.guessedOn ?? "–"}</td><td>${r.score}</td></tr>`).join("")}
        </tbody>
      </table>
      ${summaryActions()}
    </section>`, "#again");
  bindSummaryActions();
}

function showMultiSummary() {
  const table = standings(game.players);
  const winners = table.filter((r) => r.place === 1);
  const headline = winners.length === 1
    ? `${esc(winners[0].name)} wins!`
    : `It's a tie between ${listNames(winners.map((w) => esc(w.name)))}!`;
  const rounds = Array.from({ length: CONFIG.roundsPerGame }, (_, i) => i);
  render(`
    <section class="summary">
      <p class="label">${esc(game.level)} · Final scores</p>
      <p class="winner">${headline}</p>
      <p class="small muted">Lowest total wins, with ${points(winners[0].total)}.</p>
      <table class="results standings">
        <thead><tr><th>Place</th><th>Player</th><th>Total</th></tr></thead>
        <tbody>${table.map((r) => `<tr class="${r.place === 1 ? "is-winner" : ""}"><td>${r.place}</td><td>${esc(r.name)}</td><td>${r.total}</td></tr>`).join("")}</tbody>
      </table>
      <h2 class="label">Round by round</h2>
      <table class="results by-round">
        <thead><tr><th>Player</th>${rounds.map((i) => `<th>${i + 1}</th>`).join("")}</tr></thead>
        <tbody>
          ${game.players.map((p) => `<tr><td>${esc(p.name)}</td>${p.results.map((r) => `<td>${r.score}</td>`).join("")}</tr>`).join("")}
        </tbody>
      </table>
      <details class="creatures-list">
        <summary>See everyone's creatures</summary>
        ${game.players.map((p) => `<p><strong>${esc(p.name)}:</strong> ${p.results.map((r) => `${esc(r.name)} (${r.score})`).join(", ")}</p>`).join("")}
      </details>
      ${summaryActions()}
    </section>`, "#again");
  bindSummaryActions();
}

function summaryActions() {
  return `
      <div class="actions">
        <button id="again" class="primary">Play again</button>
        <button id="home" class="secondary">${game.multi ? "Change players or level" : "Change level"}</button>
      </div>`;
}

function bindSummaryActions() {
  const { level, players } = game;
  document.getElementById("again").addEventListener("click", () => startGame(level, players.map((p) => p.name)));
  document.getElementById("home").addEventListener("click", showHome);
}

// ---------- Start ----------
function goHome() {
  if (!inProgress() || confirm(`Go back to the start? This game is saved, so you can resume it for the next ${CONFIG.resumeHours} hours.`)) showHome();
}
document.getElementById("home-link").addEventListener("click", (e) => { e.preventDefault(); goHome(); });
homeButton.addEventListener("click", goHome);

loadContent()
  .then((data) => {
    creatures = data.creatures;
    document.body.dataset.source = data.source;
    showHome();
  })
  .catch((err) => {
    console.error(err);
    render(`<p class="feedback">Sorry, the game content could not be loaded. Please check your connection and reload.</p>`, null, true);
  });
