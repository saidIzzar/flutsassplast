# 🏭 FOMS - نظام إدارة عمليات المصنع

## English | العربية

---

## 📋 الوصف | Description

**FOMS** (Factory Operations Management System) هو نظام متكامل لإدارة عمليات التصنيع في مصانع حقن البلاستيك. يوفر النظام إدارة شاملة للآلات والقوالب والإنتاج والتخزين.

FOMS is an integrated system for managing manufacturing operations in injection molding factories. It provides comprehensive management of machines, molds, production, and storage.

---

## 🛠️ التقنيات | Technologies

### Backend
| التقنية | Technology | الاستخدام | Usage |
|---------|------------|----------|-------|
| FastAPI | Python | إطار العمل | Framework |
| SQLAlchemy | ORM | قواعد البيانات | Database |
| SQLite | Database | التطوير | Development |
| PostgreSQL | Database | الإنتاج | Production |
| JWT | Authentication | المصادقة | Authentication |

### Frontend
| التقنية | Technology | الاستخدام | Usage |
|---------|------------|----------|-------|
| Flutter | Dart | إطار العمل | Framework |
| Riverpod | State | إدارة الحالة | State Management |
| Dio | HTTP | اتصالات API | API Client |
| fl_chart | Charts | الرسوم البيانية | Charts |

---

## 📁 هيكل المشروع | Project Structure

```
flutsassplast/
├── backend/                 # FastAPI Backend
│   ├── app/
│   │   ├── api/routes/     # API Endpoints
│   │   ├── core/          # Config, Security, JWT
│   │   ├── models/        # SQLAlchemy Models
│   │   ├── schemas/       # Pydantic Schemas
│   │   ├── services/      # Business Logic
│   │   └── db/            # Database Config
│   ├── requirements.txt
│   ├── docker-compose.yml
│   └── Dockerfile
│
├── frontend/               # Flutter Web
│   ├── lib/
│   │   ├── core/          # API Client, Auth, Models
│   │   ├── features/      # Screens & Features
│   │   └── shared/        # Theme & Widgets
│   └── pubspec.yaml
│
└── docker-compose.yml      # Full Stack Docker
```

---

## 🚀 التشغيل | Getting Started

### Backend - التطوير | Development

```bash
# الانتقال إلى مجلد Backend
cd backend

# إنشاء البيئة الافتراضية
python -m venv venv

# تفعيل البيئة
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate

# تثبيت المتطلبات
pip install -r requirements.txt

# تشغيل الخادم
uvicorn app.main:app --reload --port 8000
```

### Backend - Docker

```bash
# تشغيل مع PostgreSQL
docker-compose up -d postgres api
```

### Frontend - Flutter

```bash
# الانتقال إلى مجلد Frontend
cd frontend

# تثبيت المتطلبات
flutter pub get

# تشغيل التطبيق
flutter run -d chrome
```

---

## 📡 نقاط النهاية | API Endpoints

### المصادقة | Authentication
| الطريقة | Method | المسار | Endpoint | الوصف | Description |
|---------|--------|--------|----------|------|-------------|
| POST | /api/v1/auth/login | تسجيل الدخول | Login |
| POST | /api/v1/auth/register | تسجيل مستخدم جديد | Register |
| GET | /api/v1/auth/me | بيانات المستخدم الحالي | Current User |

### الآلات | Machines
| الطريقة | Method | المسار | Endpoint | الوصف | Description |
|---------|--------|--------|----------|------|-------------|
| GET | /api/v1/machines | قائمة الآلات | List Machines |
| GET | /api/v1/machines/{id} | آلة واحدة | Single Machine |
| POST | /api/v1/machines | إنشاء آلة | Create Machine |
| PATCH | /api/v1/machines/{id} | تحديث آلة | Update Machine |
| DELETE | /api/v1/machines/{id} | حذف آلة | Delete Machine |
| GET | /api/v1/machines/stats | الإحصائيات | Statistics |

### القوالب | Molds
| الطريقة | Method | المسار | Endpoint | الوصف | Description |
|---------|--------|--------|----------|------|-------------|
| GET | /api/v1/molds | قائمة القوالب | List Molds |
| GET | /api/v1/molds/{id} | قالب واحد | Single Mold |
| POST | /api/v1/molds | إنشاء قالب | Create Mold |
| PATCH | /api/v1/molds/{id} | تحديث قالب | Update Mold |
| GET | /api/v1/molds/{id}/compatibility | التوافق | Compatibility |

### الإنتاج | Production
| الطريقة | Method | المسار | Endpoint | الوصف | Description |
|---------|--------|--------|----------|------|-------------|
| GET | /api/v1/production | قائمة الإنتاج | List Production |
| POST | /api/v1/production/start | بدء إنتاج | Start Production |
| POST | /api/v1/production/{id}/stop | إيقاف إنتاج | Stop Production |
| GET | /api/v1/production/running | الإنتاج النشط | Running |
| GET | /api/v1/production/stats | الإحصائيات | Statistics |

### التخزين | Storage
| الطريقة | Method | المسار | Endpoint | الوصف | Description |
|---------|--------|--------|----------|------|-------------|
| GET | /api/v1/storage/rayouns | المناطق | Rayouns |
| POST | /api/v1/storage/rayouns | إنشاء منطقة | Create Rayoun |
| GET | /api/v1/storage/boxes | الصناديق | Boxes |
| POST | /api/v1/storage/boxes | إنشاء صندوق | Create Box |
| POST | /api/v1/storage/molds/move | نقل قالب | Move Mold |

---

## 🔐 تسجيل الدخول الأول | First Login

1. قم بتشغيل الخادم | Start the server
2. افتح المتصفح | Open browser: `http://localhost:8000/docs`
3. أنشئ مستخدم جديد من لوحة Swagger | Create new user via Swagger UI
   - `POST /api/v1/auth/register`
   - أو استخدم الأدوات | Or use tools

---

## 🔧 محرك التوافق | Compatibility Engine

المحرك يتحقق من:
- قوة الضغط (Tonnage): قوة الآلة ≥ قوة القالب
- التوافق الفيزيائي: أبعاد القالب تناسب الآلة
- الكفاءة: حالة الآلة ووقت الدورة

The engine checks:
- Tonnage: Machine tonnage ≥ Mold required tonnage
- Physical Fit: Mold dimensions fit the machine
- Efficiency: Machine status and cycle time

---

## 🐳 Docker - الإنتاج | Production

```bash
# تشغيل كامل النظام
docker-compose up -d

# إيقاف النظام
docker-compose down
```

---

## 📄 الرخصة | License

MIT License

---

## 👤 المطور | Developer

نظام FOMS - Factory Operations Management System
