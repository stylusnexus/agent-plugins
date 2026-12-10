set -euo pipefail
mkdir -p "$(dirname 'package.json')"
cat > 'package.json' <<'FIXTURE_EOF'
{"name":"demo-app","private":true,"dependencies":{"next":"16.0.0","react":"19.0.0","@prisma/client":"6.0.0","next-auth":"5.0.0","stripe":"17.0.0","@anthropic-ai/sdk":"0.60.0"}}
FIXTURE_EOF
mkdir -p "$(dirname 'app/admin/page.tsx')"
cat > 'app/admin/page.tsx' <<'FIXTURE_EOF'
import { auth } from "@/auth";
import { redirect } from "next/navigation";
import { removeUser } from "./actions";
export default async function Page() {
  const session = await auth();
  if (session?.user.role !== "admin") redirect("/");
  return <form action={removeUser}><input name="id" /><button>Remove</button></form>;
}
FIXTURE_EOF
mkdir -p "$(dirname 'app/admin/actions.ts')"
cat > 'app/admin/actions.ts' <<'FIXTURE_EOF'
"use server";
import { prisma } from "@/lib/prisma";
export async function removeUser(data: FormData) {
  await prisma.user.delete({ where: { id: String(data.get("id")) } });
}
FIXTURE_EOF
