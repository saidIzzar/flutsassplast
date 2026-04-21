# ═══════════════════════════════════════════════════════════════
# FOMS - نموذج الآلة
# Machine Model
# ═══════════════════════════════════════════════════════════════

from sqlalchemy import Column, Integer, String, Float, Enum, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.db.database import Base
import enum


class MachineStatus(str, enum.Enum):
    """حالات الآلة
    Machine Status"""
    RUNNING = "running"      # تعمل
    IDLE = "idle"            # خمول
    MAINTENANCE = "maintenance"  # صيانة
    BROKEN = "broken"         # معطلة


class Machine(Base):
    """نموذج الآلة
    Machine Model (آلة حقن بلاستيك)
    
    يمثل آلة حقن البلاستيك في المصنع
    Represents an injection molding machine"""
    
    __tablename__ = "machines"
    
    # ─────────────────────────────────────────────────────────
    # الأعمدة / Columns
    # ─────────────────────────────────────────────────────────
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), nullable=False)  # اسم الآلة
    code = Column(String(20), unique=True, index=True)  # رقم الآلة
    
    # المواصفات / Specifications
    model = Column(String(50), default="")
    serial_number = Column(String(50), default="")
    manufacturer = Column(String(50), default="Haitian")
    series = Column(String(50), default="Mars")
    
    # قوة الضغط / Tonnage
    tonnage = Column(Integer, default=0)  # طن
    clamping_force_kn = Column(Integer, default=0)
    
    # أبعاد瑾板 / Platen Size
    platen_size_width = Column(Float, default=0)
    platen_size_height = Column(Float, default=0)
    
    # مسافة القضبان / Tie Bar Distance
    tie_bar_distance_width = Column(Float, default=0)
    tie_bar_distance_height = Column(Float, default=0)
    
    # سمك القالب / Mold Thickness
    mold_thickness_min = Column(Float, default=0)
    mold_thickness_max = Column(Float, default=0)
    max_daylight = Column(Float, default=0)
    
    # الطرد / Ejection
    ejector_force_kn = Column(Float, default=0)
    ejector_pins = Column(Integer, default=0)
    
    # البرغي / Screw
    screw_diameter = Column(Float, default=0)
    screw_l_d_ratio = Column(Float, default=0)
    injection_volume_max = Column(Float, default=0)
    injection_pressure_max = Column(Float, default=0)
    
    # الأبعاد والوزن / Dimensions & Weight
    machine_dimensions_length = Column(Float, default=0)
    machine_dimensions_width = Column(Float, default=0)
    machine_dimensions_height = Column(Float, default=0)
    machine_weight_kg = Column(Float, default=0)
    max_weight_kg = Column(Float, default=0)
    
    # الحالة والموقع / Status & Location
    status = Column(Enum(MachineStatus), default=MachineStatus.IDLE)
    location = Column(String(100), default="")
    branch_id = Column(Integer, ForeignKey("branches.id"), nullable=True)
    
    # التوافق / Compatibility
    min_mold_tonnage = Column(Integer, default=0)
    max_mold_tonnage = Column(Integer, default=1000)
    
    # الصيانة / Maintenance
    installation_date = Column(String(20), nullable=True)
    last_maintenance = Column(String(20), nullable=True)
    next_maintenance = Column(String(20), nullable=True)
    
    # معلومات إضافية
    notes = Column(String(500), default="")
    is_active = Column(String(10), default="true")
    
    # ─────────────────────────────────────────────────────────
    # البيانات الإضافية / Extra
    # ─────────────────────────────────────────────────────────
    ideal_cycle_time_sec = Column(Float, default=30)
    shot_volume_max = Column(Float, default=0)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f"<Machine {self.code or self.name}>"