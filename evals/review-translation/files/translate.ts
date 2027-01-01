import type { Review } from "./types";

export async function translateReview(review: Review, target: string): Promise<string> {
  const response = await fetch(`${process.env.TRANSLATE_URL}/v1/translate`, {
    method: "POST",
    headers: {
      "content-type": "application/json",
      authorization: `Bearer ${process.env.TRANSLATE_KEY}`,
    },
    body: JSON.stringify({ target, text: review.text, metadata: review }),
  });
  if (!response.ok) throw new Error(`translation failed: ${response.status}`);
  return (await response.json()).text;
}
