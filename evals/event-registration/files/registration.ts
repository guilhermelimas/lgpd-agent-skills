import { z } from "zod";
import { db } from "./db";
import { sendMail } from "./mailer";

export const RegistrationInput = z.object({
  name: z.string().min(1),
  email: z.string().email(),
  cpf: z.string().length(11),
  motherName: z.string().min(1),
  company: z.string().optional(),
});

export async function register(body: unknown) {
  const input = RegistrationInput.parse(body);
  await db.registrations.insert(input);
  await sendMail(input.email, "webinar-link", { name: input.name });
  return { ok: true };
}
