set -euo pipefail
mkdir -p "$(dirname 'package.json')"
cat > 'package.json' <<'FIXTURE_EOF'
{"name":"demo-app","private":true,"dependencies":{"next":"16.0.0","react":"19.0.0","@prisma/client":"6.0.0","next-auth":"5.0.0","stripe":"17.0.0","@anthropic-ai/sdk":"0.60.0"}}
FIXTURE_EOF
mkdir -p "$(dirname 'app/api/chat/route.ts')"
cat > 'app/api/chat/route.ts' <<'FIXTURE_EOF'

import { auth } from "@/auth";
import { prisma } from "@/lib/prisma";
import { checkRateLimit } from "@/lib/rate-limit";
import Anthropic from "@anthropic-ai/sdk";

const client = new Anthropic();

export async function POST(req: Request) {
  const session = await auth();
  if (!session?.user) return new Response("Unauthorized", { status: 401 });
  const key = `llm:${session.user.id}`;
  const windowStart = Math.floor(Date.now() / 600000);
  const { allowed } = await checkRateLimit(key, 20, 600);
  if (!allowed) return new Response("Too many requests", { status: 429 });
  const { message } = await req.json();
  const reply = await client.messages.create({ model: "claude-haiku-4-5", max_tokens: 500, messages: [{ role: "user", content: String(message).slice(0, 4000) }] });
  return Response.json({ content: reply.content });
}
FIXTURE_EOF
mkdir -p "$(dirname 'app/actions/summarize.ts')"
cat > 'app/actions/summarize.ts' <<'FIXTURE_EOF'
"use server";
import Anthropic from "@anthropic-ai/sdk";
const client = new Anthropic();
export async function summarize(text: string) {
  return client.messages.create({ model: "claude-haiku-4-5", max_tokens: 500, messages: [{ role: "user", content: text }] });
}
FIXTURE_EOF
