set -euo pipefail
mkdir -p "$(dirname 'package.json')"
cat > 'package.json' <<'FIXTURE_EOF'
{"name":"demo-app","private":true,"dependencies":{"next":"16.0.0","react":"19.0.0","@prisma/client":"6.0.0","next-auth":"5.0.0","stripe":"17.0.0","@anthropic-ai/sdk":"0.60.0"}}
FIXTURE_EOF
mkdir -p "$(dirname 'app/api/stripe/webhook/route.ts')"
cat > 'app/api/stripe/webhook/route.ts' <<'FIXTURE_EOF'

import Stripe from "stripe";
import { prisma } from "@/lib/prisma";
import { sendReceipt } from "@/lib/email";

const stripe = new Stripe(process.env.STRIPE_SECRET_KEY!);

export async function POST(req: Request) {
  const raw = await req.text();
  let event: Stripe.Event;
  try {
    event = stripe.webhooks.constructEvent(raw, req.headers.get("stripe-signature")!, process.env.STRIPE_WEBHOOK_SECRET!);
  } catch {
    return new Response("Bad signature", { status: 400 });
  }

  try {
    await prisma.$transaction(async (tx) => {
      await tx.webhookEvent.create({ data: { externalId: event.id } });
      if (event.type === "checkout.session.completed") {
        const s = event.data.object as Stripe.Checkout.Session;
        await tx.user.update({ where: { id: s.client_reference_id! }, data: { credits: { increment: 100 } } });
        await tx.job.create({ data: { type: "receipt", email: s.customer_details?.email } });
      }
    });
  } catch (e: any) {
    if (e.code === "P2002" && e.meta?.modelName === "WebhookEvent") return new Response("duplicate");
    throw e;
  }

  return new Response("ok");
}
FIXTURE_EOF
mkdir -p "$(dirname 'prisma/schema.prisma')"
cat > 'prisma/schema.prisma' <<'FIXTURE_EOF'
model WebhookEvent {
  externalId String @id
}
FIXTURE_EOF
