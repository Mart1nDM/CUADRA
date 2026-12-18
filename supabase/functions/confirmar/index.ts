// Quadra · correo de confirmación de preinscripción
// POST  (Database Webhook de INSERT en preinscripciones, con header x-webhook-secret) → envía el correo
// GET   ?t=<token>  (link del correo) → marca el correo como verificado y vuelve a la landing
// Variables (supabase secrets set ...): RESEND_API_KEY, WEBHOOK_SECRET, SITE_URL, MAIL_FROM
import { createClient } from "npm:@supabase/supabase-js@2.49.4";

const sb = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);
const SITE = Deno.env.get("SITE_URL") ?? "https://quadraapp.com.ar";
const FROM = Deno.env.get("MAIL_FROM") ?? "Quadra <hola@quadraapp.com.ar>";
const FN_URL = `${Deno.env.get("SUPABASE_URL")}/functions/v1/confirmar`;
const esc = (s: string) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]!));
const UUID = /^[0-9a-f-]{36}$/i;

function mail(nombre: string, link: string) {
  return `<!doctype html><html><body style="margin:0;background:#FFF4E2;font-family:Arial,sans-serif;color:#1D1022">
  <div style="max-width:520px;margin:0 auto;padding:32px 24px">
    <img src="${SITE}/logo-mail.png" width="160" height="59" alt="Quadra" style="display:block;border:0;outline:none">
    <h1 style="font-size:24px;margin:24px 0 8px">¡Hola, ${esc(nombre.split(" ")[0])}! Recibimos tus datos.</h1>
    <p style="font-size:16px;line-height:1.5">Gracias por preinscribirte en Quadra. Confirmá tu correo con este botón:</p>
    <p style="margin:24px 0"><a href="${link}" style="background:#F4B42A;color:#1D1022;text-decoration:none;font-weight:700;padding:14px 24px;border-radius:999px;display:inline-block">Confirmar mi correo</a></p>
    <p style="font-size:16px;line-height:1.5">Cuando termine el período de selección te vamos a escribir para contarte cómo sigue.</p>
    <p style="font-size:13px;color:#5B4766;margin-top:32px">Si no fuiste vos, ignorá este correo y no guardaremos tu dirección como confirmada.</p>
  </div></body></html>`;
}

Deno.serve(async (req) => {
  const url = new URL(req.url);
  if (req.method === "GET") {
    const t = url.searchParams.get("t") ?? "";
    let ok = false;
    if (UUID.test(t)) {
      const { data, error } = await sb.from("preinscripciones").update({ email_verificado: true })
        .eq("token_verificacion", t).select("id");
      if (error) console.error("verificar: no se pudo actualizar", error);
      else if (!data?.length) console.warn("verificar: ningún registro con ese token");
      ok = !error && !!data?.length;
    } else console.warn("verificar: token con formato inválido");
    return Response.redirect(`${SITE}/#${ok ? "verificado" : "verificacion-fallida"}`, 302);
  }
  if (req.method !== "POST" || req.headers.get("x-webhook-secret") !== Deno.env.get("WEBHOOK_SECRET")) {
    return new Response("forbidden", { status: 403 });
  }
  const { record } = await req.json();
  if (!record?.email || record.correo_enviado_at) return new Response("skip");
  const link = `${FN_URL}?t=${record.token_verificacion}`;
  const r = await fetch("https://api.resend.com/emails", {
    method: "POST",
    headers: { Authorization: `Bearer ${Deno.env.get("RESEND_API_KEY")}`, "Content-Type": "application/json" },
    body: JSON.stringify({ from: FROM, to: [record.email], subject: "Recibimos tu preinscripción en Quadra", html: mail(record.nombre, link) }),
  });
  if (!r.ok) {
    const detalle = await r.text();
    console.error("resend: no se pudo enviar", r.status, detalle);
    return new Response(detalle, { status: 502 });
  }
  const { error } = await sb.from("preinscripciones").update({ correo_enviado_at: new Date().toISOString() }).eq("id", record.id);
  if (error) console.error("marcar correo enviado: no se pudo actualizar", error);
  return new Response("ok");
});
