"use client";

import { useRef, useState, type FormEvent } from "react";
import { useRouter } from "next/navigation";
import { PageHeader } from "@/components/layout/PageHeader";
import { Alert } from "@/components/ui/Alert";
import { Button } from "@/components/ui/Button";
import { TextField } from "@/components/ui/TextField";
import { useToast } from "@/components/ui/Toast";
import { MSG } from "@/lib/mensagens";
import { senhaNoPadrao } from "@/lib/validacao";
import { isApiError } from "@/services/api";
import { redefinirSenha } from "@/services/usuarios.service";
import styles from "./RedefinirSenhaView.module.css";

type Campo = "senhaAtual" | "novaSenha" | "confirmarSenha";
type Erros = Partial<Record<Campo, string>>;

const ORDEM_CAMPOS: Campo[] = ["senhaAtual", "novaSenha", "confirmarSenha"];

export function RedefinirSenhaView() {
  const router = useRouter();
  const toast = useToast();

  const [senhaAtual, setSenhaAtual] = useState("");
  const [novaSenha, setNovaSenha] = useState("");
  const [confirmarSenha, setConfirmarSenha] = useState("");
  const [erros, setErros] = useState<Erros>({});
  const [erroGeral, setErroGeral] = useState<string | null>(null);
  const [enviando, setEnviando] = useState(false);

  const refs = {
    senhaAtual: useRef<HTMLInputElement>(null),
    novaSenha: useRef<HTMLInputElement>(null),
    confirmarSenha: useRef<HTMLInputElement>(null),
  };

  function validar(): Erros {
    const novos: Erros = {};
    if (!senhaAtual) novos.senhaAtual = "Informe a senha atual.";
    if (!novaSenha) novos.novaSenha = "Informe a nova senha.";
    else if (!senhaNoPadrao(novaSenha)) novos.novaSenha = MSG.senhaForaPadrao;
    if (!confirmarSenha) novos.confirmarSenha = "Confirme a nova senha.";
    else if (novaSenha && confirmarSenha !== novaSenha) novos.confirmarSenha = MSG.senhasNaoCoincidem;
    return novos;
  }

  function focarPrimeiroErro(e: Erros) {
    const campo = ORDEM_CAMPOS.find((c) => e[c]);
    if (campo) refs[campo].current?.focus();
  }

  function limparErro(campo: Campo) {
    setErros((atuais) => {
      const novos = { ...atuais };
      delete novos[campo];
      if (campo === "novaSenha") delete novos.confirmarSenha;
      return novos;
    });
    setErroGeral(null);
  }

  async function onSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (enviando) return;

    setErroGeral(null);
    const novosErros = validar();
    setErros(novosErros);
    if (Object.keys(novosErros).length > 0) {
      focarPrimeiroErro(novosErros);
      return;
    }

    setEnviando(true);
    try {
      await redefinirSenha({ senha_atual: senhaAtual, nova_senha: novaSenha });
      setSenhaAtual("");
      setNovaSenha("");
      setConfirmarSenha("");
      toast("Senha redefinida com sucesso");
    } catch (error) {
      if (isApiError(error)) {
        const code = error.code;
        if (code === "CREDENCIAIS_INVALIDAS") {
          const e: Erros = { senhaAtual: "Senha atual incorreta." };
          setErros(e);
          focarPrimeiroErro(e);
        } else if (code === "SENHA_FORA_PADRAO") {
          const e: Erros = { novaSenha: MSG.senhaForaPadrao };
          setErros(e);
          focarPrimeiroErro(e);
        } else if (code === "FALHA_CONEXAO") {
          setErroGeral(MSG.falhaConexao);
        } else {
          setErroGeral(error.message ?? MSG.erroInesperado);
        }
      } else {
        setErroGeral(MSG.erroInesperado);
      }
    } finally {
      setEnviando(false);
    }
  }

  return (
    <>
      <PageHeader
        title="Redefinir Senha"
        subtitle="Atualize suas credenciais para manter sua conta protegida."
        action={
          <Button variant="secondary" onClick={() => router.push("/usuarios")}>
            ← Voltar aos usuários
          </Button>
        }
      />

      <section className={styles.container} aria-labelledby="redefinir-senha-titulo">
        <div className={styles.intro}>
          <div className={styles.icon} aria-hidden="true">
            <svg viewBox="0 0 24 24" fill="none">
              <rect x="4" y="10" width="16" height="11" rx="2" />
              <path d="M8 10V7a4 4 0 0 1 8 0v3M12 14v3" />
            </svg>
          </div>
          <div>
            <h2 id="redefinir-senha-titulo" className={styles.title}>
              Alterar senha de acesso
            </h2>
            <p className={styles.description}>
              Informe sua senha atual e escolha uma nova senha para proteger sua conta.
            </p>
          </div>
        </div>

        <form className={styles.form} onSubmit={onSubmit} noValidate>
          <TextField
            ref={refs.senhaAtual}
            label="Senha atual"
            required
            type="password"
            name="senhaAtual"
            autoComplete="current-password"
            value={senhaAtual}
            onChange={(e) => {
              setSenhaAtual(e.target.value);
              limparErro("senhaAtual");
            }}
            error={erros.senhaAtual}
            disabled={enviando}
          />
          <TextField
            ref={refs.novaSenha}
            label="Nova senha"
            required
            type="password"
            name="novaSenha"
            autoComplete="new-password"
            value={novaSenha}
            onChange={(e) => {
              setNovaSenha(e.target.value);
              limparErro("novaSenha");
            }}
            error={erros.novaSenha}
            hint={MSG.senhaForaPadrao}
            disabled={enviando}
          />
          <TextField
            ref={refs.confirmarSenha}
            label="Confirmar nova senha"
            required
            type="password"
            name="confirmarSenha"
            autoComplete="new-password"
            value={confirmarSenha}
            onChange={(e) => {
              setConfirmarSenha(e.target.value);
              limparErro("confirmarSenha");
            }}
            error={erros.confirmarSenha}
            disabled={enviando}
          />

          {erroGeral && <Alert>{erroGeral}</Alert>}

          <div className={styles.actions}>
            <Button type="submit" loading={enviando} fullWidth>
              {enviando ? "Salvando..." : "Salvar nova senha"}
            </Button>
          </div>
        </form>
      </section>
    </>
  );
}
