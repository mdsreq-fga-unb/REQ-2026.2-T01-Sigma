export type Perfil = "ADMINISTRADOR" | "USUARIO";

export interface Usuario {
  id: string;
  nome: string;
  email: string;
  perfil: Perfil;
  ativo: boolean;
  criadoEm: string; // ISO 8601
  criadoPor: string | null; // nome de quem criou a conta
}

export interface Credenciais {
  email: string;
  senha: string;
}

export interface RedefinirSenhaPayload {
  senhaAntiga: string;
  novaSenha: string;
  confirmarNovaSenha: string;
}

export interface NovoUsuarioPayload {
  nome: string;
  email: string;
  administrador: boolean;
  senha: string;
}

// UC04 – Card do aluno / UC08 FP01 – busca de alunos
/**
 * Status do aluno exibido na lista e no card (UC04 / RN06): PENDENTE enquanto houver
 * alguma ficha incompleta, ATIVO com todas completas e INATIVO quando inativado.
 */
export type StatusAluno = "PENDENTE" | "ATIVO" | "INATIVO";
export type Sexo = "MASCULINO" | "FEMININO";
export type CorRaca = "BRANCA" | "PRETA" | "PARDA" | "AMARELA" | "INDIGENA" | "NAO_DECLARADO";

export type StatusMatricula = "PENDENTE" | "ATIVA" | "INATIVA";

/** Datas trafegam como `AAAA-MM-DD`; a interface exibe dd/mm/aaaa. */
export interface DadosPessoaisAluno {
  nome: string;
  dataNascimento: string;
  sexo: Sexo | null;
  nis: string;
  rg: string; // campo "ID" do protótipo
  cpf: string; // só dígitos; opcional
  naturalidade: string;
  uf: string;
  nacionalidade: string;
  corRaca: CorRaca | null;
}

export interface DadosMatriculaAluno {
  etapaId: string | null; // "Ano de escolaridade / etapa"
  anoLetivo: string;
  dataMatricula: string;
}

export interface DadosAluno {
  nome: string;
  cpf: string;
  numeroMatricula: string;
  dataNascimento: string;
  nomeResponsavel: string;
  telefoneResponsavel: string;
  sexo: string;
  nis: string;
  identidade: string;
  naturalidade: string;
  ufNaturalidade: string;
  nacionalidade: string;
  corRaca: string;
}

export interface DocumentoCivil {
  rg: string;
  orgaoEmissor: string;
  ufEmissor: string;
  dataExpedicao: string;
  tipoCertidao: "NASCIMENTO" | "CASAMENTO";
  numeroTermo: string;
  folha: string;
  livro: string;
  dataEmissao: string;
  nomeCartorio: string;
  ufCartorio: string;
  documentoEstrangeiro: string;
}

export interface DadosFiliacao {
  nome: string;
  escolaridade: string;
  localTrabalho: string;
  telefoneTrabalho: string;
}

export interface RenovacaoMatricula {
  data: string;
  ano: string;
  responsavel: string;
}

// ---------------------------------------------------------------------------
// Backend UC04 (fichas/termos/requerimento) — contratos reais /matriculas/{id}
// ---------------------------------------------------------------------------

