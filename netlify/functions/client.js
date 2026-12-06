/**
 * Northern Peak Systems — post-checkout confirmation (Netlify Function)
 *
 * Endpoint: POST /api/client  {action: "verify", session_id}
 *   Stripe sends the buyer back to /client.html?session_id=...; the page calls this to confirm the
 *   payment with the Stripe API (never trusting the redirect) and to show the plan they bought.
 *   Only works within 48 hours of checkout, so old success URLs can't be replayed.
 *   It also runs the once-only purchase steps (welcome email, team notice, GHL event) in case the
 *   page gets here before the webhook; those steps are guarded so nothing is sent twice.
 *
 * The Client Hub (setup form, uploads, billing, sign-in links) was retired in December 2026: setup
 * now runs through GoHighLevel and customers sign in at app.northernpeaksystems.ca.
 *
 * Env vars: STRIPE_SECRET_KEY, SUPABASE_URL, SUPABASE_SERVICE_KEY, RESEND_API_KEY, GHL_WEBHOOK_URL (optional)
 */
const customers = require("../lib/customers");
const plans = require("../lib/plans");
const { corsHeaders, json, parseJson, log } = require("../lib/util");

const SESSION_MAX_AGE_S = 48 * 3600;

/** What the page shows: nothing a stranger with the session ID could misuse. */
function publicView(row) {
  const plan = plans.getPlan(row.plan) || {};
  return { plan: row.plan, plan_label: plan.label, name: row.name, subscription_status: row.subscription_status };
}

const actions = {
  async verify(body) {
    const id = String(body.session_id || "");
    if (!/^cs_(test|live)_[A-Za-z0-9]{10,}$/.test(id)) return json(400, { error: "invalid_session" });
    const r = await customers.recordCheckout(id);
    const s = r.session || {};
    if (!r.paid) {
      if (s.status === "complete" && s.payment_status === "unpaid") return json(202, { status: "pending" });
      return json(402, { status: "not_paid" });
    }
    if (Math.floor(Date.now() / 1000) - s.created > SESSION_MAX_AGE_S) return json(410, { status: "session_expired" });
    await customers.afterPurchase(r.row).catch((e) => log("error", "after_purchase_from_verify", { message: e.message }));
    const row = (await customers.getRow(r.row.stripe_subscription_id)) || r.row;
    return json(200, { status: "ok", session: s.id, amount: (s.amount_total || 0) / 100, currency: String(s.currency || "cad").toUpperCase(), customer: publicView(row) });
  },
};

exports.handler = async (event) => {
  const cors = corsHeaders(event);
  if (event.httpMethod === "OPTIONS") return { statusCode: 204, headers: cors, body: "" };
  if (event.httpMethod !== "POST") return json(405, { error: "method_not_allowed" }, cors);
  const body = parseJson(event);
  if (!body || !Object.prototype.hasOwnProperty.call(actions, body.action)) return json(400, { error: "bad_request" }, cors);
  try {
    const r = await actions[body.action](body);
    r.headers = { ...cors, ...r.headers };
    return r;
  } catch (e) {
    log("error", "client_verify_failed", { action: body.action, code: e.code, message: e.message });
    const unavailable = ["stripe_not_configured", "database_not_configured", "email_not_configured"].includes(e.code);
    return json(unavailable ? 503 : 500, { error: unavailable ? "not_configured" : "server_error" }, cors);
  }
};
