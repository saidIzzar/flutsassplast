# ═══════════════════════════════════════════════════════════════
# FOMS - مخططات الإنتاج
# Production Schemas
# ═══════════════════════════════════════════════════════════════

from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class ProductionStart(BaseModel):
    """بدء الإنتاج
    Production Start"""
    machine_id: int
    mold_id: Optional[int] = None
    operator_id: Optional[int] = None
    material_used: str = ""
    material_batch: str = ""
    injection_temp: float = 220
    mold_temp: float = 25
    cycle_time: float = 30
    notes: str = ""


class ProductionStop(BaseModel):
    """إيقاف الإنتاج
    Production Stop"""
    end_time: Optional[str] = None
    quantity_produced: int = 0
    quantity_rejected: int = 0
    notes: str = ""


class ProductionUpdate(BaseModel):
    """تحديث الإنتاج
    Production Update"""
    quantity_produced: Optional[int] = None
    quantity_rejected: Optional[int] = None
    injection_temp: Optional[float] = None
    mold_temp: Optional[float] = None
    cycle_time: Optional[float] = None
    notes: Optional[str] = None


class ProductionResponse(BaseModel):
    """استجابة الإنتاج
    Production Response"""
    id: int
    machine_id: int
    mold_id: Optional[int] = None
    operator_id: Optional[int] = None
    operator_name: str = ""
    start_time: str
    end_time: Optional[str] = None
    quantity_produced: int = 0
    quantity_rejected: int = 0
    material_used: str = ""
    material_batch: str = ""
    injection_temp: float = 220
    mold_temp: float = 25
    cycle_time: float = 30
    status: str = "running"
    notes: str = ""
    created_at: Optional[str] = None
    
    class Config:
        from_attributes = True


class ProductionListResponse(BaseModel):
    """قائمة الإنتاج
    Production List Response"""
    items: list[ProductionResponse]
    total: int
    page: int
    page_size: int


class ProductionStats(BaseModel):
    """إحصائيات الإنتاج
    Production Statistics"""
    total_productions: int
    running_productions: int
    total_produced: int
    total_rejected: int
    rejection_rate: float = 0
    average_cycle_time: float = 0