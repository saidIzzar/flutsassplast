# ═══════════════════════════════════════════════════════════════
# FOMS - نموذج الإنتاج
# Production Model
# ═══════════════════════════════════════════════════════════════

from sqlalchemy import Column, Integer, String, Float, Enum, DateTime, ForeignKey, Text
from datetime import datetime
from app.db.database import Base
import enum


class ProductionStatus(str, enum.Enum):
    """حالات الإنتاج
    Production Status"""
    RUNNING = "running"    # يعمل
    STOPPED = "stopped"   # متوقف
    COMPLETED = "completed"  # مكتمل


class Production(Base):
    """نموذج الإنتاج
    Production Model (سجل الإنتاج)
    
    يمثل جلسة إنتاج على آلة
    Represents a production session on a machine"""
    
    __tablename__ = "productions"
    
    # ─────────────────────────────────────────────────────────
    # الأعمدة / Columns
    # ─────────────────────────────────────────────────────────
    id = Column(Integer, primary_key=True, index=True)
    
    # الآلة والقالب / Machine & Mold
    machine_id = Column(Integer, ForeignKey("machines.id"), nullable=False)
    mold_id = Column(Integer, ForeignKey("molds.id"), nullable=True)
    
    # المشغل / Operator
    operator_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    operator_name = Column(String(100), default="")
    
    # الأوقات / Times
    start_time = Column(String(30), nullable=False)
    end_time = Column(String(30), nullable=True)
    
    # الكميات / Quantities
    quantity_produced = Column(Integer, default=0)
    quantity_rejected = Column(Integer, default=0)
    
    # المادة / Material
    material_used = Column(String(50), default="")
    material_batch = Column(String(50), default="")
    
    # المعلمات / Parameters
    injection_temp = Column(Float, default=220)
    mold_temp = Column(Float, default=25)
    cycle_time = Column(Float, default=30)
    holding_pressure = Column(Float, default=100)
    
    # الحالة / Status
    status = Column(Enum(ProductionStatus), default=ProductionStatus.RUNNING)
    
    # ملاحظات / Notes
    notes = Column(Text, default="")
    
    # معلومات إضافية
    created_at = Column(String(30), default="")
    updated_at = Column(String(30), default="")
    
    def __repr__(self):
        return f"<Production {self.id} - Machine {self.machine_id}>"


class ProductionLog(Base):
    """نموذج سجل التغيير
    Production Log Model
    
    يسجل التغييرات في الإنتاج
    Records production changes"""
    
    __tablename__ = "production_logs"
    
    # ─────────────────────────────────────────────────────────
    # الأعمدة / Columns
    # ─────────────────────────────────────────────────────────
    id = Column(Integer, primary_key=True, index=True)
    production_id = Column(Integer, ForeignKey("productions.id"), nullable=False)
    event_type = Column(String(30), default="status_change")  # status_change, mold_change, parameter_change
    description = Column(Text, default="")
    old_value = Column(String(200), default="")
    new_value = Column(String(200), default="")
    created_by = Column(Integer, ForeignKey("users.id"), nullable=True)
    created_at = Column(String(30), default="")
    
    def __repr__(self):
        return f"<ProductionLog {self.id} - {self.event_type}>"


class MoldChange(Base):
    """نموذج تغيير القالب
    Mold Change Model
    
    يسجل عمليات تغيير القالب
    Records mold change operations"""
    
    __tablename__ = "mold_changes"
    
    # ─────────────────────────────────────────────────────────
    # الأعمدة / Columns
    # ─────────────────────────────────────────────────────────
    id = Column(Integer, primary_key=True, index=True)
    machine_id = Column(Integer, ForeignKey("machines.id"), nullable=False)
    old_mold_id = Column(Integer, ForeignKey("molds.id"), nullable=True)
    new_mold_id = Column(Integer, ForeignKey("molds.id"), nullable=True)
    change_time = Column(String(30), nullable=False)
    duration_minutes = Column(Integer, default=0)
    notes = Column(Text, default="")
    created_at = Column(String(30), default="")
    
    def __repr__(self):
        return f"<MoldChange {self.id} - Machine {self.machine_id}>"