# ═══════════════════════════════════════════════════════════════
# FOMS - تصدير المخططات
# Schemas Export
# ═══════════════════════════════════════════════════════════════

from app.schemas.auth import (
    LoginRequest,
    TokenResponse,
    UserCreate,
    UserResponse,
    UserUpdate,
)
from app.schemas.machine import (
    MachineCreate,
    MachineUpdate,
    MachineResponse,
    MachineListResponse,
    MachineStats,
)
from app.schemas.mold import (
    MoldCreate,
    MoldUpdate,
    MoldResponse,
    MoldListResponse,
    MoldStats,
)
from app.schemas.production import (
    ProductionStart,
    ProductionStop,
    ProductionUpdate,
    ProductionResponse,
    ProductionListResponse,
    ProductionStats,
)
from app.schemas.storage import (
    RayounCreate,
    RayounUpdate,
    RayounResponse,
    RayounWithBoxes,
    BoxCreate,
    BoxUpdate,
    BoxResponse,
    BoxWithMolds,
    StorageMoveRequest,
)

__all__ = [
    # Auth
    "LoginRequest",
    "TokenResponse",
    "UserCreate",
    "UserResponse",
    "UserUpdate",
    # Machine
    "MachineCreate",
    "MachineUpdate",
    "MachineResponse",
    "MachineListResponse",
    "MachineStats",
    # Mold
    "MoldCreate",
    "MoldUpdate",
    "MoldResponse",
    "MoldListResponse",
    "MoldStats",
    # Production
    "ProductionStart",
    "ProductionStop",
    "ProductionUpdate",
    "ProductionResponse",
    "ProductionListResponse",
    "ProductionStats",
    # Storage
    "RayounCreate",
    "RayounUpdate",
    "RayounResponse",
    "RayounWithBoxes",
    "BoxCreate",
    "BoxUpdate",
    "BoxResponse",
    "BoxWithMolds",
    "StorageMoveRequest",
]