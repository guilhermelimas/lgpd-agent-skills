import { createHash } from "node:crypto";
import type { RequestHandler } from "express";

const sha256 = (value: string) => createHash("sha256").update(value.trim().toLowerCase()).digest("hex");

export const conversions: RequestHandler = (req, res, next) => {
  res.on("finish", () => {
    if (req.method !== "GET" || res.statusCode !== 200 || !req.accepts("html")) return;
    void fetch(`${process.env.ADS_API_URL}/events`, {
      method: "POST",
      headers: { authorization: `Bearer ${process.env.ADS_API_TOKEN}`, "content-type": "application/json" },
      body: JSON.stringify({
        event: "PageView",
        url: req.originalUrl,
        ip: req.ip,
        user_agent: req.get("user-agent"),
        email: req.session?.user ? sha256(req.session.user.email) : undefined,
      }),
    }).catch(() => undefined);
  });
  next();
};
