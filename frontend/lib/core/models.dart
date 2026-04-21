/// FOMS - Models
/// نظام إدارة عمليات المصنع - نماذج البيانات
///这小子: Data Models

/// Machine Model
class Machine {
  final int id;
  final String name;
  final String? code;
  final String? model;
  final int tonnage;
  final String status;
  final String location;
  final int branchId;
  final String? notes;
  final String isActive;

  Machine({
    required this.id,
    required this.name,
    this.code,
    this.model,
    this.tonnage = 0,
    this.status = 'idle',
    this.location = '',
    this.branchId = 0,
    this.notes,
    this.isActive = 'true',
  });

  factory Machine.fromJson(Map<String, dynamic> json) {
    return Machine(
      id: json['id'] as int,
      name: json['name'] as String,
      code: json['code'] as String?,
      model: json['model'] as String?,
      tonnage: json['tonnage'] as int? ?? 0,
      status: json['status'] as String? ?? 'idle',
      location: json['location'] as String? ?? '',
      branchId: json['branch_id'] as int? ?? 0,
      notes: json['notes'] as String?,
      isActive: json['is_active'] as String? ?? 'true',
    );
  }

  Map<String, dynamic> toJson() => {
        'id': id,
        'name': name,
        'code': code,
        'model': model,
        'tonnage': tonnage,
        'status': status,
        'location': location,
        'branch_id': branchId,
        'notes': notes,
        'is_active': isActive,
      };

  bool get isRunning => status == 'running';
  bool get isIdle => status == 'idle';
  bool get isMaintenance => status == 'maintenance';
}

/// Mold Model
class Mold {
  final int id;
  final String code;
  final String name;
  final String material;
  final int cavities;
  final int requiredTonnage;
  final String status;
  final int totalCycles;
  final String? lastUsed;
  final int? locationId;
  final int? boxId;
  final String? notes;
  final String isActive;

  Mold({
    required this.id,
    required this.code,
    this.name = '',
    this.material = '',
    this.cavities = 1,
    this.requiredTonnage = 0,
    this.status = 'active',
    this.totalCycles = 0,
    this.lastUsed,
    this.locationId,
    this.boxId,
    this.notes,
    this.isActive = 'true',
  });

  factory Mold.fromJson(Map<String, dynamic> json) {
    return Mold(
      id: json['id'] as int,
      code: json['code'] as String,
      name: json['name'] as String? ?? '',
      material: json['material'] as String? ?? '',
      cavities: json['cavities'] as int? ?? 1,
      requiredTonnage: json['required_tonnage'] as int? ?? 0,
      status: json['status'] as String? ?? 'active',
      totalCycles: json['total_cycles'] as int? ?? 0,
      lastUsed: json['last_used'] as String?,
      locationId: json['location_id'] as int?,
      boxId: json['box_id'] as int?,
      notes: json['notes'] as String?,
      isActive: json['is_active'] as String? ?? 'true',
    );
  }

  Map<String, dynamic> toJson() => {
        'id': id,
        'code': code,
        'name': name,
        'material': material,
        'cavities': cavities,
        'required_tonnage': requiredTonnage,
        'status': status,
        'total_cycles': totalCycles,
        'last_used': lastUsed,
        'location_id': locationId,
        'box_id': boxId,
        'notes': notes,
        'is_active': isActive,
      };

  bool get isActiveStatus => status == 'active';
  bool get isInStorage => status == 'in_storage';
}

/// Production Model
class Production {
  final int id;
  final int machineId;
  final int? moldId;
  final int? operatorId;
  final String operatorName;
  final String startTime;
  final String? endTime;
  final int quantityProduced;
  final int quantityRejected;
  final String materialUsed;
  final double injectionTemp;
  final double cycleTime;
  final String status;
  final String? notes;

  Production({
    required this.id,
    required this.machineId,
    this.moldId,
    this.operatorId,
    this.operatorName = '',
    required this.startTime,
    this.endTime,
    this.quantityProduced = 0,
    this.quantityRejected = 0,
    this.materialUsed = '',
    this.injectionTemp = 220,
    this.cycleTime = 30,
    this.status = 'running',
    this.notes,
  });

  factory Production.fromJson(Map<String, dynamic> json) {
    return Production(
      id: json['id'] as int,
      machineId: json['machine_id'] as int,
      moldId: json['mold_id'] as int?,
      operatorId: json['operator_id'] as int?,
      operatorName: json['operator_name'] as String? ?? '',
      startTime: json['start_time'] as String,
      endTime: json['end_time'] as String?,
      quantityProduced: json['quantity_produced'] as int? ?? 0,
      quantityRejected: json['quantity_rejected'] as int? ?? 0,
      materialUsed: json['material_used'] as String? ?? '',
      injectionTemp: (json['injection_temp'] as num?)?.toDouble() ?? 220,
      cycleTime: (json['cycle_time'] as num?)?.toDouble() ?? 30,
      status: json['status'] as String? ?? 'running',
      notes: json['notes'] as String?,
    );
  }

  bool get isRunning => status == 'running';
}

/// Storage Models
class Rayoun {
  final int id;
  final String name;
  final String code;
  final String description;
  final int capacity;
  final int currentCount;
  final String isActive;

  Rayoun({
    required this.id,
    required this.name,
    required this.code,
    this.description = '',
    this.capacity = 30,
    this.currentCount = 0,
    this.isActive = 'true',
  });

  factory Rayoun.fromJson(Map<String, dynamic> json) {
    return Rayoun(
      id: json['id'] as int,
      name: json['name'] as String,
      code: json['code'] as String,
      description: json['description'] as String? ?? '',
      capacity: json['capacity'] as int? ?? 30,
      currentCount: json['current_count'] as int? ?? 0,
      isActive: json['is_active'] as String? ?? 'true',
    );
  }
}

class Box {
  final int id;
  final int rayounId;
  final String code;
  final String label;
  final int capacity;
  final int currentCount;
  final int row;
  final int column;
  final String isActive;

  Box({
    required this.id,
    required this.rayounId,
    required this.code,
    this.label = '',
    this.capacity = 6,
    this.currentCount = 0,
    this.row = 1,
    this.column = 1,
    this.isActive = 'true',
  });

  factory Box.fromJson(Map<String, dynamic> json) {
    return Box(
      id: json['id'] as int,
      rayounId: json['rayoun_id'] as int,
      code: json['code'] as String,
      label: json['label'] as String? ?? '',
      capacity: json['capacity'] as int? ?? 6,
      currentCount: json['current_count'] as int? ?? 0,
      row: json['row'] as int? ?? 1,
      column: json['column'] as int? ?? 1,
      isActive: json['is_active'] as String? ?? 'true',
    );
  }
}