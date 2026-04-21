# ═══════════════════════════════════════════════════════════════
# FOMS - مخططات التخزين
# Storage Schemas
# ═══════════════════════════════════════════════════════════════

from pydantic import BaseModel, Field
from typing import Optional, List


class RayounBase(BaseModel):
    """أساس المنطقة
    Rayoun Base"""
    name: str = Field(..., min_length=1, max_length=10)
    code: str = Field(..., min_length=1, max_length=10)
    description: str = ""


class RayounCreate(RayounBase):
    """إنشاء منطقة
    Rayoun Create"""
    capacity: int = Field(default=30, ge=1)


class RayounUpdate(BaseModel):
    """تحديث منطقة
    Rayoun Update"""
    description: Optional[str] = None
    is_active: Optional[str] = None


class RayounResponse(RayounBase):
    """استجابة المنطقة
    Rayoun Response"""
    id: int
    capacity: int = 30
    current_count: int = 0
    is_active: str = "true"
    
    class Config:
        from_attributes = True


class RayounWithBoxes(RayounResponse):
    """منطقة مع صناديقها
    Rayoun with Boxes"""
    boxes: List["BoxResponse"] = []


class BoxBase(BaseModel):
    """أساس الصندوق
    Box Base"""
    code: str = Field(..., min_length=1, max_length=20)
    label: str = ""


class BoxCreate(BoxBase):
    """إنشاء صندوق
    Box Create"""
    rayoun_id: int
    capacity: int = Field(default=6, ge=1)
    row: int = Field(default=1, ge=1)
    column: int = Field(default=1, ge=1)


class BoxUpdate(BaseModel):
    """تحديث صندوق
    Box Update"""
    label: Optional[str] = None
    is_active: Optional[str] = None


class BoxResponse(BoxBase):
    """استجابة الصندوق
    Box Response"""
    id: int
    rayoun_id: int
    capacity: int = 6
    current_count: int = 0
    row: int = 1
    column: int = 1
    is_active: str = "true"
    
    class Config:
        from_attributes = True


class BoxWithMolds(BoxResponse):
    """صندوق مع قوالبه
    Box with Molds"""
    molds: List["MoldInBoxResponse"] = []


class MoldInBoxResponse(BaseModel):
    """قالب في صندوق
    Mold in Box"""
    id: int
    code: str
    name: str = ""
    material: str = ""
    cavities: int = 1
    status: str = "active"
    
    class Config:
        from_attributes = True


class StorageMoveRequest(BaseModel):
    """طلب نقل القالب
    Move Mold Request"""
    mold_id: int
    box_id: int


# Update forward references
RayounWithBoxes.model_rebuild()
BoxWithMolds.model_rebuild()