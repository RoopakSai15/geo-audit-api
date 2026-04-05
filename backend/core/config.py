from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    scraper_timeout: int = 10
    scraper_user_agent: str = "Mozilla/5.0 (compatible; GEOAuditBot/1.0)"
    max_headings: int = 20
    max_images: int = 5
    max_body_text_chars: int = 4000


settings = Settings()
