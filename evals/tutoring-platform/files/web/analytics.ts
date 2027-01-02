export function start(): void {
  const tag = document.createElement("script");
  tag.src = "https://metrics.example.net/m.js";
  tag.async = true;
  document.head.append(tag);
}
