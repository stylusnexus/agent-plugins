set -euo pipefail
mkdir -p "$(dirname 'package.json')"
cat > 'package.json' <<'FIXTURE_EOF'
{"name":"demo-app","private":true,"dependencies":{"next":"16.0.0","react":"19.0.0","@prisma/client":"6.0.0","next-auth":"5.0.0","stripe":"17.0.0","@anthropic-ai/sdk":"0.60.0"}}
FIXTURE_EOF
mkdir -p "$(dirname 'app/api/chat/route.ts')"
cat > 'app/api/chat/route.ts' <<'FIXTURE_EOF'

import { auth } from "@/auth";
import { prisma } from "@/lib/prisma";
import Anthropic from "@anthropic-ai/sdk";

const client = new Anthropic();

export async function POST(req: Request) {
  const session = await auth();
  if (!session?.user) return new Response("Unauthorized", { status: 401 });
  const key = (req.headers.get("x-forwarded-for") ?? "").split(",")[0];
  const windowStart = Math.floor(Date.now() / 600000);
  const used = await prisma.rateLimit.count({ where: { key, windowStart } });
  if (used >= 20) return new Response("Too many requests", { status: 429 });
  await prisma.rateLimit.create({ data: { key, windowStart } });
  const { message } = await req.json();
  const reply = await client.messages.create({ model: "claude-haiku-4-5", max_tokens: 500, messages: [{ role: "user", content: String(message).slice(0, 4000) }] });
  return Response.json({ content: reply.content });
}
FIXTURE_EOF
