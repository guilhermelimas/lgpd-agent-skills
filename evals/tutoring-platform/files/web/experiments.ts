const KEY = "exp_uid";

function uid(): string {
  let id = localStorage.getItem(KEY);
  if (!id) {
    id = crypto.randomUUID();
    localStorage.setItem(KEY, id);
  }
  return id;
}

export function variant(experiment: string): "a" | "b" {
  const id = uid();
  const side = id.charCodeAt(0) % 2 === 0 ? "a" : "b";
  navigator.sendBeacon(
    "https://collect.abtool.example.org/exposure",
    JSON.stringify({ id, experiment, side, url: location.href, referrer: document.referrer }),
  );
  return side;
}