export interface BackendMembroFamiliar {
  id?: number | null;
  tipo: string | null;
  profissao: string | null;
  idade: number | null;
  estado_civil: string | null;
  escolaridade: string | null;
  renda_mensal: number | string | null;
}
export interface BackendSocioDadosPessoais { nome?: string | null; data_nasc?: string | null; sexo?: string | null; etapa?: string | null; ano_letivo?: number | null; nome_mae?: string | null; nome_pai?: string | null; }
export interface BackendSocioEndereco { logradouro: string | null; numero: string | null; bairro: string | null; cidade: string | null; uf_residencia: string | null; cep: string | null; }
export interface BackendSocioContato { telefone_contato?: string | null; celular?: string | null; email?: string | null; }
export interface BackendSocioMoradia { situacao: "PROPRIO" | "ALUGADO" | "FINANCIADO" | "CEDIDO" | "OCUPACAO_IRREGULAR" | null; cedido_por?: string | null; valor?: number | string | null; }
export interface BackendSocioTransporte { meio: "NENHUM_A_PE_BICICLETA" | "CARONA" | "TRANSPORTE_COLETIVO" | "CARRO_MOTO_PROPRIO" | null; }
export interface BackendSocioNucleoFamiliar { membros: BackendMembroFamiliar[]; observacoes?: string | null; }
export interface BackendSocioOutrasPropriedades { possui: boolean | null; relacao?: string | null; }
export interface BackendSocioDeclaracao { nome: string | null; local: string | null; data: string | null; }
export interface BackendSocioeconomica { dados_pessoais: BackendSocioDadosPessoais; endereco: BackendSocioEndereco; contato: BackendSocioContato; moradia: BackendSocioMoradia; transporte: BackendSocioTransporte; nucleo_familiar: BackendSocioNucleoFamiliar; outras_propriedades?: BackendSocioOutrasPropriedades | null; declaracao: BackendSocioDeclaracao; completa: boolean; }
export interface BackendSocioeconomicaPayload {
  endereco: BackendSocioEndereco;
  contato: BackendSocioContato;
  moradia: BackendSocioMoradia;
  transporte: BackendSocioTransporte;
  nucleo_familiar: BackendSocioNucleoFamiliar;
  outras_propriedades: BackendSocioOutrasPropriedades;
  declaracao: BackendSocioDeclaracao;
}

export interface BackendRequerimentoMatricula {
  dados_pessoais: {
    nome: string | null;
    data_nascimento: string | null;
    sexo: string | null;
    nis: string | null;
    cpf: string | null;
    naturalidade: string | null;
    uf: string | null;
    nacionalidade: string | null;
    raca: string | null;
  };
  matricula: {
    ano_letivo: number;
    data_matricula: string | null;
    ano_escolaridade: string | null;
    turma: string | null;
  };
  documentacao_civil: {
    rg: string | null;
    orgao_emissor: string | null;
    uf_rg: string | null;
    data_expedicao: string | null;
    tipo_certidao: string | null;
    num_termo: string | null;
    folha: string | null;
    livro: string | null;
    data_emissao_certidao: string | null;
    nome_cartorio: string | null;
    uf_cartorio: string | null;
    documento_estrangeiro: string | null;
  };
  filiacao: {
    pai: BackendFiliacaoRequerimento;
    mae: BackendFiliacaoRequerimento;
  };
  endereco_contato: {
    logradouro: string | null;
    numero: string | null;
    bairro: string | null;
    cidade: string | null;
    uf: string | null;
    cep: string | null;
    telefone: string | null;
  };
  saude: {
    problemas: string[];
    observacao_problemas: string | null;
    acompanhamentos: string[];
    observacao_acompanhamentos: string | null;
  };
  termo_compromisso: {
    nome_responsavel: string | null;
    documentos_entregues: string[];
  };
  transferencia: {
    data_pedido: string | null;
    data_entrega: string | null;
    nome_responsavel: string | null;
  };
  completa: boolean;
  created_at: string | null;
  updated_at: string | null;
}
export interface BackendFiliacaoRequerimento {
  nome: string | null;
  escolaridade: string | null;
  local_trabalho: string | null;
  telefone_trabalho: string | null;
}
export type BackendRequerimentoPayload = Omit<
  BackendRequerimentoMatricula,
  "completa" | "created_at" | "updated_at" | "matricula"
