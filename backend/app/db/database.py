# ═══════════════════════════════════════════════════════════════
# FOMS - إعداد قاعدة البيانات
# Database Configuration
# ═══════════════════════════════════════════════════════════════

from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase
from app.core.config import settings


# ═══════════════════════════════════════════════════════════════
# محرك قاعدة البيانات
# Database Engine
# ═══════════════════════════════════════════════════════════════

engine = create_async_engine(
    settings.DATABASE_URL,
    echo=settings.DEBUG,
    future=True,
)

# ═══════════════════════════════════════════════════════════════
# مصنع الجلسات
# Session Factory
# ═══════════════════════════════════════════════════════════════

async_session_maker = async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False,
)


# ═══════════════════════════════════════════════════════════════
# القاعدة الأساسية للنماذج
# Base Model Class
# ═══════════════════════════════════════════════════════════════

class Base(DeclarativeBase):
    """القاعدة الأساسية لجميع النماذج
    Base class for all database models"""
    pass


# ═══════════════════════════════════════════════════════════════
# دوال مساعدة
# Helper Functions
# ═══════════════════════════════════════════════════════════════

async def get_db() -> AsyncSession:
    """الحصول على جلسة قاعدة البيانات
    Get database session (dependency injection)"""
    async with async_session_maker() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()


async def init_db():
    """تهيئة قاعدة البيانات (إنشاء الجداول)
    Initialize database (create tables)"""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


async def drop_db():
    """حذف جميع الجداول
    Drop all tables"""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)