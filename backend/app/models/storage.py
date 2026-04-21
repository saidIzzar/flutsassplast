# ═══════════════════════════════════════════════════════════════
# FOMS - نماذج التخزين (المنطقة والصندوق)
# Storage Models (Rayoun & Box)
# ═══════════════════════════════════════════════════════════════

from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.db.database import Base


class Rayoun(Base):
    """نموذج المنطقة (الريون)
    Rayoun Model (منطقة التخزين)
    
    يمثل منطقة في المصنع (A, B, C)
    Represents a storage zone in the factory"""
    
    __tablename__ = "rayouns"
    
    # ─────────────────────────────────────────────────────────
    # الأعمدة / Columns
    # ─────────────────────────────────────────────────────────
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(10), nullable=False)  # A, B, C
    code = Column(String(10), unique=True, nullable=False)  # RAYOUN-A
    description = Column(String(200), default="")
    capacity = Column(Integer, default=30)  # عدد الصناديق
    current_count = Column(Integer, default=0)
    is_active = Column(String(10), default="true")
    
    # ─────────────────────────────────────────────────────────
    # العلاقات / Relationships
    # ─────────────────────────────────────────────────────────
    # boxes = relationship("Box", back_populates="rayoun", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<Rayoun {self.code}>"


class Box(Base):
    """نموذج الصندوق
    Box Model (صندوق التخزين)
    
    يمثل صندوق داخل المنطقة
    Represents a box inside a rayoun"""
    
    __tablename__ = "boxes"
    
    # ─────────────────────────────────────────────────────────
    # الأعمدة / Columns
    # ─────────────────────────────────────────────────────────
    id = Column(Integer, primary_key=True, index=True)
    rayoun_id = Column(Integer, ForeignKey("rayouns.id"), nullable=False)
    code = Column(String(20), unique=True, nullable=False)  # A-01, B-15
    label = Column(String(100), default="")
    capacity = Column(Integer, default=6)  # القوالب maximum
    current_count = Column(Integer, default=0)
    row = Column(Integer, default=1)
    column = Column(Integer, default=1)
    is_active = Column(String(10), default="true")
    
    def __repr__(self):
        return f"<Box {self.code}>"