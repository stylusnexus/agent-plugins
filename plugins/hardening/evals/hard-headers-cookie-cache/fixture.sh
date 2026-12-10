set -euo pipefail
mkdir -p "$(dirname 'package.json')"
cat > 'package.json' <<'FIXTURE_EOF'
{"name":"demo-app","private":true,"dependencies":{"next":"16.0.0","react":"19.0.0","@prisma/client":"6.0.0","next-auth":"5.0.0","stripe":"17.0.0","@anthropic-ai/sdk":"0.60.0"}}
FIXTURE_EOF
mkdir -p "$(dirname 'app/api/me/route.ts')"
cat > 'app/api/me/route.ts' <<'FIXTURE_EOF'
import { auth } from "@/auth";
export async function GET() {
  const session = await auth();
  if (!session?.user) return new Response("Unauthorized", { status: 401 });
  return Response.json({ email: session.user.email }, { headers: { "Cache-Control": "public, s-maxage=300" } });
}
FIXTURE_EOF
