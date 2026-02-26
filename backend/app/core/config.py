from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "ContentForge API"
    api_v1_prefix: str = "/api/v1"
    database_url: str = "sqlite:///./contentforge.db"
    export_root_dir: str = "./runtime"

    model_config = SettingsConfigDict(env_prefix="CONTENTFORGE_", env_file=".env", extra="ignore")


settings = Settings()
