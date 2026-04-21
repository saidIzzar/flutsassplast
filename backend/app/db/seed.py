# ═══════════════════════════════════════════════════════════════
# FOMS -.seed data
# Data Seeding Script
# ═══════════════════════════════════════════════════════════════

import asyncio
from datetime import datetime, timedelta
from sqlalchemy import select
from app.db.database import async_session_maker, init_db
from app.models import User, UserRole, Machine, MachineStatus, Mold, MoldStatus, Rayoun, Production, ProductionStatus
from app.core.security import get_password_hash


SEED_DATA = {
    "users": [
        {
            "username": "admin",
            "email": "admin@foms.com",
            "password": "admin123",
            "first_name": "مدير",
            "last_name": "النظام",
            "role": UserRole.ADMIN,
            "department": "IT",
            "position": "مدير نظام",
        },
        {
            "username": "operator1",
            "email": "operator1@foms.com",
            "password": "operator123",
            "first_name": "أحمد",
            "last_name": "محمد",
            "role": UserRole.OPERATOR,
            "department": "الإنتاج",
            "position": "مشغل آلات",
        },
        {
            "username": "operator2",
            "email": "operator2@foms.com",
            "password": "operator123",
            "first_name": "خالد",
            "last_name": "سعيد",
            "role": UserRole.OPERATOR,
            "department": "الإنتاج",
            "position": "مشغل آلات",
        },
    ],
    "machines": [
        {
            "name": "آلة حقن 1",
            "code": "M001",
            "model": "Mars 150",
            "manufacturer": "Haitian",
            "series": "Mars",
            "tonnage": 150,
            "clamping_force_kn": 1500,
            "platen_size_width": 560,
            "platen_size_height": 560,
            "tie_bar_distance_width": 510,
            "tie_bar_distance_height": 510,
            "mold_thickness_min": 200,
            "mold_thickness_max": 450,
            "max_daylight": 750,
            "screw_diameter": 35,
            "injection_volume_max": 154,
            "machine_weight_kg": 4500,
            "status": MachineStatus.RUNNING,
            "location": "المبنى A - خط 1",
            "ideal_cycle_time_sec": 12,
        },
        {
            "name": "آلة حقن 2",
            "code": "M002",
            "model": "Mars 200",
            "manufacturer": "Haitian",
            "series": "Mars",
            "tonnage": 200,
            "clamping_force_kn": 2000,
            "platen_size_width": 650,
            "platen_size_height": 650,
            "tie_bar_distance_width": 580,
            "tie_bar_distance_height": 580,
            "mold_thickness_min": 250,
            "mold_thickness_max": 500,
            "max_daylight": 850,
            "screw_diameter": 42,
            "injection_volume_max": 235,
            "machine_weight_kg": 5800,
            "status": MachineStatus.RUNNING,
            "location": "المبنى A - خط 2",
            "ideal_cycle_time_sec": 15,
        },
        {
            "name": "آلة حقن 3",
            "code": "M003",
            "model": "Mars 250",
            "manufacturer": "Haitian",
            "series": "Mars",
            "tonnage": 250,
            "clamping_force_kn": 2500,
            "platen_size_width": 730,
            "platen_size_height": 730,
            "tie_bar_distance_width": 650,
            "tie_bar_distance_height": 650,
            "mold_thickness_min": 300,
            "mold_thickness_max": 550,
            "max_daylight": 950,
            "screw_diameter": 48,
            "injection_volume_max": 320,
            "machine_weight_kg": 7200,
            "status": MachineStatus.IDLE,
            "location": "المبنى A - خط 3",
            "ideal_cycle_time_sec": 18,
        },
        {
            "name": "آلة حقن 4",
            "code": "M004",
            "model": "Mars 300",
            "manufacturer": "Haitian",
            "series": "Mars",
            "tonnage": 300,
            "clamping_force_kn": 3000,
            "platen_size_width": 820,
            "platen_size_height": 820,
            "tie_bar_distance_width": 730,
            "tie_bar_distance_height": 730,
            "mold_thickness_min": 350,
            "mold_thickness_max": 600,
            "max_daylight": 1050,
            "screw_diameter": 55,
            "injection_volume_max": 450,
            "machine_weight_kg": 8500,
            "status": MachineStatus.MAINTENANCE,
            "location": "المبنى B - خط 1",
            "ideal_cycle_time_sec": 20,
        },
        {
            "name": "آلة حقن 5",
            "code": "M005",
            "model": "Mars 100",
            "manufacturer": "Haitian",
            "series": "Mars",
            "tonnage": 100,
            "clamping_force_kn": 1000,
            "platen_size_width": 450,
            "platen_size_height": 450,
            "tie_bar_distance_width": 400,
            "tie_bar_distance_height": 400,
            "mold_thickness_min": 150,
            "mold_thickness_max": 350,
            "max_daylight": 600,
            "screw_diameter": 28,
            "injection_volume_max": 88,
            "machine_weight_kg": 3200,
            "status": MachineStatus.IDLE,
            "location": "المبنى B - خط 2",
            "ideal_cycle_time_sec": 10,
        },
    ],
    "molds": [
        {
            "code": "MOLD001",
            "name": "غطاء زجاجة",
            "material": "PP",
            "material_code": "PP-H030",
            "length_mm": 180,
            "width_mm": 180,
            "height_mm": 250,
            "weight_kg": 85,
            "cavities": 4,
            "cavity_layout": "2x2",
            "runner_type": "cold",
            "gate_type": "pin",
            "steel_type": "P20",
            "required_tonnage": 100,
            "status": MoldStatus.ACTIVE,
        },
        {
            "code": "MOLD002",
            "name": "حاوية طع��م",
            "material": "PP",
            "material_code": "PP-T20",
            "length_mm": 220,
            "width_mm": 180,
            "height_mm": 120,
            "weight_kg": 65,
            "cavities": 1,
            "cavity_layout": "1x1",
            "runner_type": "cold",
            "gate_type": "edge",
            "steel_type": "P20",
            "required_tonnage": 150,
            "status": MoldStatus.ACTIVE,
        },
        {
            "code": "MOLD003",
            "name": "لعبة أطفال",
            "material": "ABS",
            "material_code": "ABS-757",
            "length_mm": 150,
            "width_mm": 150,
            "height_mm": 180,
            "weight_kg": 55,
            "cavities": 2,
            "cavity_layout": "2x1",
            "runner_type": "hot",
            "gate_type": "pin",
            "steel_type": "H13",
            "required_tonnage": 120,
            "status": MoldStatus.ACTIVE,
        },
        {
            "code": "MOLD004",
            "name": "إطار سيارة",
            "material": "ABS",
            "material_code": "ABS-747",
            "length_mm": 350,
            "width_mm": 280,
            "height_mm": 200,
            "weight_kg": 180,
            "cavities": 1,
            "cavity_layout": "1x1",
            "runner_type": "cold",
            "gate_type": "submarine",
            "steel_type": "S136",
            "required_tonnage": 250,
            "status": MoldStatus.IN_STORAGE,
        },
        {
            "code": "MOLD005",
            "name": "علبة أدوية",
            "material": "PVC",
            "material_code": "PVC-65",
            "length_mm": 100,
            "width_mm": 80,
            "height_mm": 150,
            "weight_kg": 35,
            "cavities": 6,
            "cavity_layout": "3x2",
            "runner_type": "cold",
            "gate_type": "film",
            "steel_type": "P20",
            "required_tonnage": 80,
            "status": MoldStatus.ACTIVE,
        },
    ],
    "rayouns": [
        {
            "name": "مبنى التخزين أ",
            "code": "RAYOUN-A",
            "description": "مبنى التخزين الرئيسي -南区",
            "capacity": 30,
        },
        {
            "name": "مبنى التخزين ب",
            "code": "RAYOUN-B",
            "description": "مبنى التخزين الفرعي -北区",
            "capacity": 25,
        },
    ],
}


