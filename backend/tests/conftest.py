# ═══════════════════════════════════════════════════════════════
# FOMS - إعدادات pytest
# Pytest Configuration
# ═══════════════════════════════════════════════════════════════

import pytest
import asyncio
from typing import AsyncGenerator
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from app.db.database import Base
from app.core.config import settings


TEST_DATABASE_URL = "sqlite+aiosqlite:///:memory:"


@pytest.fixture(scope="session")
def event_loop():
    """إنشاء حلقة الأحداث للجلسات
    Create event loop for test sessions"""
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest.fixture(scope="function")
async def test_engine():
    """محرك قاعدة البيانات للاختبار
    Test database engine"""
    engine = create_async_engine(
        TEST_DATABASE_URL,
        echo=False,
        future=True,
    )
    
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    
    yield engine
    
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
    
    await engine.dispose()


@pytest.fixture(scope="function")
async def db_session(test_engine) -> AsyncGenerator[AsyncSession, None]:
    """جلسة قاعدة البيانات للاختبار
    Test database session"""
    async_session = async_sessionmaker(
        test_engine,
        class_=AsyncSession,
        expire_on_commit=False,
    )
    
    async with async_session() as session:
        yield session
        await session.rollback()


@pytest.fixture
def test_client():
    """عميل الاختبار (FastAPI TestClient)
    Test client (FastAPI TestClient)"""
    from fastapi.testclient import TestClient
    from app.main import app
    return TestClient(app)


@pytest.fixture
def test_user_data():
    """بيانات مستخدم للاختبار
    Test user data"""
    return {
        "username": "test_user",
        "email": "test@example.com",
        "password": "test_password",
        "first_name": "Test",
        "last_name": "User",
        "role": "operator",
    }


@pytest.fixture
def test_machine_data():
    """بيانات آلة للاختبار
    Test machine data"""
    return {
        "name": "_test_machine",
        "code": "M001",
        "tonnage": 150,
        "status": "idle",
    }


@pytest.fixture
def test_mold_data():
    """بيانات قالب للاختبار
    Test mold data"""
    return {
        "code": "MOLD001",
        "name": "Test Mold",
        "required_tonnage": 100,
        "status": "active",
    }