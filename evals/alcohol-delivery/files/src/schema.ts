import { z } from "zod";

export const checkout = z.object({
  name: z.string().min(1),
  phone: z.string().min(10),
  address: z.string().min(1),
  items: z.array(z.object({ sku: z.string(), alcohol: z.boolean(), qty: z.number().int().positive() })).min(1),
  birth_date: z.string().date().optional(),
  cpf: z.string().length(11).optional(),
  delivery_note: z.string().max(200).optional(),
});

export type Checkout = z.infer<typeof checkout>;
