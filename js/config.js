// Settings that are meant to be changed without touching the game code.
export const CONFIG = {
  // "Publish to web" CSV links for the two tabs of the content sheet.
  // Leave empty to use only the backup copy in data/content.json.
  creaturesCsvUrl: "",
  cluesCsvUrl: "",

  // v1 uses every clue. Later versions: set to true to use only clues marked "Yes" in "Checked?".
  onlyCheckedClues: false,

  roundsPerGame: 5,
  cluesPerRound: 10,
  missScore: 11, // points when a creature is not guessed after all clues

  // How many recently played creatures to avoid repeating in the next games.
  recentMemory: 10,

  // How long to wait for the live sheet before using the backup copy.
  liveTimeoutMs: 6000,
};

export const LEVELS = [
  { id: "Novice", blurb: "Well-known creatures, everyday words." },
  { id: "Apprentice", blurb: "More creatures, more specific facts and some scientific terms." },
  { id: "Paleontologist", blurb: "All creatures, with detailed facts a dinosaur enthusiast would know." },
];
