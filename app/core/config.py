from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "SIGMA"
    app_env: str = "development"
    debug: bool = False

    database_url: str = "postgresql+psycopg://postgres:postgres@localhost:5432/sigma"

    # Configurações de Autenticação JWT (UC01 / RF06 / RN17)
    jwt_secret_key: str
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 30

    # Header HTTP retornado em requisições autenticadas para renovação de sessão por inatividade
    renewed_token_header_name: str = "X-Renewed-Token"

    # Regras de Bloqueio (RN16)
    max_login_failed_attempts: int = 5
    lockout_duration_minutes: int = 15

    # Local fixo impresso no Termo de autorização de saída (UC04). Não é gravado no banco
    # nem aceito pela API: vem sempre daqui.
    local_termo_saida: str = "Águas Lindas de Goiás"

    # Armazenamento local de documentos digitais (UC05)
    upload_dir: str = "uploads"
    max_upload_size_mb: int = 10

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
