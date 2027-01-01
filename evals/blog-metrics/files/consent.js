import { flush, loadAnalytics } from "./analytics.js";

const KEY = "privacy-choice";

export function currentChoice() {
  return JSON.parse(localStorage.getItem(KEY) ?? "null");
}

export function saveChoice(choice) {
  localStorage.setItem(KEY, JSON.stringify({ ...choice, version: "2026-05", at: Date.now() }));
  if (choice.analytics) loadAnalytics();
  flush();
}
