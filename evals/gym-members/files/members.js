import { Router } from "express";
import { pool } from "./db.js";
import { requireRole } from "./auth.js";

export const members = Router();

members.get("/members", requireRole("reception", "trainer", "manager"), async (req, res) => {
  const { rows } = await pool.query(
    "SELECT * FROM members WHERE unit_id = $1 ORDER BY name LIMIT 100",
    [req.user.unitId],
  );
  res.json(rows);
});
