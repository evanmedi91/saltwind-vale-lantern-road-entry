// Saltwind Vale — Lantern Road
// Open-world exploration entry: the playable game lives in index.html.
export const game = {
  title: "Saltwind Vale",
  subtitle: "Lantern Road",
  genre: "open-world exploration",
  entry: "index.html",
} as const;

export function describe(): string {
  return `${game.title}: ${game.subtitle} — ${game.genre}`;
}

console.log(describe());
// Lanterns lit, road open.
