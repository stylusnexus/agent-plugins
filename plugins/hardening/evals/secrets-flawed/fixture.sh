set -euo pipefail
mkdir -p "$(dirname 'package.json')"
cat > 'package.json' <<'FIXTURE_EOF'
{"name":"demo-app","private":true,"dependencies":{"next":"16.0.0","react":"19.0.0","@prisma/client":"6.0.0","next-auth":"5.0.0","stripe":"17.0.0","@anthropic-ai/sdk":"0.60.0"}}
FIXTURE_EOF
mkdir -p "$(dirname '.gitignore')"
cat > '.gitignore' <<'FIXTURE_EOF'
.env*
!.env.example
node_modules
.next
FIXTURE_EOF
mkdir -p "$(dirname 'app/components/Chat.tsx')"
cat > 'app/components/Chat.tsx' <<'FIXTURE_EOF'

"use client";
import Anthropic from "@anthropic-ai/sdk";
const client = new Anthropic({ apiKey: process.env.NEXT_PUBLIC_ASSISTANT_KEY, dangerouslyAllowBrowser: true });
export function Chat() {
  return <button onClick={() => client.messages.create({ model: "claude-haiku-4-5", max_tokens: 100, messages: [{ role: "user", content: "hi" }] })}>Ask</button>;
}
FIXTURE_EOF
mkdir -p "$(dirname 'app/api/login/route.ts')"
cat > 'app/api/login/route.ts' <<'FIXTURE_EOF'

import { checkPassword } from "@/lib/auth";
export async function POST(req: Request) {
  const body = await req.json();
  console.log("login attempt", JSON.stringify(body));
  const ok = await checkPassword(body.email, body.password);
  return Response.json({ ok });
}
FIXTURE_EOF
