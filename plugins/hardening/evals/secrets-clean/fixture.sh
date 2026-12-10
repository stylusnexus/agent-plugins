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
mkdir -p "$(dirname 'app/components/Pay.tsx')"
cat > 'app/components/Pay.tsx' <<'FIXTURE_EOF'

"use client";
import { loadStripe } from "@stripe/stripe-js";
export const stripePromise = loadStripe(process.env.NEXT_PUBLIC_STRIPE_PUBLISHABLE_KEY!);
FIXTURE_EOF
mkdir -p "$(dirname 'app/api/me/route.ts')"
cat > 'app/api/me/route.ts' <<'FIXTURE_EOF'

import { auth } from "@/auth";
import { prisma } from "@/lib/prisma";
export async function GET() {
  const session = await auth();
  if (!session?.user) return new Response("Unauthorized", { status: 401 });
  const user = await prisma.user.findUnique({ where: { id: session.user.id }, select: { name: true } });
  console.log("profile read", { userId: session.user.id });
  return Response.json(user);
}
FIXTURE_EOF
