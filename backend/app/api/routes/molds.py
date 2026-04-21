# ═══════════════════════════════════════════════════════════════
# FOMS - API القوالب
# Molds API Routes
# ═══════════════════════════════════════════════════════════════

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from app.db.database import get_db
from app.models.mold import Mold
from app.schemas.mold import (
    MoldCreate,
    MoldUpdate,
    MoldResponse,
    MoldListResponse,
    MoldStats,
)

router = APIRouter(prefix="/molds", tags=["القوالب - Molds"])


@router.get("", response_model=MoldListResponse)
async def list_molds(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    status: str = None,
    db: AsyncSession = Depends(get_db)
):
    """قائمة القوالب
    List molds"""
    query = select(Mold)
    
    if status:
        query = query.where(Mold.status == status)
    
    # Count
    count_query = select(func.count()).select_from(query.subquery())
    total = await db.scalar(count_query)
    
    # Paginate
    query = query.offset((page - 1) * page_size).limit(page_size)
    result = await db.execute(query)
    molds = result.scalars().all()
    
    return MoldListResponse(
        items=[MoldResponse.model_validate(m) for m in molds],
        total=total,
        page=page,
        page_size=page_size
    )


@router.get("/stats", response_model=MoldStats)
async def get_mold_stats(db: AsyncSession = Depends(get_db)):
    """إحصائيات القوالب
    Mold statistics"""
    result = await db.execute(select(Mold))
    molds = result.scalars().all()
    
    total = len(molds)
    active = sum(1 for m in molds if m.status == "active")
    in_storage = sum(1 for m in molds if m.status == "in_storage")
    in_maintenance = sum(1 for m in molds if m.status == "in_maintenance")
    retired = sum(1 for m in molds if m.status == "retired")
    
    return MoldStats(
        total=total,
        active=active,
        in_storage=in_storage,
        in_maintenance=in_maintenance,
        retired=retired
    )


@router.get("/{mold_id}", response_model=MoldResponse)
async def get_mold(mold_id: int, db: AsyncSession = Depends(get_db)):
    """الحصول على قالب واحد
    Get single mold"""
    result = await db.execute(select(Mold).where(Mold.id == mold_id))
    mold = result.scalar_one_or_none()
    
    if not mold:
        raise HTTPException(status_code=404, detail="القالب غير موجود")
    
    return MoldResponse.model_validate(mold)


@router.post("", response_model=MoldResponse, status_code=201)
async def create_mold(
    request: MoldCreate,
    db: AsyncSession = Depends(get_db)
):
    """إنشاء قالب جديد
    Create new mold"""
    # التحقق من رقم القالب
    result = await db.execute(
        select(Mold).where(Mold.code == request.code)
    )
    if result.scalar_one_or_none():
        raise HTTPException(status_code=400, detail="رقم القالب موجود بالفعل")
    
    mold = Mold(**request.model_dump())
    db.add(mold)
    await db.commit()
    await db.refresh(mold)
    
    return MoldResponse.model_validate(mold)


@router.patch("/{mold_id}", response_model=MoldResponse)
async def update_mold(
    mold_id: int,
    request: MoldUpdate,
    db: AsyncSession = Depends(get_db)
):
    """تحديث قالب
    Update mold"""
    result = await db.execute(select(Mold).where(Mold.id == mold_id))
    mold = result.scalar_one_or_none()
    
    if not mold:
        raise HTTPException(status_code=404, detail="القالب غير موجود")
    
    # Update fields
    for field, value in request.model_dump(exclude_unset=True).items():
        setattr(mold, field, value)
    
    await db.commit()
    await db.refresh(mold)
    
    return MoldResponse.model_validate(mold)


@router.delete("/{mold_id}")
async def delete_mold(mold_id: int, db: AsyncSession = Depends(get_db)):
    """حذف قالب (تعطيل)
    Delete mold (deactivate)"""
    result = await db.execute(select(Mold).where(Mold.id == mold_id))
    mold = result.scalar_one_or_none()
    
    if not mold:
        raise HTTPException(status_code=404, detail="القالب غير موجود")
    
    mold.is_active = "false"
    await db.commit()
    
    return {"message": "تم تعطيل القالب بنجاح"}


@router.get("/{mold_id}/compatibility")
async def check_mold_compatibility(
    mold_id: int,
    db: AsyncSession = Depends(get_db)
):
    """فحص توافق القالب مع الآلات
    Check mold compatibility with machines"""
    from app.services.compatibility_engine import find_best_machine
    
    result = await find_best_machine(db, mold_id)
    return result