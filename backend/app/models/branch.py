# ═══════════════════════════════════════════════════════════════
# FOMS - نموذج الفرع
# Branch Model
# ═══════════════════════════════════════════════════════════════

from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.orm import relationship
from app.db.database import Base


class Branch(Base):
    """نموذج الفرع
    Branch Model (مصنع/موقع)
    
    يمثل كل فرع أو مصنع في المنظمة
    Represents each factory/location in the organization"""
    
    __tablename__ = "branches"
    
    # ─────────────────────────────────────────────────────────
    # الأعمدة / Columns
    # ─────────────────────────────────────────────────────────
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    location = Column(String(200), default="")
    is_active = Column(Boolean, default=True)
    created_at = Column(String(20), default="")
    
    # ─────────────────────────────────────────────────────────
    # العلاقات / Relationships
    # ─────────────────────────────────────────────────────────
    #machines = relationship("Machine", back_populates="branch")
    
    def __repr__(self):
        return f"<Branch {self.name}>"