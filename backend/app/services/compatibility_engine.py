# ═══════════════════════════════════════════════════════════════
# FOMS - محرك التوافق
# Compatibility Engine
# ═══════════════════════════════════════════════════════════════
#小子: Mold-Machine Compatibility Engine

from typing import Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession


TONNAGE_SAFETY_FACTOR = 1.10


class CompatibilityResult:
    """نتيجة التوافق
    Compatibility Result"""
    
    def __init__(
        self,
        machine_id: int,
        machine_code: str,
        machine_name: str,
        score: int,
        status: str,
        reasons: list[str],
        tonnage_score: int = 0,
        fit_score: int = 0,
        efficiency_score: int = 0,
    ):
        self.machine_id = machine_id
        self.machine_code = machine_code or ""
        self.machine_name = machine_name or ""
        self.score = score
        self.status = status
        self.reasons = reasons
        self.tonnage_score = tonnage_score
        self.fit_score = fit_score
        self.efficiency_score = efficiency_score
    
    def to_dict(self):
        return {
            "machine_id": self.machine_id,
            "machine_code": self.machine_code,
            "machine_name": self.machine_name,
            "score": self.score,
            "status": self.status,
            "reason": " | ".join(self.reasons),
            "details": {
                "tonnage_score": self.tonnage_score,
                "physical_fit_score": self.fit_score,
                "efficiency_score": self.efficiency_score,
            },
        }


async def get_machines(db: AsyncSession):
    """جلب جميع الآلات
    Get all machines"""
    from app.models.machine import Machine
    result = await db.execute(select(Machine).where(Machine.is_active == "true"))
    return result.scalars().all()


async def get_mold(db: AsyncSession, mold_id: int):
    """جلب قالب واحد
    Get single mold"""
    from app.models.mold import Mold
    result = await db.execute(select(Mold).where(Mold.id == mold_id))
    return result.scalar_one_or_none()


async def calculate_compatibility(machine, mold) -> CompatibilityResult:
    """
    حساب درجة التوافق بين القالب والآلة
    Calculate compatibility score between mold and machine
    
    Factors:
    - Tonnage (40%): قوة الآلة ≥ قوة القالب المطلوبة
    - Physical Fit (30%): أبعاد القالب تناسب瑾板 الآلة
    - Efficiency (30%): حالة الآلة ووقت الدورة
    
    Returns:
        CompatibilityResult: نتيجة التوافق
    """
    reasons = []
    score = 0
    
    # 1. التحقق من قوة الضغط / Tonnage Check (40%)
    tonnage_score = 0
    machine_tonnage = machine.tonnage or 0
    mold_tonnage = mold.required_tonnage or 0
    
    if machine_tonnage > 0 and mold_tonnage > 0:
        ratio = machine_tonnage / mold_tonnage
        
        if ratio < TONNAGE_SAFETY_FACTOR:
            reasons.append(f"⚠️ خطر: قوة الآلة {machine_tonnage}T أقل من المطلوب {mold_tonnage}T")
        elif ratio <= 1.3:
            tonnage_score = 40
            reasons.append(f"✅ مثالي: {machine_tonnage}T ≥ {mold_tonnage}T")
        elif ratio <= 1.5:
            tonnage_score = 32
            reasons.append(f"✅ جيد: {machine_tonnage}T مناسب لـ {mold_tonnage}T")
        elif ratio <= 2.0:
            tonnage_score = 24
            reasons.append(f"➖ مقبول: {machine_tonnage}T أكبر من المطلوب {mold_tonnage}T")
        else:
            tonnage_score = 16
            reasons.append(f"⚡ موفر: {machine_tonnage}T كبير جداً للمطلوب {mold_tonnage}T")
    
    score += tonnage_score
    
    # 2. التوافق الفيزيائي / Physical Fit (30%)
    fit_score = 0
    mold_length = mold.length_mm or 0
    mold_width = mold.width_mm or 0
    mold_height = mold.mold_height or 0
    
    tie_bar_x = machine.tie_bar_distance_width or 0
    tie_bar_y = machine.tie_bar_distance_height or 0
    min_height = machine.mold_thickness_min or 0
    max_height = machine.mold_thickness_max or 0
    
    if mold_length <= tie_bar_x and mold_width <= tie_bar_y:
        if min_height <= mold_height <= max_height:
            fit_score = 30
            clearance_x = tie_bar_x - mold_length
            clearance_y = tie_bar_y - mold_width
            reasons.append(f"✅ توافق ممتاز: فراغ {clearance_x}×{clearance_y}mm")
        else:
            fit_score = 15
            reasons.append(f"⚠️ سمك خارج النطاق: القالب {mold_height}mm")
    else:
        if mold_length > tie_bar_x:
            reasons.append(f"❌ طويل جداً: {mold_length}mm > {tie_bar_x}mm")
        if mold_width > tie_bar_y:
            reasons.append(f"❌ عريض جداً: {mold_width}mm > {tie_bar_y}mm")
    
    score += fit_score
    
    # 3. الكفاءة / Efficiency (30%)
    efficiency_score = 0
    status = machine.status or "idle"
    
    if status == "running":
        efficiency_score += 15
        reasons.append("✅ الآلة تعمل حالياً")
    elif status == "idle":
        efficiency_score += 10
        reasons.append("✅ الآلة متاحة")
    elif status == "maintenance":
        efficiency_score += 5
        reasons.append("⚠️ الآلة في الصيانة")
    else:
        reasons.append("❌ الآلة معطلة")
    
    # وقت الدورة / Cycle Time
    cycle_time = machine.ideal_cycle_time_sec or 30
    if cycle_time <= 12:
        efficiency_score += 15
        reasons.append(f"⚡ دورة سريعة: {cycle_time}s")
    elif cycle_time <= 20:
        efficiency_score += 10
        reasons.append(f"⏱️ دورة عادية: {cycle_time}s")
    else:
        efficiency_score += 5
        reasons.append(f"⏳ دورة بطيئة: {cycle_time}s")
    
    score += efficiency_score
    
    # تحديد الحالة / Determine Status
    if score >= 80:
        status = "EXCELLENT_MATCH"
    elif score >= 60:
        status = "SAFE_MATCH"
    elif score >= 40:
        status = "MARGINAL"
    elif score > 0:
        status = "INCOMPATIBLE"
    else:
        status = "DANGER"
    
    return CompatibilityResult(
        machine_id=machine.id,
        machine_code=machine.code or "",
        machine_name=machine.name or "",
        score=min(100, score),
        status=status,
        reasons=reasons,
        tonnage_score=tonnage_score,
        fit_score=fit_score,
        efficiency_score=efficiency_score,
    )


