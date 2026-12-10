set -euo pipefail
mkdir -p "$(dirname 'package.json')"
cat > 'package.json' <<'FIXTURE_EOF'
{"name":"demo-app","private":true,"dependencies":{"next":"16.0.0","react":"19.0.0","@prisma/client":"6.0.0","next-auth":"5.0.0","stripe":"17.0.0","@anthropic-ai/sdk":"0.60.0"}}
FIXTURE_EOF
mkdir -p "$(dirname 'next.config.mjs')"
cat > 'next.config.mjs' <<'FIXTURE_EOF'

const headers = [
  { key: "Strict-Transport-Security", value: "max-age=3600" },
  { key: "Content-Security-Policy", value: "default-src 'self'; script-src 'self' 'unsafe-inline' https:; connect-src 'self'; img-src 'self'; frame-ancestors 'none'; base-uri 'self'; form-action 'self'" },
  { key: "X-Frame-Options", value: "DENY" },
  { key: "X-Content-Type-Options", value: "nosniff" },
  { key: "Referrer-Policy", value: "strict-origin-when-cross-origin" },
  { key: "Permissions-Policy", value: "camera=(), microphone=(), geolocation=()" },
];
export default {
  poweredByHeader: false,
  async headers() { return [{ source: "/:path*", headers }]; },
};
FIXTURE_EOF
