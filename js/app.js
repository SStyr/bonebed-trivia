// Screens and game flow for single-player.
import { CONFIG, LEVELS } from "./config.js";
import { loadContent } from "./content.js";
import { isCorrectGuess } from "./match.js";
import { poolForLevel, pickCreatures, roundScore } from "./game.js";
import { getRecent, addRecent, getStats, recordGame } from "./storage.js";

const app = document.getElementById("app");
let creatures = [];
let selectedLevel = "Novice";
let game = null;

const esc = (s) =>
  String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);

function render(html, focusSelector) {
  app.innerHTML = html;
  window.scrollTo(0, 0);
  const el = focusSelector && app.querySelector(focusSelector);
  if (el) el.focus();
}

// ---------- Home ----------
function showHome() {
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

  render(`
    <section class="home">
      <p class="lede">Name the prehistoric creature in as few clues as possible. Lowest score wins.</p>
      <h2 class="label">Choose a level</h2>
      <form id="start-form">
        <div class="levels">${levels}</div>
        <h2 class="label">Players</h2>
        <div class="modes">
          <span class="mode is-selected">Single player</span>
          <span class="mode is-disabled" title="Coming soon">Pass the phone <small>coming soon</small></span>
        </div>
        <button type="submit" class="primary">Start game</button>
      </form>
      ${stats.gamesPlayed ? `<p class="small muted">Games played on this device: ${stats.gamesPlayed}</p>` : ""}
    </section>`);

  const form = document.getElementById("start-form");
  form.addEventListener("change", (e) => { if (e.target.name === "level") selectedLevel = e.target.value; });
  form.addEventListener("submit", (e) => {
    e.preventDefault();
    const chosen = form.querySelector('input[name="level"]:checked');
    if (chosen) startGame(chosen.value);
  });
}

// ---------- Game ----------
function startGame(level) {
  const pool = poolForLevel(creatures, level);
  const picks = pickCreatures(pool, CONFIG.roundsPerGame, getRecent());
  addRecent(picks.map((c) => c.name));
  game = { level, picks, round: 0, results: [] };
  startRound();
}

function startRound() {
  game.clueCount = 1;
  game.wrong = [];
  showRound();
}

function current() {
  return game.picks[game.round];
}

function showRound(feedback = "") {
  const c = current();
  const clues = c.clues[game.level].slice(0, game.clueCount);
  const total = game.results.reduce((s, r) => s + r.score, 0);
  render(`
    <section class="round">
      <div class="status">
        <span>Round ${game.round + 1} of ${CONFIG.roundsPerGame}</span>
        <span>${esc(game.level)}</span>
        <span>Score ${total}</span>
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
  if (isCorrectGuess(guess, c, creatures)) return endRound(game.clueCount);
  game.wrong.push(guess);
  if (game.clueCount >= CONFIG.cluesPerRound) return endRound(null);
  game.clueCount++;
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

function endRound(guessedOn) {
  const c = current();
  const score = roundScore(guessedOn);
  game.results.push({ name: c.name, guessedOn, score });
  const last = game.round === CONFIG.roundsPerGame - 1;
  render(`
    <section class="reveal">
      <p class="result ${guessedOn ? "is-right" : "is-missed"}">
        ${guessedOn ? `Correct on clue ${guessedOn}. ${score} ${score === 1 ? "point" : "points"}.` : `Not guessed this time. ${score} points.`}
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
      <button id="next" class="primary">${last ? "See final score" : "Next round"}</button>
    </section>`, "#next");
  document.getElementById("next").addEventListener("click", () => {
    if (last) return showSummary();
    game.round++;
    startRound();
  });
}

function showSummary() {
  const total = game.results.reduce((s, r) => s + r.score, 0);
  const isBest = recordGame(game.level, total);
  render(`
    <section class="summary">
      <p class="label">${esc(game.level)} · Final score</p>
      <p class="total">${total}</p>
      ${isBest ? `<p class="best">New best score for ${esc(game.level)} on this device.</p>` : ""}
      <table class="results">
        <thead><tr><th>Round</th><th>Creature</th><th>Clue</th><th>Points</th></tr></thead>
        <tbody>
          ${game.results.map((r, i) => `<tr><td>${i + 1}</td><td>${esc(r.name)}</td><td>${r.guessedOn ?? "–"}</td><td>${r.score}</td></tr>`).join("")}
        </tbody>
      </table>
      <div class="actions">
        <button id="again" class="primary">Play again</button>
        <button id="home" class="secondary">Change level</button>
      </div>
    </section>`, "#again");
  document.getElementById("again").addEventListener("click", () => startGame(game.level));
  document.getElementById("home").addEventListener("click", showHome);
}

// ---------- Start ----------
document.getElementById("home-link").addEventListener("click", (e) => {
  e.preventDefault();
  if (!game || confirm("Leave this game and go back to the start?")) { game = null; showHome(); }
});

loadContent()
  .then((data) => {
    creatures = data.creatures;
    document.body.dataset.source = data.source;
    showHome();
  })
  .catch((err) => {
    console.error(err);
    render(`<p class="feedback">Sorry, the game content could not be loaded. Please check your connection and reload.</p>`);
  });
