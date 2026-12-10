// Settings that are meant to be changed without touching the game code.
export const CONFIG = {
  // "Publish to web" CSV links for the two tabs of the content sheet.
  // Leave empty to use only the backup copy in data/content.json.
  creaturesCsvUrl: "https://docs.google.com/spreadsheets/d/e/2PACX-1vQC2dNk6WloOzdjGTcih541qtRfG0Oea_z_cv1nla5UhEnYcXaXcr3H-RSeKJ9y3En-Q4d7zgtNeRL-/pub?gid=0&single=true&output=csv",
  cluesCsvUrl: "https://docs.google.com/spreadsheets/d/e/2PACX-1vQC2dNk6WloOzdjGTcih541qtRfG0Oea_z_cv1nla5UhEnYcXaXcr3H-RSeKJ9y3En-Q4d7zgtNeRL-/pub?gid=1&single=true&output=csv",

  // v1 uses every clue. Later versions: set to true to use only clues marked "Yes" in "Checked?".
  onlyCheckedClues: false,

  roundsPerGame: 5,
  minPlayers: 2, // pass-the-phone mode
  maxPlayers: 6,
  cluesPerRound: 10,
  missScore: 11, // points when a creature is not guessed after all clues

  // How many recently played creatures to avoid repeating in the next games.
  recentMemory: 10,

  // An unfinished game is saved on the device and can be resumed for this many hours
  // (after pressing Back by mistake, opening a picture credit, reloading, and so on).
  resumeHours: 24,

  // How long to wait for the live sheet before using the backup copy.
  liveTimeoutMs: 6000,
};

export const LEVELS = [
  { id: "Novice", blurb: "Well-known creatures, everyday words." },
  { id: "Apprentice", blurb: "More creatures, more specific facts and some scientific terms." },
  { id: "Paleontologist", blurb: "All creatures, with detailed facts a dinosaur enthusiast would know." },
];
