// Adaptación docente del ejemplo MIT de Microsoft: pedidos simulados con validación.
import { app, HttpRequest, HttpResponseInit, InvocationContext } from "@azure/functions";
import data from "../data.json";
export async function placeOrder(req: HttpRequest, context: InvocationContext): Promise<HttpResponseInit> {
  const bad = (message: string): HttpResponseInit => ({ status: 400, jsonBody: { message } });
  let order: any;
  try { order = await req.json(); } catch { return bad("Invalid JSON format"); }
  if (!order || typeof order !== 'object' || !Array.isArray(order.dishes) || order.dishes.length === 0 || order.dishes.length > 50) return bad("Expected 1 to 50 dishes");
  let cents = 0;
  for (const item of order.dishes) {
    if (!item || typeof item.name !== 'string' || !item.name.trim() || !Number.isInteger(item.quantity) || item.quantity < 1 || item.quantity > 100) return bad("Invalid dish name or quantity (integer 1 to 100)");
    const name = item.name.trim().toLowerCase();
    const exact = data.filter(d => d.name.toLowerCase() === name);
    const matches = exact.length ? exact : data.filter(d => d.name.toLowerCase().includes(name));
    if (matches.length !== 1) return bad("Unknown or ambiguous dish");
    cents += Math.round(matches[0].price * 100) * item.quantity;
  }
  return { status: 201, jsonBody: { order_id: Math.floor(Math.random() * 10000), status: "confirmed", total_price: cents / 100 } };
}
app.http("orders", { methods: ["POST"], authLevel: "anonymous", handler: placeOrder });
