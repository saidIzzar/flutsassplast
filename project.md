# Implementation Plan: FOMS to SaaS Platform Upgrade

This plan outlines the steps to build the SaaS version of the Factory Operations Management System (FOMS), transitioning from a basic setup to a robust, scalable architecture.

## 🏗️ Project Structure

Since the current workspace is empty, I will initialize the following structure:

```text
flutsassplast/
├── backend/                # FastAPI Application
│   ├── app/
│   │   ├── api/            # API Endpoints (v1)
│   │   ├── core/           # Config, Security, Middleware
│   │   ├── models/         # SQLAlchemy Models
│   │   ├── schemas/        # Pydantic Schemas
│   │   ├── db/             # Session, Base
│   │   └── services/       # Business Logic (Compatibility Engine)
│   ├── tests/
│   └── alembic/            # Migrations (for PostgreSQL compatibility)
├── frontend/               # Flutter Web Application
│   ├── lib/
│   │   ├── core/           # Auth, API Client, Riverpod Config
│   │   ├── features/       # Feature-based logic and UI
│   │   ├── shared/         # Reusable widgets and themes
│   │   └── main.dart
│   └── pubspec.yaml
└── docker-compose.yml      # For local dev (FastAPI + PostgreSQL)
```

---

## 🚀 Phases

### Phase 1: Backend Architecture (FastAPI)
*   **Step 1.1**: Initialize FastAPI project with `AuthMiddleware`.
*   **Step 1.2**: Implement SQLAlchemy models for Machines, Molds, Production, and Rayouns (Location Hierarchy).
*   **Step 1.3**: Create Pydantic schemas for request/response validation.
*   **Step 1.4**: Implement CRUD endpoints and specialized routes:
    *   `GET /api/v1/rayouns/tree` (Recursive CTE).
    *   `POST /api/v1/production/start`.
    *   `GET /api/v1/dashboard/stats`.
*   **Step 1.5**: Data seeding (5 machines, 5 molds, 7 days of history, 2 buildings).

### Phase 2: Compatibility Engine
*   **Step 2.1**: Implement the logic: Machine Tonnage ≥ Mold Required Tonnage.
*   **Step 2.2**: Implement `GET /api/v1/machines/suggest?mold_id={id}`.
*   **Step 2.3**: Logic for "Best Match" (smallest sufficient tonnage).

### Phase 3: Frontend Foundation (Flutter Web + Riverpod)
*   **Step 3.1**: Initialize Flutter Web project.
*   **Step 3.2**: Setup Core directory: Dio client with JWT interceptor, Riverpod providers.
*   **Step 3.3**: Implement Responsive Admin UI with Sidebar and Top Bar.
*   **Step 3.4**: Setup Theme (Premium Dark Mode).

### Phase 4: Dashboard & Analytics
*   **Step 4.1**: Integrate `fl_chart`.
*   **Step 4.2**: Implement Production Bar Chart (last 7 days).
*   **Step 4.3**: Implement Machine Utilization Donut Chart.
*   **Step 4.4**: Implement Defect Rate Line Chart.

### Phase 5: Smart Features (Production Workflow)
*   **Step 5.1**: Build the "Select Mold → Suggest Machine" workflow.
*   **Step 5.2**: Implement the Production Start form with auto-filled suggestions.
*   **Step 5.3**: Real-time status updates for Machines (Active/Idle/Maintenance).

### Phase 6: UX, Error Handling & Polish
*   **Step 6.1**: Implement global loading states via Riverpod.
*   **Step 6.2**: Add Dio interceptors for global error handling (Toasts/Retries).
*   **Step 6.3**: Final UI polish (Animations, Hover effects).

### Phase 7: Validation
*   **Step 7.1**: Verify login/auth flow.
*   **Step 7.2**: Verify compatibility engine logic.
*   **Step 7.3**: Ensure zero hardcoded data in the frontend.

### Phase 8: SaaS Scalability
*   **Step 8.1**: Ensure PostgreSQL compatibility.
*   **Step 8.2**: Extract configuration to Environment Variables.

---

## 🛠️ Next Steps
1.  **Approval**: Confirm if this structure and phase breakdown meet your expectations.
2.  **Phase 1 Initiation**: Once approved, I will begin by setting up the FastAPI backend environment.

---

# خطة التنفيذ: ترقية نظام إدارة العمليات الصناعية إلى منصة برمجية كخدمة (SaaS)

تصف هذه الخطوات المطلوبة لبناء النسخة البرمجية كخدمة من نظام إدارة العمليات الصناعية (FOMS)، بالانتقال من إعداد أساسي إلى بنية متينة وقابلة للتوسع.

## 🏗️ الهيكل التنظيمي

بما أن مساحة العمل فارغة، سأقوم بتهيئة الهيكل التالي:

