import express from "express";
import cookieParser from "cookie-parser";
import session from "express-session";
import { csrf } from "./csrf";
import { conversions } from "./conversions";
import { routes } from "./routes";

export const app = express();

app.use(cookieParser());
app.use(
  session({
    name: "sid",
    secret: process.env.SESSION_SECRET!,
    resave: false,
    saveUninitialized: false,
    cookie: { httpOnly: true, secure: true, sameSite: "lax", maxAge: 1000 * 60 * 60 * 8 },
  }),
);
app.use(csrf({ cookie: "csrf" }));
app.use(conversions);
app.use(routes);
