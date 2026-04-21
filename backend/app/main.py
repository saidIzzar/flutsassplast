# ═══════════════════════════════════════════════════════════════
# FOMS - تطبيق FastAPI الرئيسي
# Main FastAPI Application
# ═══════════════════════════════════════════════════════════════

from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from contextlib import asynccontextmanager
from app.core.config import settings
from app.db.database import init_db, get_db
from app.api.routes import auth, machines, molds, production, storage
from app.models.machine import Machine
from app.models.mold import Mold
from app.models.production import Production


@asynccontextmanager
async def lifespan(app: FastAPI):
    """بدء وإيقاف التطبيق
    Application lifespan"""
    await init_db()
    yield


# ═══════════════════════════════════════════════════════════════
# تطبيق FastAPI
# FastAPI Application
# ═══════════════════════════════════════════════════════════════

app = FastAPI(
    title="FOMS API - نظام إدارة عمليات المصنع",
    description="Factory Operations Management System API",
    version=settings.APP_VERSION,
    lifespan=lifespan,
)

# CORS - Allow all origins for development
# Note: For production, restrict this to your frontend domain
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ═══════════════════════════════════════════════════════════════
# تضمين المسارات
# Include Routes
# ═══════════════════════════════════════════════════════════════

app.include_router(auth.router, prefix="/api/v1")
app.include_router(machines.router, prefix="/api/v1")
app.include_router(molds.router, prefix="/api/v1")
app.include_router(production.router, prefix="/api/v1")
app.include_router(storage.router, prefix="/api/v1")


# ═══════════════════════════════════════════════════════════════
# نقاط النهاية
# Endpoints
# ═══════════════════════════════════════════════════════════════

@app.get("/")
async def root():
    """الجذر
    Root"""
    return {
        "name": "FOMS API",
        "version": settings.APP_VERSION,
        "message": "نظام إدارة عمليات المصنع"
    }


@app.get("/health")
async def health():
    """فحص الصحة
    Health check"""
    return {"status": "ok"}


@app.get("/api/v1/dashboard/stats")
async def dashboard_stats(db: AsyncSession = Depends(get_db)):
    """إحصائيات لوحة التحكم
    Dashboard statistics"""
    # Machines
    machine_result = await db.execute(select(Machine))
    machines = machine_result.scalars().all()
    
    # Molds
    mold_result = await db.execute(select(Mold))
    molds = mold_result.scalars().all()
    
    # Productions
    prod_result = await db.execute(select(Production))
    productions = prod_result.scalars().all()
    
    # Calculate stats
    machine_stats = {
        "total": len(machines),
        "running": sum(1 for m in machines if m.status == "running"),
        "idle": sum(1 for m in machines if m.status == "idle"),
        "maintenance": sum(1 for m in machines if m.status == "maintenance"),
    }
    
    mold_stats = {
        "total": len(molds),
        "active": sum(1 for m in molds if m.status == "active"),
        "in_storage": sum(1 for m in molds if m.status == "in_storage"),
    }
    
    production_stats = {
        "total": len(productions),
        "running": sum(1 for p in productions if p.status == "running"),
        "completed": sum(1 for p in productions if p.status == "completed"),
        "stopped": sum(1 for p in productions if p.status == "stopped"),
        "total_produced": sum(p.quantity_produced or 0 for p in productions),
    }
    
    return {
        "machines": machine_stats,
        "molds": mold_stats,
        "production": production_stats,
    }
