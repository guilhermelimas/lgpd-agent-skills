const HEADLINES = { a: "Aulas particulares on-line", b: "Encontre o professor certo" };

export function renderHome({ headline }: { headline: "a" | "b" }): void {
  document.querySelector("#headline")!.textContent = HEADLINES[headline];
}