> & {
  matricula: {
    ano_letivo: number | null;
    data_matricula: string | null;
  };
};
export interface BackendResponsavelTermoImagem { nome: string | null; nacionalidade: string | null; estado_civil: string | null; rg: string | null; cpf: string | null; residente_em: string; }
export interface BackendAutorizacaoImagem { autoriza: boolean | null; local: string | null; data: string | null; }
export interface BackendTermoImagem { responsavel: BackendResponsavelTermoImagem; autorizacao: BackendAutorizacaoImagem; completa: boolean; }
export interface BackendSaidaTermo { forma_saida: "RESPONSAVEIS" | "TRANSPORTE_ESCOLAR" | "OUTROS" | null; descricao_outros?: string | null; }
export interface BackendPessoaAutorizadaTermo { id?: number | null; nome: string; parentesco: string; }
export interface BackendTermoSaida { responsavel: { nome?: string | null }; periodo?: string | null; saida: BackendSaidaTermo; pessoas_autorizadas: BackendPessoaAutorizadaTermo[]; local: string; data?: string | null; completa: boolean; }
export interface BackendTermoCompromisso { nome_responsavel?: string | null; cpf_responsavel?: string | null; modalidade?: string | null; regime?: string | null; assinatura: boolean; data_assinatura?: string | null; completa: boolean; }
export interface BackendTextoTermoUsoImagem { titulo: string; texto: string; }
export interface FichaRequerimento {
  anoEscolaridade: string;
  anoLetivo: string;
  dataMatricula: string;
  documentacaoCivil: DocumentoCivil;
  filiacao: {
    pai: DadosFiliacao;
    mae: DadosFiliacao;
  };
  endereco: string;
  telefone: string;
  saude: {
    problemas: string[];
    observacoesProblemas: string;
    acompanhamentos: string[];
    observacoesAcompanhamento: string;
  };
  compromissoDocumentos: {
    responsavel: string;
    documentosEntregues: string[];
  };
  renovacoes: RenovacaoMatricula[];
  transferencia: {
    dataPedido: string;
    dataEntrega: string;
    responsavel: string;
  };
}

export interface MembroFamiliar {
  componente: string;
  profissao: string;
  idade: string;
  estadoCivil: string;
  escolaridade: string;
  rendaMensal: string;
}

export interface FichaSocioeconomica {
  endereco: {
    logradouro: string;
    numero: string;
    bairro: string;
    cidade: string;
    estado: string;
    cep: string;
    telefone: string;
    celular: string;
    email: string;
  };
  moradia: {
    tipo: string;
    valorMensal: string;
    cedidoPor: string;
  };
  transporte: string;
  nucleoFamiliar: MembroFamiliar[];
  observacoes: string;
  outrasPropriedades: {
    possui: boolean;
    descricao: string;
  };
  declaracao: {
    responsavel: string;
    local: string;
    data: string;
  };
}

export interface FichasMatricula {
  socioeconomica: FichaSocioeconomica;
  imagem: {
    autorizada: boolean | null;
    responsavel: string;
  };
  saida: {
    autorizadaSemResponsavel: boolean | null;
    responsavel: string;
    pessoasAutorizadas: string;
  };
  compromisso: {
    aceito: boolean;
    responsavel: string;
  };
  requerimento: FichaRequerimento;
}

export interface Matricula {
  id: string;
  aluno: DadosAluno;
  fichas: FichasMatricula;
  status: StatusMatricula;
  criadaEm: string;
  atualizadaEm: string;
}

export interface NovaMatriculaPayload {
  aluno: DadosAluno;
  fichas: FichasMatricula;
}

/** RF08 – cria o card; fichas e termos são preenchidos depois, dentro do card. */
export interface NovoAlunoPayload {
  aluno: DadosPessoaisAluno;
  matricula: DadosMatriculaAluno;
  responsavel: {
    nome: string;
    parentesco: string;
    cpf: string;
    telefone: string;
  };
}

