# ═══════════════════════════════════════════════════════════════
# FOMS - API التخزين
# Storage API Routes
# ═══════════════════════════════════════════════════════════════

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.db.database import get_db
from app.models.storage import Rayoun, Box
from app.models.mold import Mold
from app.schemas.storage import (
    RayounCreate,
    RayounUpdate,
    RayounResponse,
    RayounWithBoxes,
    BoxCreate,
    BoxUpdate,
    BoxResponse,
    BoxWithMolds,
    StorageMoveRequest,
)

router = APIRouter(prefix="/storage", tags=["التخزين - Storage"])


# ═══════════════════════════════════════════════════════════════
# المناطق / Rayouns
# ═══════════════════════════════════════════════════════════════

@router.get("/rayouns", response_model=list[RayounResponse])
async def list_rayouns(db: AsyncSession = Depends(get_db)):
    """قائمة المناطق
    List rayouns"""
    result = await db.execute(select(Rayoun))
    rayouns = result.scalars().all()
    return [RayounResponse.model_validate(r) for r in rayouns]


@router.get("/rayouns/{rayoun_id}", response_model=RayounWithBoxes)
async def get_rayoun(rayoun_id: int, db: AsyncSession = Depends(get_db)):
    """الحصول على منطقة مع صناديقها
    Get rayoun with boxes"""
    result = await db.execute(select(Rayoun).where(Rayoun.id == rayoun_id))
    rayoun = result.scalar_one_or_none()
    
    if not rayoun:
        raise HTTPException(status_code=404, detail="المنطقة غير موجودة")
    
    # Get boxes
    boxes_result = await db.execute(
        select(Box).where(Box.rayoun_id == rayoun_id).order_by(Box.code)
    )
    boxes = boxes_result.scalars().all()
    
    return RayounWithBoxes(
        **RayounResponse.model_validate(rayoun).model_dump(),
        boxes=[BoxResponse.model_validate(b) for b in boxes]
    )


@router.post("/rayouns", response_model=RayounResponse, status_code=201)
async def create_rayoun(request: RayounCreate, db: AsyncSession = Depends(get_db)):
    """إنشاء منطقة جديدة
    Create new rayoun"""
    # التحقق من الرمز
    result = await db.execute(select(Rayoun).where(Rayoun.code == request.code))
    if result.scalar_one_or_none():
        raise HTTPException(status_code=400, detail="رمز المنطقة موجود بالفعل")
    
    rayoun = Rayoun(**request.model_dump())
    db.add(rayoun)
    await db.commit()
    await db.refresh(rayoun)
    
    return RayounResponse.model_validate(rayoun)


@router.delete("/rayouns/{rayoun_id}")
async def delete_rayoun(rayoun_id: int, db: AsyncSession = Depends(get_db)):
    """حذف منطقة
    Delete rayoun"""
    result = await db.execute(select(Rayoun).where(Rayoun.id == rayoun_id))
    rayoun = result.scalar_one_or_none()
    
    if not rayoun:
        raise HTTPException(status_code=404, detail="المنطقة غير موجودة")
    
    rayoun.is_active = "false"
    await db.commit()
    
    return {"message": "تم حذف المنطقة بنجاح"}


# ═══════════════════════════════════════════════════════════════
# الصناديق / Boxes
# ═══════════════════════════════════════════════════════════════

@router.get("/boxes", response_model=list[BoxResponse])
async def list_boxes(
    rayoun_id: int = None,
    db: AsyncSession = Depends(get_db)
):
    """قائمة الصناديق
    List boxes"""
    query = select(Box)
    if rayoun_id:
        query = query.where(Box.rayoun_id == rayoun_id)
    
    result = await db.execute(query.order_by(Box.code))
    boxes = result.scalars().all()
    return [BoxResponse.model_validate(b) for b in boxes]


