# ═══════════════════════════════════════════════════════════════
# FOMS - اختبارات الآلات
# Machine Tests
# ═══════════════════════════════════════════════════════════════

import pytest
from sqlalchemy import select
from app.models.machine import Machine, MachineStatus


@pytest.mark.asyncio
async def test_list_machines_empty(db_session):
    """اختبار قائمة الآلات الفارغة
    Test empty machines list"""
    result = await db_session.execute(select(Machine))
    machines = result.scalars().all()
    assert len(machines) == 0


@pytest.mark.asyncio
async def test_create_machine(db_session, test_machine_data):
    """اختبار إنشاء آلة
    Test creating machine"""
    machine = Machine(**test_machine_data)
    db_session.add(machine)
    await db_session.commit()
    await db_session.refresh(machine)
    
    assert machine.id is not None
    assert machine.code == "M001"
    assert machine.tonnage == 150


@pytest.mark.asyncio
async def test_machine_status_enum(db_session, test_machine_data):
    """اختبار تعداد حالة الآلة
    Test machine status enum"""
    machine = Machine(**test_machine_data, status=MachineStatus.IDLE)
    db_session.add(machine)
    await db_session.commit()
    
    assert machine.status == MachineStatus.IDLE
    assert machine.status.value == "idle"


@pytest.mark.asyncio
async def test_machine_default_values(db_session):
    """اختبار القيم الافتراضية للآلة
    Test machine default values"""
    machine = Machine(name="test", code="T001")
    db_session.add(machine)
    await db_session.commit()
    await db_session.refresh(machine)
    
    assert machine.tonnage == 0
    assert machine.status == MachineStatus.IDLE
    assert machine.is_active == "true"