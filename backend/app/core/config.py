# ═══════════════════════════════════════════════════════════════
# FOMS - إعدادات التطبيق
# Application Settings
# ═══════════════════════════════════════════════════════════════
#这小子：Pydantic Settings Configuration

import os
from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    """إعدادات التطبيق الرئيسية
    Main Application Settings"""
    
    # التطبيق / Application
    APP_NAME: str = "FOMS API"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True
    
    # قاعدة البيانات / Database
    # التطوير: SQLite | للإنتاج: PostgreSQL
    DATABASE_URL: str = "sqlite+aiosqlite:///C:/Users/USER/Desktop/flutsassplast/backend/foms.db"
    
    # الأمان / Security
    SECRET_KEY: str = "dev-secret-key-change-in-production-please"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440  # 24 hours / يوم كامل
    
    # CORS - مسموح من جميع المصادر المحلية
    ALLOWED_ORIGINS: str = "http://localhost:3000,http://localhost:5173,http://localhost:8000,http://127.0.0.1:3000,http://127.0.0.1:5173,http://127.0.0.1:8000"

    class Config:
        env_file = ".env"
        case_sensitive = True


@lru_cache()
def get_settings() -> Settings:
    """الحصول على الإعدادات (cached)
    Get Settings (cached singleton)"""
    return Settings()


# التصدير العام / Public Export
settings = get_settings()