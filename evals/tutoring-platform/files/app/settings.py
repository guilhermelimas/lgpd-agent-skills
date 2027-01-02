from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_url: str
    transcription_url: str
    moderation_url: str
    mail_url: str


settings = Settings()
