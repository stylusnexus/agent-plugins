set -euo pipefail
mkdir -p "$(dirname 'package.json')"
cat > 'package.json' <<'FIXTURE_EOF'
{"name":"demo-app","private":true,"dependencies":{"next":"16.0.0","react":"19.0.0","@prisma/client":"6.0.0","next-auth":"5.0.0","stripe":"17.0.0","@anthropic-ai/sdk":"0.60.0"}}
FIXTURE_EOF
mkdir -p "$(dirname 'auth.ts')"
cat > 'auth.ts' <<'FIXTURE_EOF'
import NextAuth from "next-auth";
import GitHub from "next-auth/providers/github";
export const { auth, handlers } = NextAuth({ providers: [GitHub], session: { strategy: "jwt" } });
FIXTURE_EOF