/** Resposta consolidada de GET/POST /alunos. */
export interface AlunoVisaoGeralResponse {
  id_aluno: number;
  id_matricula: number;
  nome: string;
  data_nasc: string;
  /** Dados pessoais do cadastro (`Sexo`/`Raca` chegam com o nome do enum). */
  sexo?: string | null;
  nis?: string | null;
  cpf?: string | null;
  naturalidade?: string | null;
  uf?: string | null;
  nacionalidade?: string | null;
  raca?: string | null;
  status: StatusAluno;
  etapa: { id: number; nome: string } | null;
  turma: { id: number; nome: string; turno?: string | null; status: string } | null;
  ano_letivo: number;
  data_matricula: string;
  fichas: {
    requerimento: { completa: boolean };
    socioeconomica: { completa: boolean };
    termo_imagem: { completa: boolean };
    termo_saida: { completa: boolean };
    termo_compromisso: { completa: boolean };
  };
  resumo: {
    responsavel: { nome: string; parentesco: string; telefone?: string | null; cpf?: string | null };
    telefone?: string | null;
    endereco?: string | null;
    turma_etapa: { etapa?: string | null; turma?: string | null };
  };
  documentos: { itens: { tipo: string; nome: string; entregue: boolean }[]; entregues: number; total: number };
  ultima_edicao: { data: string; autor: string } | null;
}

export type FichaAluno = "requerimento" | "socioeconomica" | "usoImagem" | "saida" | "compromisso";
export type SituacaoFicha = "PREENCHIDA" | "PENDENTE";
export type SituacaoDocumento = "ENTREGUE" | "PENDENTE";

export interface ResponsavelLegal {
  nome: string;
  nacionalidade: string;
  estadoCivil: string; // texto livre
  rg: string;
  cpf: string;
  endereco: string; // "Residente em"
}

export interface TermoUsoImagem {
  responsavel: ResponsavelLegal;
  autoriza: boolean | null;
  local: string;
  data: string;
}

export type FormaSaida = "RESPONSAVEIS" | "TRANSPORTE_ESCOLAR" | "OUTROS";

export interface PessoaAutorizada {
  id?: string;
  nome: string;
  parentesco: string;
}

export interface TermoSaida {
  nomeResponsavel: string;
  formaSaida: FormaSaida | null;
  pessoasAutorizadas: PessoaAutorizada[];
  local: string;
  data: string;
  /** Período informado no termo (ex.: turno/regime), quando disponível. */
  periodo?: string;
  /** Descrição quando a forma de saída for OUTROS. */
  descricaoOutros?: string;
}

export interface TermoCompromisso {
  nomeResponsavel: string;
  cpfResponsavel: string;
  modalidade: string;
  regime: string;
  ciente: boolean; // "O responsável leu e assinou o termo"
  dataAssinatura: string;
}

/** Termos preenchidos no card. `null` = termo pendente. */
export interface TermosAluno {
  usoImagem: TermoUsoImagem | null;
  saida: TermoSaida | null;
  compromisso: TermoCompromisso | null;
}

export type TermoAluno = keyof TermosAluno;

export interface ReferenciaNome {
  id: string;
  nome: string;
}

export interface AlunoCard {
  id: string;
  idMatricula: string;
  aluno: DadosPessoaisAluno;
  matricula: { anoLetivo: string; dataMatricula: string };
  etapa: ReferenciaNome | null;
  turma: ReferenciaNome | null;
  status: StatusAluno;
  fichas: Record<FichaAluno, SituacaoFicha>;
  termos: TermosAluno;
  /** Dados do Requerimento de matrícula (ficha ainda não implementada). Vazio = não informado. */
  resumo: { responsavel: string; parentesco: string; telefone: string; endereco: string };
  /**
   * UC05 – situação dos documentos exigidos (`DOCUMENTOS_EXIGIDOS`), calculada a partir dos
   * anexos reais: "ENTREGUE" quando há um PDF anexado daquele tipo. Mesma fonte da aba Documentos.
   */
  documentos: ResumoDocumento[];
  ultimaEdicao: { data: string; autor: string } | null; // RF17
}

// UC05 – Gerenciar Documentos Digitais (RF14, RF15, RF16)

/**
 * Tipos de documento anexável. Os cinco primeiros espelham `TipoDocumento` do backend
 * (`app/models/documento.py`); os de fichas assinadas ainda precisam entrar no enum do backend.
 */
export type TipoDocumento =
  | "CERTIDAO_NASCIMENTO"
  | "COMPROVANTE_RESIDENCIA"
  | "FOTO_3X4"
  | "CARTAO_VACINA"
  | "HISTORICO_ESCOLAR"
  | "REQUERIMENTO_ASSINADO"
  | "SOCIOECONOMICA_ASSINADA"
  | "USO_IMAGEM_ASSINADO"
  | "SAIDA_ASSINADO"
  | "COMPROMISSO_ASSINADO";

