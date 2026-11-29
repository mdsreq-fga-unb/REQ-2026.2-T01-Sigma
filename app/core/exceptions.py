from fastapi import Request
from fastapi.responses import JSONResponse


class EmailJaCadastradoError(Exception):
    def __init__(self, mensagem = "Este e-mail já está em uso por outro usuário."):
        self.mensagem = mensagem 
        super().__init__(self.mensagem)


class ErroNegocio(Exception):
    """Base dos erros de regra de negócio que viram resposta HTTP.

    Os services lançam estes erros sem conhecer o HTTP; `tratar_erro_negocio` (registrado em
    `app/main.py`) converte cada um no status e no `detail` corretos. Assim as rotas só
    recebem a requisição, chamam o service e devolvem a resposta.
    """

    status_code: int = 400
    mensagem: str = "Não foi possível concluir a operação."

    def __init__(self, mensagem: str | None = None):
        if mensagem is not None:
            self.mensagem = mensagem
        super().__init__(self.mensagem)

    @property
    def detalhe(self):
        """Conteúdo do campo `detail` da resposta."""
        return self.mensagem


class ErroNegocioWithCode(ErroNegocio):
    """Erro de negócio com código estável para a interface.

    O `detail` continua uma string legível (como nos outros erros); o código vai em `code` para
    o frontend distinguir exceções que compartilham o mesmo status HTTP – ex.: 409 de "matrícula
    inativa" (MATRICULA_INATIVA) e de "já está inativo" (STATUS_INVALIDO).
    """

    codigo: str = "DADOS_INVALIDOS"

    def __init__(self, mensagem: str | None = None, codigo: str | None = None):
        if codigo is not None:
            self.codigo = codigo
        super().__init__(mensagem)

    @property
    def detalhe(self):
        return {"code": self.codigo, "message": self.mensagem}


class MatriculaNaoEncontradaError(ErroNegocio):
    status_code = 404
    mensagem = "Matrícula não encontrada."


class AlunoNaoEncontradoError(ErroNegocio):
    status_code = 404
    mensagem = "Aluno não encontrado."


class EtapaNaoEncontradaError(ErroNegocio):
    status_code = 404
    mensagem = "Etapa não encontrada."


class MatriculaInativaError(ErroNegocio):
    """RN10 / FE03: matrícula/card inativo só pode ser consultado, nunca editado."""

    status_code = 409
    mensagem = "Matrícula inativa não pode ser editada."


class StatusAlunoInvalidoError(ErroNegocioWithCode):
    """O card já está no status pedido (inativar um card inativo ou reativar um ativo)."""

    status_code = 409
    mensagem = "Este card já está nesse status."
    codigo = "STATUS_INVALIDO"


class DadosInvalidosError(ErroNegocio):
    """Dados recusados por regra que só o service conhece (ex.: `id` de outro termo).

    `erros` segue o mesmo formato dos 422 de validação do FastAPI: lista de
    `{"type", "loc", "msg"}`, para o frontend tratar todos os 422 do mesmo jeito.
    """

    status_code = 422
    mensagem = "Dados inválidos."

    def __init__(self, erros: list[dict]):
        self.erros = erros
        super().__init__()

    @property
    def detalhe(self):
        return self.erros


class DuplicidadeError(ErroNegocio):
    """Dado que precisa ser único já pertence a outro registro (ex.: CPF de outro aluno)."""

    status_code = 409
    mensagem = "Já existe um registro com estes dados."


def _codigo_duplicidade(mensagem: str) -> str:
    texto = mensagem.lower()
    if "cpf" in texto:
        return "CPF_EM_USO"
    if "nis" in texto:
        return "NIS_EM_USO"
    if "matrícula" in texto or "matricula" in texto:
        return "MATRICULA_EM_USO"
    if "arquivo" in texto or "anexad" in texto:
        return "DOCUMENTO_JA_ANEXADO"
    if "já está" in texto or "já esta" in texto:
        return "STATUS_INVALIDO"
    return "DADOS_INVALIDOS"


class FalhaAoSalvarError(ErroNegocio):
    """Falha de banco ao gravar. Nada foi salvo (FE04)."""

    status_code = 503
    mensagem = "Não foi possível salvar. Tente novamente."


class ServidorIndisponivelError(ErroNegocio):
    """Falha de banco ao consultar."""

    status_code = 503
    mensagem = "Não foi possível conectar ao servidor. Tente novamente mais tarde."


class FalhaGeracaoPdfError(ErroNegocio):
    status_code = 500
    mensagem = "Não foi possível gerar o PDF. Tente novamente."


class DocumentoNaoEncontradoError(ErroNegocio):
    status_code = 404
    mensagem = "Documento não encontrado."


class FormatoArquivoInvalidoError(ErroNegocio):
    """RN05 / FE01: somente arquivos PDF válidos são aceitos."""

    status_code = 422
    mensagem = "formato de arquivo inválido"


class ArquivoMuitoGrandeError(ErroNegocio):
    status_code = 413
    mensagem = "O arquivo excede o tamanho máximo permitido."


class ArquivoIndisponivelError(ErroNegocio):
    """FE02: arquivo ausente ou inacessível no armazenamento (sem expor caminho interno)."""

    status_code = 503
    mensagem = "arquivo indisponível no momento, tente novamente"


class ErroComCodigo(ErroNegocio):
    """Erro cujo `detail` leva um código para o frontend: `{"code": ..., "message": ...}`.

    O frontend (`services/api.ts`) usa o código quando ele vem no `detail`, sem depender do
    status HTTP ou do texto da mensagem.
    """

    codigo: str = "DADOS_INVALIDOS"

    @property
    def detalhe(self):
        return {"code": self.codigo, "message": self.mensagem}


class SenhaAtualIncorretaError(ErroComCodigo):
    """Troca da própria senha: a senha atual não confere.

    Usa 400, e não 401: no frontend, um 401 encerra a sessão e volta para o login.
    """

    status_code = 400
    codigo = "CREDENCIAIS_INVALIDAS"
    mensagem = "Senha atual incorreta."


class NovaSenhaIgualAtualError(ErroComCodigo):
    status_code = 422
    codigo = "SENHA_IGUAL_ATUAL"
    mensagem = "A nova senha deve ser diferente da senha atual."


async def tratar_erro_negocio(request: Request, exc: ErroNegocio) -> JSONResponse:
    return JSONResponse(status_code=exc.status_code, content={"detail": exc.detalhe})

class TurmaNaoEncontradaError(ErroNegocio):
    status_code = 404
    mensagem = "Turma não encontrada."

class TurmaInativaError(ErroNegocio):
    status_code = 409
    mensagem = "Não é possível alocar o aluno em uma turma inativa."

class TurmaDeOutraEtapaError(ErroNegocio):
    status_code = 422
    mensagem = "A turma escolhida não pertence à etapa do aluno."


class AlunoJaAlocadoError(ErroNegocio):
    status_code = 409
    mensagem = "O campo 'transferir' precisa estar como true para prosseguir com essa ação"


class SenhaAtualIncorretaError(ErroNegocioWithCode):
    """UC02: a senha atual informada não confere com a senha do usuário autenticado."""

    status_code = 401
    mensagem = "Senha atual incorreta."
    codigo = "CREDENCIAIS_INVALIDAS"