```text
flutsassplast/
├── backend/                # تطبيق FastAPI
│   ├── app/
│   │   ├── api/            # نقاط النهاية (الإصدار 1)
│   │   ├── core/           # الإعدادات، الأمان، الوسيط
│   │   ├── models/         # نماذج SQLAlchemy
│   │   ├── schemas/        # مخطط Pydantic
│   │   ├── db/             # الجلسة، القاعدة
│   │   └── services/       # منطق الأعمال (محرك التوافق)
│   ├── tests/
│   └── alembic/            # الترحيلات (لتوافق PostgreSQL)
├── frontend/               # تطبيق Flutter ويب
│   ├── lib/
│   │   ├── core/           # المصادقة، عميل API، إعدادات Riverpod
│   │   ├── features/       # المنطق والواجهة المبنية على الميزات
│   │   ├── shared/         # الأدوات القابلة لإعادة الاستخدام والسمة
│   │   └── main.dart
│   └── pubspec.yaml
└── docker-compose.yml      # للتطوير المحلي (FastAPI + PostgreSQL)
```

---

## 🚀 المراحل

### المرحلة 1: بنية الخادم (FastAPI)
*   **الخطوة 1.1**: تهيئة مشروع FastAPI مع `AuthMiddleware`.
*   **الخطوة 1.2**: تنفيذ نماذج SQLAlchemy للآلات، القوالب، الإنتاج، وRayouns (الهيكل الهرمي للموقع).
*   **الخطوة 1.3**: إنشاء مخططات Pydantic للتحقق من صحة الطلب والاستجابة.
*   **الخطوة 1.4**: تنفيذ نقاط النهاية CRUD والمسارات المتخصصة:
    *   `GET /api/v1/rayouns/tree` (Recursive CTE)
    *   `POST /api/v1/production/start`
    *   `GET /api/v1/dashboard/stats`
*   **الخطوة 1.5**: بذل البيانات (5 آلات، 5 قوالب، 7 أيام من السجل، مبنيان).

### المرحلة 2: محرك التوافق
*   **الخطوة 2.1**: تنفيذ المنطق: سعة الآلة ≥ سعة القالب المطلوبة.
*   **الخطوة 2.2**: تنفيذ `GET /api/v1/machines/suggest?mold_id={id}`.
*   **الخطوة 2.3**: منطق "أفضل تطابق" (أصغر سعة كافية).

### المرحلة 3: أساس фронت إند (Flutter ويب + Riverpod)
*   **الخطوة 3.1**: تهيئة مشروع Flutter ويب.
*   **الخطوة 3.2**: إعداد مجلد Core: عميل Dio مع interceptor JWT، مزودي Riverpod.
*   **الخطوة 3.3**: تنفيذ واجهة إدارة متجاوبة مع Sidebar وTop Bar.
*   **الخطوة 3.4**: إعداد السمة (Dark Mode متميز).

### المرحلة 4: لوحة البيانات والتحليلات
*   **Step 4.1**: ربط `fl_chart`.
*   **Step 4.2**: تنفيذ مخطط شريطي للإنتاج (آخر 7 أيام).
*   **Step 4.3**: تنفيذ مخطط دائري لاستخدام الآلات.
*   **Step 4.4**: تنفيذ مخطط خطي لمعدل العيوب.

### المرحلة 5: الميزات الذكية (سير عمل الإنتاج)
*   **Step 5.1**: بناء سير عمل "اختر القالب → اقترح الآلة".
*   **Step 5.2**: تنفيذ نموذج بدء الإنتاج مع اقتراحات ملء تلقائي.
*   **Step 5.3**: تحديثات حالة الآلات في الوقت الفعلي (نشط/خامل/صيانة).

### المرحلة 6: تجربة المستخدم، معالجة الأخطاء والتشطيب
*   **Step 6.1**: تنفيذ حالات التحميل العامة عبر Riverpod.
*   **Step 6.2**: إضافة interceptors Dio لمعالجة الأخطاء العامة (الإشعارات/إعادة المحاولة).
*   **Step 6.3**: التشطيب النهائي للواجهة (الرسوم المتحركة، تأثيرات التحويم).

### المرحلة 7: التحقق
*   **Step 7.1**: التحقق من سير عمل المصادقة/login.
*   **Step 7.2**: التحقق من منطق محرك التوافق.
*   **Step 7.3**: ضمان عدم وجود بيانات ثابتة في фронت إند.

### المرحلة 8: قابلية التوسع للبرمجيات كخدمة
*   **Step 8.1**: ضمان التوافق مع PostgreSQL.
*   **Step 8.2**: استخراج الإعدادات إلى متغيرات البيئة.

---

## 🛠️ الخطوات التالية
1.  **الموافقة**: تأكيد ما إذا كان هذا الهيكل وانقسامالمراحل يلبي توقعاتكم.
2.  **بدء المرحلة 1**: بمجرد الموافقة، سأبدأ بإعداد بيئة الخادم الخلفي FastAPI.