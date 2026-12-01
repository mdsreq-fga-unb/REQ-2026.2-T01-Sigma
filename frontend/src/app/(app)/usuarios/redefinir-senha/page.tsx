import type { Metadata } from "next";
import { RedefinirSenhaView } from "@/components/usuarios/RedefinirSenhaView";

export const metadata: Metadata = { title: "Redefinir Senha · SIGMA" };

export default function RedefinirSenhaPage() {
  return <RedefinirSenhaView />;
}
