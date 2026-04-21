# ═══════════════════════════════════════════════════════════════
# FOMS - API الإنتاج
# Production API Routes
# ═══════════════════════════════════════════════════════════════

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from app.db.database import get_db
from app.models.production import Production, ProductionStatus
from app.models.machine import Machine
from app.schemas.production import (
    ProductionStart,
    ProductionStop,
    ProductionUpdate,
    ProductionResponse,
    ProductionListResponse,
    ProductionStats,
)
from datetime import datetime

router = APIRouter(prefix="/production", tags=["الإنتاج - Production"])


@router.get("", response_model=ProductionListResponse)
async def list_productions(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    status: str = None,
    machine_id: int = None,
    db: AsyncSession = Depends(get_db)
):
    """قائمة الإنتاج
    List productions"""
    query = select(Production)
    
    if status:
        query = query.where(Production.status == status)
    if machine_id:
        query = query.where(Production.machine_id == machine_id)
    
    # Count
    count_query = select(func.count()).select_from(query.subquery())
    total = await db.scalar(count_query)
    
    # Paginate
    query = query.order_by(Production.start_time.desc())
    query = query.offset((page - 1) * page_size).limit(page_size)
    result = await db.execute(query)
    productions = result.scalars().all()
    
    return ProductionListResponse(
        items=[ProductionResponse.model_validate(p) for p in productions],
        total=total,
        page=page,
        page_size=page_size
    )


@router.get("/stats", response_model=ProductionStats)
async def get_production_stats(db: AsyncSession = Depends(get_db)):
    """إحصائيات الإنتاج
    Production statistics"""
    result = await db.execute(select(Production))
    productions = result.scalars().all()
    
    total = len(productions)
    running = sum(1 for p in productions if p.status == "running")
    total_produced = sum(p.quantity_produced or 0 for p in productions)
    total_rejected = sum(p.quantity_rejected or 0 for p in productions)
    
    rejection_rate = (total_rejected / total_produced * 100) if total_produced > 0 else 0
    
    cycle_times = [p.cycle_time or 0 for p in productions if p.cycle_time]
    avg_cycle = sum(cycle_times) / len(cycle_times) if cycle_times else 0
    
    return ProductionStats(
        total_productions=total,
        running_productions=running,
        total_produced=total_produced,
        total_rejected=total_rejected,
        rejection_rate=round(rejection_rate, 1),
        average_cycle_time=round(avg_cycle, 1)
    )


@router.get("/running")
async def get_running_productions(db: AsyncSession = Depends(get_db)):
    """الإنتاج النشط
    Get running productions"""
    result = await db.execute(
        select(Production).where(Production.status == "running")
    )
    productions = result.scalars().all()
    
    return [ProductionResponse.model_validate(p) for p in productions]


@router.post("/start", response_model=ProductionResponse)
async def start_production(
    request: ProductionStart,
    db: AsyncSession = Depends(get_db)
):
    """بدء إنتاج جديد
    Start new production"""
    # التحقق من الآلة
    result = await db.execute(select(Machine).where(Machine.id == request.machine_id))
    machine = result.scalar_one_or_none()
    
    if not machine:
        raise HTTPException(status_code=404, detail="الآلة غير موجودة")
    
    # التحقق من حالة الآلة
    if machine.status != "idle" and machine.status != "running":
        raise HTTPException(status_code=400, detail=f"الآلة في حالة {machine.status}")
    
    # إنشاء الإنتاج
    now = datetime.utcnow().isoformat()
    production = Production(
        machine_id=request.machine_id,
        mold_id=request.mold_id,
        operator_id=request.operator_id,
        start_time=now,
        material_used=request.material_used,
        material_batch=request.material_batch,
        injection_temp=request.injection_temp,
        mold_temp=request.mold_temp,
        cycle_time=request.cycle_time,
        notes=request.notes,
        status=ProductionStatus.RUNNING,
        created_at=now,
    )
    
    # تحديث حالة الآلة
    machine.status = "running"
    
    db.add(production)
    await db.commit()
    await db.refresh(production)
    
    return ProductionResponse.model_validate(production)


@router.post("/{production_id}/stop", response_model=ProductionResponse)
async def stop_production(
    production_id: int,
    request: ProductionStop,
    db: AsyncSession = Depends(get_db)
):
    """إيقاف الإنتاج
    Stop production"""
    result = await db.execute(
        select(Production).where(Production.id == production_id)
    )
    production = result.scalar_one_or_none()
    
    if not production:
        raise HTTPException(status_code=404, detail="سجل الإنتاج غير موجود")
    
    if production.status == "completed":
        raise HTTPException(status_code=400, detail="الإنتاج مكتمل بالفعل")
    
    # تحديث البيانات
    production.end_time = request.end_time or datetime.utcnow().isoformat()
    production.quantity_produced = request.quantity_produced
    production.quantity_rejected = request.quantity_rejected
    production.notes = (production.notes or "") + "\n" + request.notes if request.notes else production.notes
    production.status = ProductionStatus.COMPLETED
    
    # تحديث حالة الآلة
    machine_result = await db.execute(
        select(Machine).where(Machine.id == production.machine_id)
    )
    machine = machine_result.scalar_one_or_none()
    if machine:
        machine.status = "idle"
    
    await db.commit()
    await db.refresh(production)
    
    return ProductionResponse.model_validate(production)


@router.patch("/{production_id}", response_model=ProductionResponse)
async def update_production(
    production_id: int,
    request: ProductionUpdate,
    db: AsyncSession = Depends(get_db)
):
    """تحديث الإنتاج
    Update production"""
    result = await db.execute(
        select(Production).where(Production.id == production_id)
    )
    production = result.scalar_one_or_none()
    
    if not production:
        raise HTTPException(status_code=404, detail="سجل الإنتاج غير موجود")
    
    # Update fields
    for field, value in request.model_dump(exclude_unset=True).items():
        setattr(production, field, value)
    
    await db.commit()
    await db.refresh(production)
    
    return ProductionResponse.model_validate(production)