async def seed_database():
    """Database seeding"""
    print("Database seeding...")
    
    # Initialize DB
    await init_db()
    
    async with async_session_maker() as session:
        # Check if already seeded
        result = await session.execute(select(User).where(User.username == "admin"))
        if result.scalar_one_or_none():
            print("Database already seeded!")
            return
        
        # Seed Users
        print("Seeding users...")
        for user_data in SEED_DATA["users"]:
            user = User(
                username=user_data["username"],
                email=user_data["email"],
                password_hash=get_password_hash(user_data["password"]),
                first_name=user_data["first_name"],
                last_name=user_data["last_name"],
                role=user_data["role"],
                department=user_data["department"],
                position=user_data["position"],
            )
            session.add(user)
        
        # Seed Machines
        print("Seeding machines...")
        for machine_data in SEED_DATA["machines"]:
            machine = Machine(**machine_data)
            session.add(machine)
        
        # Seed Molds
        print("Seeding molds...")
        for mold_data in SEED_DATA["molds"]:
            mold = Mold(**mold_data)
            session.add(mold)
        
        # Seed Rayouns (Storage Locations)
        print("Seeding rayouns...")
        for rayoun_data in SEED_DATA["rayouns"]:
            rayoun = Rayoun(**rayoun_data)
            session.add(rayoun)
        
        # Seed Productions (7 days history)
        print("Seeding productions...")
        machines = SEED_DATA["machines"]
        molds = SEED_DATA["molds"]
        
        for i in range(7):
            date = datetime.utcnow() - timedelta(days=i)
            date_str = date.strftime("%Y-%m-%d")
            
            # 3-5 productions per day
            for j in range(3):
                import random
                machine = machines[j % len(machines)]
                mold = molds[j % len(molds)]
                
                start_time = f"{date_str}T{8 + j*2}:00:00"
                end_time = f"{date_str}T{16 + j*2}:00:00"
                
                # Random quantities
                qty_produced = random.randint(500, 2000)
                qty_rejected = random.randint(5, 50)
                
                production = Production(
                    machine_id=j + 1,
                    mold_id=j + 1,
                    start_time=start_time,
                    end_time=end_time if i > 0 else None,
                    quantity_produced=qty_produced,
                    quantity_rejected=qty_rejected,
                    material_used=mold["material"],
                    material_batch=f"BATCH-{date_str}-{j+1}",
                    cycle_time=random.randint(12, 25),
                    status=ProductionStatus.COMPLETED if i > 0 else ProductionStatus.RUNNING,
                )
                session.add(production)
        
        # Commit all
        await session.commit()
        
        print("Database seeded successfully!")


if __name__ == "__main__":
    asyncio.run(seed_database())