import { readChoice } from "./consent";

const loaded = new Set<string>();

function load(src: string): void {
  if (loaded.has(src)) return;
  loaded.add(src);
  const tag = document.createElement("script");
  tag.src = src;
  tag.async = true;
  document.head.append(tag);
}

export function applyChoice(): void {
  const choice = readChoice();
  if (choice?.ads) load("https://ads.example.net/pixel.js");
  if (choice?.analytics) load("https://metrics.example.net/m.js");
}

window.addEventListener("consent", applyChoice);
applyChoice();
