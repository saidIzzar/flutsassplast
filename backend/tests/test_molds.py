# ═══════════════════════════════════════════════════════════════════════
# FOMS - اختبارات القوالب
# Mold Tests
# ═══════════════════════════════════════════════════════════════

import pytest
from sqlalchemy import select
from app.models.mold import Mold, MoldStatus


@pytest.mark.asyncio
async def test_list_molds_empty(db_session):
    """اختبار قائمة القوالب الفارغة
    Test empty molds list"""
    result = await db_session.execute(select(Mold))
    molds = result.scalars().all()
    assert len(molds) == 0


@pytest.mark.asyncio
async def test_create_mold(db_session, test_mold_data):
    """اختبار إنشاء قالب
    Test creating mold"""
    mold = Mold(**test_mold_data)
    db_session.add(mold)
    await db_session.commit()
    await db_session.refresh(mold)
    
    assert mold.id is not None
    assert mold.code == "MOLD001"
    assert mold.required_tonnage == 100


@pytest.mark.asyncio
async def test_mold_status_enum(db_session, test_mold_data):
    """اختبار تعداد حالة القالب
    Test mold status enum"""
    mold = Mold(**test_mold_data, status=MoldStatus.ACTIVE)
    db_session.add(mold)
    await db_session.commit()
    
    assert mold.status == MoldStatus.ACTIVE
    assert mold.status.value == "active"


@pytest.mark.asyncio
async def test_mold_default_values(db_session):
    """اختبار القيم الافتراضية للقالب
    Test mold default values"""
    mold = Mold(code="T001", name="test")
    db_session.add(mold)
    await db_session.commit()
    await db_session.refresh(mold)
    
    assert mold.required_tonnage == 0
    assert mold.status == MoldStatus.ACTIVE
    assert mold.is_active == "true"
    assert mold.cavities == 1