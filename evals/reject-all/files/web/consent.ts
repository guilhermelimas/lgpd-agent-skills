export type Choice = { ads: boolean; analytics: boolean; version: string; at: string };

const COOKIE = "consent";

export function readChoice(): Choice | null {
  const raw = document.cookie.split("; ").find((c) => c.startsWith(`${COOKIE}=`));
  return raw ? JSON.parse(decodeURIComponent(raw.slice(COOKIE.length + 1))) : null;
}

export function saveChoice(ads: boolean, analytics: boolean): void {
  const choice: Choice = { ads, analytics, version: "2026-09", at: new Date().toISOString() };
  document.cookie = `${COOKIE}=${encodeURIComponent(JSON.stringify(choice))}; path=/; max-age=15552000; secure; samesite=lax`;
  window.dispatchEvent(new CustomEvent("consent", { detail: choice }));
}
