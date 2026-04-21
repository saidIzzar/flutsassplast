# ═══════════════════════════════════════════════════════════════
# FOMS - مخططات القوالب
# Mold Schemas
# ═══════════════════════════════════════════════════════════════

from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class MoldBase(BaseModel):
    """أساس القالب
    Mold Base"""
    code: str = Field(..., min_length=1, max_length=30)
    name: str = ""
    material: str = ""
    material_code: str = ""
    dimensions: str = ""
    length_mm: float = 0
    width_mm: float = 0
    height_mm: float = 0
    weight_kg: float = 0
    cavities: int = Field(default=1, ge=1)
    cavity_layout: str = ""
    runner_type: str = "cold"
    gate_type: str = "pin"
    steel_type: str = "P20"
    required_tonnage: int = Field(default=0, ge=0)
    required_shot_volume: float = 0
    machine_tonnage_min: int = 0
    machine_tonnage_max: int = 1000
    status: str = "active"
    location_id: Optional[int] = None
    box_id: Optional[int] = None


class MoldCreate(MoldBase):
    """إنشاء قالب
    Mold Create"""
    pass


class MoldUpdate(BaseModel):
    """تحديث قالب
    Mold Update"""
    name: Optional[str] = None
    material: Optional[str] = None
    cavities: Optional[int] = None
    required_tonnage: Optional[int] = None
    status: Optional[str] = None
    location_id: Optional[int] = None
    box_id: Optional[int] = None
    notes: Optional[str] = None


class MoldResponse(MoldBase):
    """استجابة القالب
    Mold Response"""
    id: int
    total_cycles: int = 0
    last_used: Optional[str] = None
    last_maintenance: Optional[str] = None
    notes: str = ""
    is_active: str = "true"
    created_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True


class MoldListResponse(BaseModel):
    """قائمة القوالب
    Mold List Response"""
    items: list[MoldResponse]
    total: int
    page: int
    page_size: int


class MoldStats(BaseModel):
    """إحصائيات القوالب
    Mold Statistics"""
    total: int
    active: int
    in_storage: int
    in_maintenance: int
    retired: int