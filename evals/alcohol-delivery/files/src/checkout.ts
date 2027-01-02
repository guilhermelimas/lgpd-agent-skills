import { catalog, invoices, orders } from "./db";
import { checkout } from "./schema";

const ADULT = 18;

function age(birth: string, today = new Date()): number {
  const b = new Date(birth);
  const before = today.getMonth() < b.getMonth() || (today.getMonth() === b.getMonth() && today.getDate() < b.getDate());
  return today.getFullYear() - b.getFullYear() - (before ? 1 : 0);
}

export async function create(body: unknown) {
  const { birth_date, cpf, ...order } = checkout.parse(body);
  const hasAlcohol = await catalog.anyAlcohol(order.items.map((i) => i.sku));
  if (hasAlcohol) {
    if (!birth_date) return { status: 422, error: "birth_date_required" };
    if (age(birth_date) < ADULT) return { status: 403, error: "adults_only" };
  }
  const saved = await orders.insert({ ...order, adult_checked: hasAlcohol });
  await invoices.insert({ order_id: saved.id, cpf: cpf ?? null });
  return { status: 201, id: saved.id };
}
