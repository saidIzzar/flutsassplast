# ═══════════════════════════════════════════════════════════════
# FOMS - API الآلات
# Machines API Routes
# ═══════════════════════════════════════════════════════════════

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from app.db.database import get_db
from app.models.machine import Machine
from app.schemas.machine import (
    MachineCreate,
    MachineUpdate,
    MachineResponse,
    MachineListResponse,
    MachineStats,
)

router = APIRouter(prefix="/machines", tags=["الآلات - Machines"])


@router.get("", response_model=MachineListResponse)
async def list_machines(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    status: str = None,
    db: AsyncSession = Depends(get_db)
):
    """قائمة الآلات
    List machines"""
    query = select(Machine)
    
    if status:
        query = query.where(Machine.status == status)
    
    # Count
    count_query = select(func.count()).select_from(query.subquery())
    total = await db.scalar(count_query)
    
    # Paginate
    query = query.offset((page - 1) * page_size).limit(page_size)
    result = await db.execute(query)
    machines = result.scalars().all()
    
    return MachineListResponse(
        items=[MachineResponse.model_validate(m) for m in machines],
        total=total,
        page=page,
        page_size=page_size
    )


@router.get("/stats", response_model=MachineStats)
async def get_machine_stats(db: AsyncSession = Depends(get_db)):
    """إحصائيات الآلات
    Machine statistics"""
    result = await db.execute(select(Machine))
    machines = result.scalars().all()
    
    total = len(machines)
    running = sum(1 for m in machines if m.status == "running")
    idle = sum(1 for m in machines if m.status == "idle")
    maintenance = sum(1 for m in machines if m.status == "maintenance")
    broken = sum(1 for m in machines if m.status == "broken")
    
    utilization = (running / total * 100) if total > 0 else 0
    
    return MachineStats(
        total=total,
        running=running,
        idle=idle,
        maintenance=maintenance,
        broken=broken,
        utilization_rate=round(utilization, 1)
    )


@router.get("/{machine_id}", response_model=MachineResponse)
async def get_machine(machine_id: int, db: AsyncSession = Depends(get_db)):
    """الحصول على آلة واحدة
    Get single machine"""
    result = await db.execute(select(Machine).where(Machine.id == machine_id))
    machine = result.scalar_one_or_none()
    
    if not machine:
        raise HTTPException(status_code=404, detail="الآلة غير موجودة")
    
    return MachineResponse.model_validate(machine)


@router.post("", response_model=MachineResponse, status_code=201)
async def create_machine(
    request: MachineCreate,
    db: AsyncSession = Depends(get_db)
):
    """إنشاء آلة جديدة
    Create new machine"""
    # التحقق من رقم الآلة
    if request.code:
        result = await db.execute(
            select(Machine).where(Machine.code == request.code)
        )
        if result.scalar_one_or_none():
            raise HTTPException(status_code=400, detail="رقم الآلة موجود بالفعل")
    
    machine = Machine(**request.model_dump())
    db.add(machine)
    await db.commit()
    await db.refresh(machine)
    
    return MachineResponse.model_validate(machine)


@router.patch("/{machine_id}", response_model=MachineResponse)
async def update_machine(
    machine_id: int,
    request: MachineUpdate,
    db: AsyncSession = Depends(get_db)
):
    """تحديث آلة
    Update machine"""
    result = await db.execute(select(Machine).where(Machine.id == machine_id))
    machine = result.scalar_one_or_none()
    
    if not machine:
        raise HTTPException(status_code=404, detail="الآلة غير موجودة")
    
    # Update fields
    for field, value in request.model_dump(exclude_unset=True).items():
        setattr(machine, field, value)
    
    await db.commit()
    await db.refresh(machine)
    
    return MachineResponse.model_validate(machine)


@router.delete("/{machine_id}")
async def delete_machine(machine_id: int, db: AsyncSession = Depends(get_db)):
    """حذف آلة (تعطيل)
    Delete machine (deactivate)"""
    result = await db.execute(select(Machine).where(Machine.id == machine_id))
    machine = result.scalar_one_or_none()
    
    if not machine:
        raise HTTPException(status_code=404, detail="الآلة غير موجودة")
    
    machine.is_active = "false"
    await db.commit()
    
    return {"message": "تم تعطيل الآلة بنجاح"}