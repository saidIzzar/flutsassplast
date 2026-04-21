# ═══════════════════════════════════════════════════════════════
# FOMS - مخططات الآلات
# Machine Schemas
# ═══════════════════════════════════════════════════════════════

from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class MachineBase(BaseModel):
    """أساس الآلة
    Machine Base"""
    name: str = Field(..., min_length=1, max_length=50)
    code: Optional[str] = Field(None, max_length=20)
    model: str = ""
    serial_number: str = ""
    manufacturer: str = "Haitian"
    series: str = "Mars"
    tonnage: int = Field(default=0, ge=0)
    clamping_force_kn: int = 0
    platen_size_width: float = 0
    platen_size_height: float = 0
    tie_bar_distance_width: float = 0
    tie_bar_distance_height: float = 0
    mold_thickness_min: float = 0
    mold_thickness_max: float = 0
    max_daylight: float = 0
    screw_diameter: float = 0
    injection_volume_max: float = 0
    machine_weight_kg: float = 0
    max_weight_kg: float = 0
    status: str = "idle"
    location: str = ""
    branch_id: Optional[int] = None


class MachineCreate(MachineBase):
    """إنشاء آلة
    Machine Create"""
    pass


class MachineUpdate(BaseModel):
    """تحديث آلة
    Machine Update"""
    name: Optional[str] = None
    code: Optional[str] = None
    model: Optional[str] = None
    tonnage: Optional[int] = None
    status: Optional[str] = None
    location: Optional[str] = None
    notes: Optional[str] = None


class MachineResponse(MachineBase):
    """استجابة الآلة
    Machine Response"""
    id: int
    notes: str = ""
    is_active: str = "true"
    created_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True


class MachineListResponse(BaseModel):
    """قائمة الآلات
    Machine List Response"""
    items: list[MachineResponse]
    total: int
    page: int
    page_size: int


class MachineStats(BaseModel):
    """إحصائيات الآلات
    Machine Statistics"""
    total: int
    running: int
    idle: int
    maintenance: int
    broken: int
    utilization_rate: float = 0