export interface ResumoDocumento {
  tipo: TipoDocumento;
  nome: string; // rótulo do tipo (ex.: "Certidão de nascimento")
  situacao: SituacaoDocumento;
}

/** PDF anexado ao card. Há no máximo um arquivo por tipo (RF15: substituir troca o arquivo). */
export interface DocumentoAnexado {
  id: string;
  tipo: TipoDocumento;
  nomeArquivo: string; // nome original do arquivo enviado
  anexadoEm: string; // ISO 8601
}

/** Resposta de `GET /alunos/{id}/documentos` (e das operações de anexar/substituir). */
export interface DocumentosAluno {
  itens: DocumentoAnexado[];
  /**
   * Data do aceite do termo de compromisso (AAAA-MM-DD), base do prazo de 30 dias para a
   * entrega dos documentos exigidos. `null` = termo ainda não assinado.
   */
  dataAceiteCompromisso: string | null;
}

/** Linha da lista de alunos (UC08 FP01). */
export interface AlunoResumo {
  id: string;
  nome: string;
  dataNascimento: string;
  turma: ReferenciaNome | null;
  etapa: ReferenciaNome | null;
  status: StatusAluno;
  fichas: Record<FichaAluno, SituacaoFicha>;
}

export interface FiltroAlunos {
  busca?: string;
  status?: StatusAluno;
  turmaId?: string;
  pagina?: number;
  tamanhoPagina?: number;
}

export interface ListaAlunos {
  itens: AlunoResumo[];
  total: number; // resultados do filtro
  totalCadastrados: number; // todos os cards
  pagina: number;
  tamanhoPagina: number;
}

/** Item de `GET /alunos?busca=` (RF21). */
export interface BackendAlunoBuscaItem {
  id_aluno: number;
  nome: string;
  data_nasc: string;
  turma: { id: number; nome: string; turno?: string | null; status: string } | null;
  etapa: { id: number; nome: string } | null;
  status: StatusAluno;
}

/** Resposta de `GET /alunos` (paginada, `tamanho` em vez de `tamanhoPagina`). */
export interface BackendAlunosBuscaResponse {
  itens: BackendAlunoBuscaItem[];
  total: number;
  totalCadastrados: number;
  pagina: number;
  tamanho: number;
}

// UC04 – Histórico de edições do card (RF17)

/** Onde a alteração foi feita: no próprio card ou em uma das fichas/termos. */
export type FichaHistorico =
  | "CARD"
  | "REQUERIMENTO"
  | "SOCIOECONOMICA"
  | "USO_IMAGEM"
  | "SAIDA"
  | "COMPROMISSO"
  | "DOCUMENTOS";

export type PeriodoHistorico = "7_DIAS" | "30_DIAS" | "90_DIAS" | "TODO";

/**
 * Uma linha do histórico = um campo alterado. Um salvamento que muda três campos gera
 * três registros com a mesma data/hora e usuário.
 */
export interface RegistroHistorico {
  id: string;
  dataHora: string; // ISO 8601
  usuario: string; // nome de quem fez a alteração
  ficha: FichaHistorico;
  campo: string; // nome legível do campo (ex.: "Telefone")
  /** `null` = vazio. Sempre `null` em campos sensíveis: o backend não grava esses valores. */
  valorAnterior: string | null;
  valorNovo: string | null;
  /** CPF, RG, NIS, saúde, renda, raça e documentos civis: a tela mostra só "Valor alterado". */
  sensivel: boolean;
}

export interface FiltroHistorico {
  ficha?: FichaHistorico;
  usuario?: string;
  periodo?: PeriodoHistorico;
  pagina?: number;
  tamanhoPagina?: number;
}

export interface AutorHistorico {
  id: string;
  nome: string;
}