async def find_best_machine(db: AsyncSession, mold_id: int) -> dict:
    """
    البحث عن أفضل آلة للقالب
    Find best machine for mold
    
    Args:
        db: جلسة قاعدة البيانات
        mold_id: معرف القالب
    
    Returns:
        dict: أفضل آلة وبدائل
    """
    mold = await get_mold(db, mold_id)
    if not mold:
        return {"error": "القالب غير موجود"}
    
    machines = await get_machines(db)
    results = []
    
    for machine in machines:
        result = await calculate_compatibility(machine, mold)
        if result.score > 0:
            results.append(result)
    
    # ترتيب حسب الدرجة / Sort by score
    results.sort(key=lambda x: x.score, reverse=True)
    
    if not results:
        return {
            "mold_id": mold_id,
            "mold_code": mold.code,
            "status": "NO_MATCH",
            "reason": "لم يتم العثور على آلة متوافقة",
            "best_machine": None,
            "alternatives": [],
        }
    
    best = results[0]
    alternatives = [r.to_dict() for r in results[1:5] if r.score > 20]
    
    return {
        "mold_id": mold_id,
        "mold_code": mold.code,
        "mold_name": mold.name,
        "mold_tonnage": mold.required_tonnage,
        "best_machine": best.to_dict(),
        "alternatives": alternatives,
        "total_machines_checked": len(machines),
        "compatible_count": len(results),
    }


async def check_all_machines(db: AsyncSession, mold_id: int) -> list[dict]:
    """
    فحص جميع الآلات لقالب معين
    Check all machines for a mold
    
    Args:
        db: جلسة قاعدة البيانات
        mold_id: معرف القالب
    
    Returns:
        list: قائمة جميع الآلات مرتبة حسب التوافق
    """
    mold = await get_mold(db, mold_id)
    if not mold:
        return []
    
    machines = await get_machines(db)
    results = []
    
    for machine in machines:
        result = await calculate_compatibility(machine, mold)
        results.append(result.to_dict())
    
    # ترتيب تنازلي / Sort descending
    results.sort(key=lambda x: x["score"], reverse=True)
    return results