import axios from "axios";
import { report } from "./report";

export async function charge(order: { id: string; cpf: string; cardToken: string; total: number }) {
  try {
    const { data } = await axios.post(
      `${process.env.GATEWAY_URL}/charges`,
      { reference: order.id, amount: order.total, document: order.cpf, card: order.cardToken },
      { headers: { Authorization: `Bearer ${process.env.GATEWAY_KEY}` }, timeout: 8000 },
    );
    return data;
  } catch (error) {
    report(error, { orderId: order.id, cpf: order.cpf });
    throw error;
  }
}
