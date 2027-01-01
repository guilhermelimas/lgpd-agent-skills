const queue = [];
const ENDPOINT = "https://metrics.example.com/collect";

export function track(name, props = {}) {
  queue.push({ name, props, page: location.pathname, visitor: visitorId(), at: Date.now() });
  if (window.analyticsReady) flush();
}

export function flush() {
  while (queue.length) navigator.sendBeacon(ENDPOINT, JSON.stringify(queue.shift()));
}

export function loadAnalytics() {
  const script = document.createElement("script");
  script.src = "https://metrics.example.com/sdk.js";
  script.onload = () => { window.analyticsReady = true; };
  document.head.append(script);
}

function visitorId() {
  const found = localStorage.getItem("visitor-id");
  if (found) return found;
  const created = crypto.randomUUID();
  localStorage.setItem("visitor-id", created);
  return created;
}