export interface ListaHistorico {
  itens: RegistroHistorico[]; // mais recente primeiro
  total: number; // resultados do filtro
  pagina: number;
  tamanhoPagina: number;
  /** Quem já alterou este aluno (todo o histórico, sem filtros): opções do filtro "Usuário". */
  usuarios: AutorHistorico[];
}

export interface BackendHistoricoItem {
  data_hora: string;
  usuario_id: number;
  usuario_nome: string;
  ficha: string;
  campo: string;
  valor_anterior: string | null;
  valor_novo: string | null;
  sensivel: boolean;
}

export interface BackendHistoricoResponse {
  items: BackendHistoricoItem[];
  total: number;
  page: number;
  page_size: number;
  total_pages: number;
  usuarios: { id: number; nome: string }[];
}

// UC06 / UC08 – Estrutura escolar (turmas e etapas)
export type StatusEstrutura = "ATIVO" | "INATIVO";

export interface EtapaResumo {
  id: string;
  nome: string;
}

export interface Etapa {
  id: string;
  nome: string;
  quantidadeTurmas: number; // turmas vinculadas, ativas e inativas (RN12)
  status: StatusEstrutura;
}

export interface Turma {
  id: string;
  nome: string;
  etapa: EtapaResumo;
  quantidadeAlunos: number;
  status: StatusEstrutura;
}

/** Parâmetros de busca (RF22). Sem `status` = todos. */
export interface FiltroEstrutura {
  busca?: string;
  status?: StatusEstrutura;
}

export interface NovaEtapaPayload {
  nome: string;
}

export interface NovaTurmaPayload {
  nome: string;
  etapaId: string;
}

/**
 * Códigos de erro do contrato com o backend. A API responde no formato do FastAPI:
 * `{ "detail": { "code": "<CODIGO>", "message": "..." } }`.
 */
export type ApiErrorCode =
  | "CREDENCIAIS_INVALIDAS" // UC01 FE01
  | "CONTA_BLOQUEADA" // UC01 FE04 (RN16)
  | "CONTA_INATIVA" // UC01 FE05 (RN18)
  | "NAO_AUTENTICADO" // UC01 FE02
  | "SEM_PERMISSAO" // UC02 – ação restrita a administradores
  | "EMAIL_EM_USO" // UC02 FE01 (RN19)
  | "SENHA_FORA_PADRAO" // UC02 FE04 (RN20)
  | "CPF_EM_USO" // UC04 FE02 (RN07)
  | "NIS_EM_USO" // UC04 FE02 (RN07)
  | "MATRICULA_EM_USO" // UC04 – matrícula já usada para outro cadastro
  | "MATRICULA_INATIVA" // UC04 FE03 (RN10)
  | "FICHAS_INCOMPLETAS" // UC04 FE01 (RN06)
  | "TURMA_INATIVA" // UC04 – vincular à turma (RN11)
  | "ETAPA_NOME_EM_USO" // UC06 FE02 (RN13)
  | "TURMA_NOME_EM_USO" // UC06 FE03 (RN14)
  | "ETAPA_INATIVA" // UC06 FE05 (RN11)
  | "STATUS_INVALIDO" // UC06 – turma já está no status pedido
  | "FORMATO_INVALIDO" // UC05 FE01 (RN05) – arquivo que não é PDF
  | "ARQUIVO_MUITO_GRANDE" // UC05 – arquivo acima do limite do servidor
  | "DOCUMENTO_JA_ANEXADO" // UC05 – já existe arquivo deste tipo (usar "Substituir")
  | "DADOS_INVALIDOS"
  | "NAO_ENCONTRADO"
  | "FALHA_CONEXAO" // UC01 FE03 / UC02 FE03 (gerado no cliente)
  | "ERRO_DESCONHECIDO";

export interface ApiError {
  status: number | null;
  code: ApiErrorCode;
  message?: string;
  /** Campos específicos quando a validação atinge um campo conhecido. */
  campos?: Record<string, string>;
  /** Detalhe bruto do backend (ex.: 422 com lista Pydantic/string). */
  detail?: unknown;
}
