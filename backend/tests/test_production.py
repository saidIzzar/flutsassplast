# ═══════════════════════════════════════════════════════════════════════
# FOMS - اختبارات الإنتاج
# Production Tests
# ═══════════════════════════════════════════════════════════════════════

import pytest
from datetime import datetime
from sqlalchemy import select
from app.models.production import Production, ProductionStatus
from app.models.machine import Machine
from app.models.mold import Mold


@pytest.mark.asyncio
async def test_list_productions_empty(db_session):
    """اختبار قائمة الإنتاج الفارغة
    Test empty productions list"""
    result = await db_session.execute(select(Production))
    productions = result.scalars().all()
    assert len(productions) == 0


@pytest.mark.asyncio
async def test_create_production(db_session):
    """اختبار إنشاء إنتاج
    Test creating production"""
    machine = Machine(name="Test Machine", code="M001", tonnage=150)
    db_session.add(machine)
    await db_session.commit()
    await db_session.refresh(machine)
    
    mold = Mold(code="MOLD001", name="Test Mold", required_tonnage=100)
    db_session.add(mold)
    await db_session.commit()
    await db_session.refresh(mold)
    
    production = Production(
        machine_id=machine.id,
        mold_id=mold.id,
        start_time=datetime.utcnow().isoformat(),
        status=ProductionStatus.RUNNING,
    )
    db_session.add(production)
    await db_session.commit()
    await db_session.refresh(production)
    
    assert production.id is not None
    assert production.machine_id == machine.id
    assert production.status == ProductionStatus.RUNNING


@pytest.mark.asyncio
async def test_production_status_enum(db_session):
    """اختبار تعداد حالة الإنتاج
    Test production status enum"""
    production = Production(
        machine_id=1,
        start_time=datetime.utcnow().isoformat(),
        status=ProductionStatus.RUNNING,
    )
    db_session.add(production)
    await db_session.commit()
    
    assert production.status == ProductionStatus.RUNNING
    assert production.status.value == "running"


@pytest.mark.asyncio
async def test_stop_production(db_session):
    """اختبار إيقاف الإنتاج
    Test stopping production"""
    machine = Machine(name="Test Machine", code="M001", tonnage=150, status="idle")
    db_session.add(machine)
    await db_session.commit()
    
    production = Production(
        machine_id=machine.id,
        start_time=datetime.utcnow().isoformat(),
        status=ProductionStatus.RUNNING,
    )
    db_session.add(production)
    await db_session.commit()
    await db_session.refresh(production)
    
    production.status = ProductionStatus.COMPLETED
    production.end_time = datetime.utcnow().isoformat()
    production.quantity_produced = 1000
    production.quantity_rejected = 10
    await db_session.commit()
    
    assert production.status == ProductionStatus.COMPLETED
    assert production.quantity_produced == 1000
    assert production.quantity_rejected == 10