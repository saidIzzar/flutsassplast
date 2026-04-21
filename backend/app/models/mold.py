# ═══════════════════════════════════════════════════════════════
# FOMS - نموذج القالب
# Mold Model
# ═══════════════════════════════════════════════════════════════

from sqlalchemy import Column, Integer, String, Float, Enum, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.db.database import Base
import enum


class MoldStatus(str, enum.Enum):
    """حالات القالب
    Mold Status"""
    ACTIVE = "active"              # نشط/مستخدم
    IN_STORAGE = "in_storage"      # في التخزين
    IN_MAINTENANCE = "in_maintenance"  # في الصيانة
    RETIRED = "retired"            # متقاعد


class Mold(Base):
    """نموذج القالب
    Mold Model (قالب حقن)
    
    يمثل قالب الحقن في المصنع
    Represents an injection mold"""
    
    __tablename__ = "molds"
    
    # ─────────────────────────────────────────────────────────
    # الأعمدة / Columns
    # ─────────────────────────────────────────────────────────
    id = Column(Integer, primary_key=True, index=True)
    code = Column(String(30), unique=True, index=True, nullable=False)  # رقم القالب
    name = Column(String(100), default="")  # اسم المنتج
    
    # المادة / Material
    material = Column(String(50), default="")
    material_code = Column(String(50), default="")
    
    # الأبعاد / Dimensions
    dimensions = Column(String(100), default="")
    length_mm = Column(Float, default=0)
    width_mm = Column(Float, default=0)
    height_mm = Column(Float, default=0)
    weight_kg = Column(Float, default=0)
    
    # التجويف / Cavity
    cavity_layout = Column(String(50), default="")
    cavities = Column(Integer, default=1)  # عدد التجاويف
    
    # نظام البوابة / Gate System
    runner_type = Column(String(20), default="cold")
    gate_type = Column(String(20), default="pin")
    
    # الصلب / Steel
    steel_type = Column(String(50), default="P20")
    hardness_hrc = Column(Float, default=0)
    
    # الأبعاد التفصيلية / Detailed Dimensions
    e_dimension = Column(Float, default=0)
    a_dimension = Column(Float, default=0)
    b_dimension = Column(Float, default=0)
    c_dimension = Column(Float, default=0)
    d_dimension = Column(Float, default=0)
    mold_height = Column(Float, default=0)
    mold_weight_kg = Column(Float, default=0)
    
    # متطلبات الآلة / Machine Requirements
    required_tonnage = Column(Integer, default=0)  #所需的吨位
    required_shot_volume = Column(Float, default=0)
    machine_tonnage_min = Column(Integer, default=0)
    machine_tonnage_max = Column(Integer, default=1000)
    
    # الحالة والتخزين / Status & Storage
    status = Column(Enum(MoldStatus), default=MoldStatus.ACTIVE)
    location_id = Column(Integer, ForeignKey("rayouns.id"), nullable=True)
    box_id = Column(Integer, ForeignKey("boxes.id"), nullable=True)
    
    # الإحصائيات / Statistics
    total_cycles = Column(Integer, default=0)
    last_used = Column(String(20), nullable=True)
    last_maintenance = Column(String(20), nullable=True)
    
    # معلومات إضافية
    notes = Column(String(500), default="")
    is_active = Column(String(10), default="true")
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f"<Mold {self.code}>"