# ═══════════════════════════════════════════════════════════════
# FOMS - Seed Data Script
# إضافة بيانات اختبار للنظام
# ═══════════════════════════════════════════════════════════════

import asyncio
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.db.database import async_session_maker, init_db
from app.models.user import User, UserRole
from app.models.machine import Machine
from app.models.mold import Mold
from app.models.storage import Rayoun, Box
from app.models.production import Production
from app.core.security import get_password_hash


async def seed_data():
    """إضافة بيانات الاختبار
    Seed test data"""
    
    print("🔄 تهيئة قاعدة البيانات...")
    await init_db()
    
    async with async_session_maker() as db:
        print("👤 إنشاء المستخدمين...")
        
        # Admin User
        admin = User(
            username="admin",
            email="admin@foms.local",
            password_hash=get_password_hash("admin123"),
            first_name="مدير",
            last_name="النظام",
            role=UserRole.ADMIN,
            department="الإدارة",
            position="مدير نظام",
            language="ar",
            is_active=True,
        )
        db.add(admin)
        
        # Operator User
        operator = User(
            username="operator",
            email="operator@foms.local",
            password_hash=get_password_hash("operator123"),
            first_name="مشغل",
            last_name="الماكينة",
            role=UserRole.OPERATOR,
            department="الإنتاج",
            position="مشغل ماكينات",
            language="ar",
            is_active=True,
        )
        db.add(operator)
        
        await db.commit()
        print("✅ تم إنشاء المستخدمين (admin/admin123)")
        
        print("🏭 إنشاء المناطق (Rayouns)...")
        
        # Rayouns
        rayons = []
        for name in ["A", "B", "C"]:
            rayoun = Rayoun(
                name=name,
                code=f"RAYOUN-{name}",
                description=f"منطقة التخزين {name}",
                capacity=30,
                current_count=0,
                is_active="true"
            )
            db.add(rayoun)
            rayons.append(rayoun)
        
        await db.commit()
        print("✅ تم إنشاء 3 مناطق (A, B, C)")
        
        print("📦 إنشاء الصناديق...")
        
        # Boxes - 30 per Rayoun
        boxes = []
        for rayoun in rayons:
            for i in range(1, 31):
                box = Box(
                    rayoun_id=rayoun.id,
                    code=f"{rayoun.name}-{i:02d}",
                    label=f"صندوق {i}",
                    capacity=6,
                    current_count=0,
                    row=(i - 1) // 6 + 1,
                    column=(i - 1) % 6 + 1,
                    is_active="true"
                )
                db.add(box)
                boxes.append(box)
        
        await db.commit()
        print("✅ تم إنشاء 90 صندوق (30 لكل منطقة)")
        
        print("⚙️ إنشاء الآلات...")
        
        # Machines
        machines_data = [
            {"name": "ماكينة 1", "code": "M-001", "tonnage": 130, "model": "Mars 2", "status": "idle", "location": "المبنى الرئيسي - صف 1"},
            {"name": "ماكينة 2", "code": "M-002", "tonnage": 250, "model": "Mars 2", "status": "running", "location": "المبنى الرئيسي - صف 1"},
            {"name": "ماكينة 3", "code": "M-003", "tonnage": 350, "model": "Mars 3", "status": "idle", "location": "المبنى الرئيسي - صف 2"},
            {"name": "ماكينة 4", "code": "M-004", "tonnage": 450, "model": "Mars 3", "status": "maintenance", "location": "المبنى الرئيسي - صف 2"},
            {"name": "ماكينة 5", "code": "M-005", "tonnage": 650, "model": "Mars 6", "status": "idle", "location": "المبنى الرئيسي - صف 3"},
        ]
        
        for m in machines_data:
            machine = Machine(
                name=m["name"],
                code=m["code"],
                model=m["model"],
                manufacturer="Haitian",
                series="Mars",
                tonnage=m["tonnage"],
                clamping_force_kn=m["tonnage"] * 10,
                platen_size_width=600,
                platen_size_height=600,
                tie_bar_distance_width=510,
                tie_bar_distance_height=510,
                mold_thickness_min=200,
                mold_thickness_max=600,
                max_daylight=900,
                screw_diameter=35,
                injection_volume_max=180,
                machine_weight_kg=5000,
                max_weight_kg=1500,
                status=m["status"],
                location=m["location"],
                ideal_cycle_time_sec=25,
                is_active="true"
            )
            db.add(machine)
        
        await db.commit()
        print("✅ تم إنشاء 5 آلات")
        
        print("🧱 إنشاء القوالب...")
        
        # Molds
        molds_data = [
            {"code": "T-001", "name": "غطاء زجاجة", "material": "PP", "cavities": 4, "required_tonnage": 80, "status": "active", "length_mm": 200, "width_mm": 150, "height_mm": 250},
            {"code": "T-002", "name": "صندوق أدوات", "material": "ABS", "cavities": 1, "required_tonnage": 250, "status": "active", "length_mm": 350, "width_mm": 250, "height_mm": 400},
            {"code": "T-003", "name": "حاوية نفايات", "material": "PP", "cavities": 1, "required_tonnage": 400, "status": "in_storage", "length_mm": 450, "width_mm": 350, "height_mm": 500},
            {"code": "T-004", "name": "غسالة ملابس", "material": "PP", "cavities": 1, "required_tonnage": 550, "status": "active", "length_mm": 550, "width_mm": 500, "height_mm": 550},
            {"code": "T-005", "name": "براز بلاستيك", "material": "PP", "cavities": 2, "required_tonnage": 120, "status": "in_storage", "length_mm": 280, "width_mm": 200, "height_mm": 300},
        ]
        
        for m in molds_data:
            mold = Mold(
                code=m["code"],
                name=m["name"],
                material=m["material"],
                material_code=m["material"],
                cavities=m["cavities"],
                required_tonnage=m["required_tonnage"],
                status=m["status"],
                length_mm=m["length_mm"],
                width_mm=m["width_mm"],
                height_mm=m["height_mm"],
                weight_kg=m["cavities"] * 50,
                steel_type="P20",
                cavity_layout=f"{m['cavities']} تجويف",
                is_active="true"
            )
            db.add(mold)
        
        await db.commit()
        print("✅ تم إنشاء 5 قوالب")
        
        print("📊 إنشاء سجلات إنتاج...")
        
        # Production Logs (last 7 days)
        from datetime import datetime, timedelta
        import random
        
        machines_list = await db.execute(select(Machine))
        machines = machines_list.scalars().all()
        
        molds_list = await db.execute(select(Mold))
        molds = molds_list.scalars().all()
        
        for i in range(7):
            date = datetime.now() - timedelta(days=i)
            for j in range(3):
                machine = random.choice(machines)
                mold = random.choice(molds) if random.random() > 0.3 else None
                
                start_time = date + timedelta(hours=j*8)
                end_time = start_time + timedelta(hours=random.randint(4, 8))
                
                # Some completed, some running
                if i > 0 or j > 1:
                    production = Production(
                        machine_id=machine.id,
                        mold_id=mold.id if mold else None,
                        operator_id=operator.id,
                        operator_name=operator.username,
                        start_time=start_time.isoformat(),
                        end_time=end_time.isoformat(),
                        quantity_produced=random.randint(500, 2000),
                        quantity_rejected=random.randint(5, 50),
                        material_used="PP",
                        material_batch=f"BATCH-{date.strftime('%Y%m%d')}-{j}",
                        injection_temp=220,
                        mold_temp=25,
                        cycle_time=machine.ideal_cycle_time_sec,
                        status="completed",
                        notes=f"إنتاج يوم {date.strftime('%Y-%m-%d')}",
                    )
                else:
                    production = Production(
                        machine_id=machine.id,
                        mold_id=mold.id if mold else None,
                        operator_id=operator.id,
                        operator_name=operator.username,
                        start_time=start_time.isoformat(),
                        quantity_produced=random.randint(100, 500),
                        quantity_rejected=random.randint(2, 20),
                        material_used="PP",
                        injection_temp=220,
                        mold_temp=25,
                        cycle_time=machine.ideal_cycle_time_sec,
                        status="running",
                    )
                
                db.add(production)
        
        await db.commit()
        print("✅ تم إنشاء سجلات إنتاج (الأيام السبعة الماضية)")
        
        print("\n" + "="*50)
        print("🎉 تم إضافة جميع بيانات الاختبار بنجاح!")
        print("="*50)
        print("\n📋 حسابات الدخول:")
        print("   - المدير: admin / admin123")
        print("   - المشغل: operator / operator123")
        print("\n🌐 API: http://localhost:8000")
        print("   - Docs: http://localhost:8000/docs")


if __name__ == "__main__":
    asyncio.run(seed_data())