@router.get("/boxes/{box_id}", response_model=BoxWithMolds)
async def get_box(box_id: int, db: AsyncSession = Depends(get_db)):
    """الحصول على صندوق مع قوالبه
    Get box with molds"""
    result = await db.execute(select(Box).where(Box.id == box_id))
    box = result.scalar_one_or_none()
    
    if not box:
        raise HTTPException(status_code=404, detail="الصندوق غير موجود")
    
    # Get molds
    molds_result = await db.execute(
        select(Mold).where(Mold.box_id == box_id)
    )
    molds = molds_result.scalars().all()
    
    return BoxWithMolds(
        **BoxResponse.model_validate(box).model_dump(),
        molds=[{"id": m.id, "code": m.code, "name": m.name, 
                "material": m.material, "cavities": m.cavities, 
                "status": m.status} for m in molds]
    )


@router.post("/boxes", response_model=BoxResponse, status_code=201)
async def create_box(request: BoxCreate, db: AsyncSession = Depends(get_db)):
    """إنشاء صندوق جديد
    Create new box"""
    # التحقق من المنطقة
    rayoun_result = await db.execute(
        select(Rayoun).where(Rayoun.id == request.rayoun_id)
    )
    rayoun = rayoun_result.scalar_one_or_none()
    if not rayoun:
        raise HTTPException(status_code=404, detail="المنطقة غير موجودة")
    
    # التحقق من رمز الصندوق
    result = await db.execute(select(Box).where(Box.code == request.code))
    if result.scalar_one_or_none():
        raise HTTPException(status_code=400, detail="رمز الصندوق موجود بالفعل")
    
    box = Box(**request.model_dump())
    
    # تحديث العداد
    rayoun.current_count = (rayoun.current_count or 0) + 1
    
    db.add(box)
    await db.commit()
    await db.refresh(box)
    
    return BoxResponse.model_validate(box)


@router.post("/molds/move")
async def move_mold(request: StorageMoveRequest, db: AsyncSession = Depends(get_db)):
    """نقل قالب إلى صندوق آخر
    Move mold to another box"""
    # التحقق من القالب
    mold_result = await db.execute(select(Mold).where(Mold.id == request.mold_id))
    mold = mold_result.scalar_one_or_none()
    if not mold:
        raise HTTPException(status_code=404, detail="القالب غير موجود")
    
    # التحقق من الصندوق الجديد
    box_result = await db.execute(select(Box).where(Box.id == request.box_id))
    new_box = box_result.scalar_one_or_none()
    if not new_box:
        raise HTTPException(status_code=404, detail="الصندوق غير موجود")
    
    # التحقق من السعة
    if new_box.current_count >= new_box.capacity:
        raise HTTPException(status_code=400, detail="الصندوق ممتلئ")
    
    # تحديث الصندوق القديم
    if mold.box_id:
        old_box_result = await db.execute(
            select(Box).where(Box.id == mold.box_id)
        )
        old_box = old_box_result.scalar_one_or_none()
        if old_box:
            old_box.current_count = max(0, (old_box.current_count or 1) - 1)
    
    # نقل القالب
    mold.box_id = request.box_id
    mold.location_id = new_box.rayoun_id
    
    # تحديث الصندوق الجديد
    new_box.current_count = (new_box.current_count or 0) + 1
    
    await db.commit()
    
    return {"message": "تم نقل القالب بنجاح"}


@router.delete("/boxes/{box_id}")
async def delete_box(box_id: int, db: AsyncSession = Depends(get_db)):
    """حذف صندوق
    Delete box"""
    result = await db.execute(select(Box).where(Box.id == box_id))
    box = result.scalar_one_or_none()
    
    if not box:
        raise HTTPException(status_code=404, detail="الصندوق غير موجود")
    
    # التحقق من أنها فارغة
    molds_result = await db.execute(
        select(Mold).where(Mold.box_id == box_id)
    )
    molds = molds_result.scalars().all()
    if molds:
        raise HTTPException(status_code=400, detail="الصندوق يحتوي على قوالب")
    
    box.is_active = "false"
    
    # تحديث العداد
    rayoun_result = await db.execute(
        select(Rayoun).where(Rayoun.id == box.rayoun_id)
    )
    rayoun = rayoun_result.scalar_one_or_none()
    if rayoun:
        rayoun.current_count = max(0, (rayoun.current_count or 1) - 1)
    
    await db.commit()
    
    return {"message": "تم حذف الصندوق بنجاح"}