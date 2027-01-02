export type Choice = { analytics: boolean; version: string };

export function choice(): Choice | null {
  const raw = localStorage.getItem("choice");
  return raw ? (JSON.parse(raw) as Choice) : null;
}

export function save(analytics: boolean): void {
  localStorage.setItem("choice", JSON.stringify({ analytics, version: "3" }));
  location.reload();
}
