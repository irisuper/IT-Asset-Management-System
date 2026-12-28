# IT Asset Management System

> **Language**: [English](#) | [中文](README_zh-CN.md)

An enterprise-grade IT asset lifecycle and warehouse inventory management platform. Built with React 18 and FastAPI, featuring Excel bulk import, barcode scanning, role-based access control, operation auditing, and low-stock alerts.

> React 18 + FastAPI + PostgreSQL

- [📌 Project Overview](#-project-overview)
- [🎯 Problem](#-problem)
- [🛠️ Technologies](#️-technologies)
- [✨ Key Features](#-key-features)
- [🖥️ Screenshots](#️-screenshots)
- [🏗️ Architecture](#️-architecture)
- [🔐 Security Considerations](#-security-considerations)
- [📖 Documentation](#-documentation)
- [🚀 Deployment](#-deployment)

## 📌 Project Overview

IT Asset Management System centralizes management of enterprise IT fixed assets, warehouse parts, and asset return workflows, providing IT helpdesk, asset administrators, and read-only users with a unified data portal and traceable operation records.

| Aspect | Description |
|---|---|
| Scope | Desktops, laptops, tablets, peripherals, tools, and office supplies |
| Lifecycle | Purchase → Stock-in → Assignment → Maintenance → Return → Idle/Retired |
| Users | IT helpdesk, system administrators, auditors, and read-only users |
| UI Language | Simplified Chinese |
| Database | PostgreSQL; SQLite supported for development |
| Deployment | Frontend-backend separation, deployable on Windows local or LAN |

## 🎯 Problem

Traditional Excel ledgers and scattered registration methods often lead to:

- Asset tags, users, locations, and statuses are scattered, making it difficult to obtain reliable real-time inventory.
- Asset assignment, maintenance, return, and retirement lack complete workflows, making historical accountability difficult to trace.
- Mixing fixed assets and consumable parts leads to discrepancies between book quantities and actual inventory.
- Bulk data entry relies on manual copying, making duplicate assets, invalid fields, and format errors difficult to detect promptly.
- Unclear permission boundaries between administrators, helpdesk, and auditors; sensitive operations lack audit records.

This project centralizes asset and warehouse data into a queryable, auditable system through unified data models, status management, inventory alerts, bulk import, and operation logs.

## 🛠️ Technologies

| Layer | Technology |
|---|---|
| Frontend | React 18, React Router 7, Axios, Tailwind CSS 4, Lucide React |
| Build & Test | Vite 5, Vitest, Testing Library |
| Barcode & Excel | ZXing, SheetJS, Pandas, OpenPyXL |
| Backend | Python 3.10+, FastAPI, Uvicorn, Pydantic v2 |
| Data | SQLAlchemy 2.0, PostgreSQL, SQLite (dev support) |
| Authentication | JWT (python-jose), bcrypt |
| Configuration | `.env`, python-dotenv |

## ✨ Key Features

- **Fixed Asset Management**: Unified maintenance of asset tags, serial numbers, fixed asset numbers, brands, models, employees, departments, locations, and network information.
- **Lifecycle Tracking**: Supports statuses such as "Idle," "In Use," "Under Repair," and "Retired," and retains asset operation and hostname change history.
- **Warehouse Inventory Management**: Manage display devices, audio equipment, phones, input devices, storage devices, cables, tools, and office supplies.
- **Inventory Alerts & Records**: Configure minimum inventory thresholds, record stock-in, issuance, and part replacement/addition operations.
- **Excel Bulk Import**: Provides mapping, validation, preview, and result report workflows, reducing bulk data entry costs.
- **Scan Workstation**: Identify serial numbers via camera or barcode scanner, assisting with quick query, creation, and stock-in.
- **Return Management**: Track resignation returns, equipment replacements, pending returns, and completed returns.
- **Statistical Dashboard**: Display asset status, category, brand, department, location, and warehouse inventory distribution.
- **Master Data Management**: Support brands, office locations, warehouse locations, and two-level department structures.
- **User & Audit**: Provide `admin`, `helpdesk`, and `readonly` roles with key operation logs.

## 🖥️ Screenshots

### Dashboard

Core metrics such as asset status, category, brand, and location are centrally displayed.

![Asset Statistics Dashboard](docs/dashboard.png)

### Asset Management

The asset detail page centrally displays basic information, assignment information, network configuration, and operation history.

![Fixed Asset Details](docs/assets-detail-page.png)

The return module supports business scenarios such as pending, completed, and historical records.

![Asset Return Management](docs/assets-return.png)

<details>
<summary>View more return process screenshots</summary>

![Asset Return Processing](docs/assets-return2.png)

![Asset Return History](docs/assets-return3.png)

</details>

### Excel Import

Excel import and scan workstation are used for bulk data entry, serial number recognition, and quick stock-in.

![Scan and Bulk Entry Workstation](docs/scan-workstation.png)

![Bulk Entry Operation Interface](docs/scan-workstation2.png)

### Warehouse

The warehouse dashboard displays inventory scale, category distribution, and low-stock status.

![Warehouse Statistics Dashboard](docs/warehouse-dashboard.png)

Parts and consumables are managed by business category.

![Warehouse Peripherals Management](docs/warehouse-peripherals.png)

<details>
<summary>View more warehouse and master data screenshots</summary>

![Idle Asset Management](docs/warehouse-idle-items.png)

![Retired Asset Management](docs/warehouse-abandon-assets.png)

![Department Hierarchy Management](docs/department-management.png)

![Office Location Management](docs/office-locations.png)

</details>

## 🏗️ Architecture

```mermaid
flowchart LR
    U[Browser / LAN Users] --> F[React SPA<br/>Vite + Tailwind CSS]
    F -->|Axios + JWT| A[FastAPI REST API]
    A --> S[Business Services<br/>Assets / Warehouse / Returns / Import]
    S --> O[SQLAlchemy ORM]
    O --> D[(PostgreSQL)]
    A --> X[Excel / Barcode Processing]
    A --> L[Operation & Asset Logs]
```

The project adopts a frontend-backend separated monorepo structure:

```text
├── backend/                  # FastAPI API, ORM, auth, import, and ops scripts
│   ├── main.py               # Asset, warehouse, return, and master data APIs
│   ├── auth_routes.py        # Login, user, and password APIs
│   ├── models.py             # SQLAlchemy data models
│   ├── import_v2/            # Excel import pipeline, validation, and reports
│   └── seed_demo_data.py     # Repeatable demo data script
├── frontend/                 # React single-page application
│   └── src/components/       # Dashboard, asset, warehouse, return, and system management pages
├── docs/                     # README UI screenshots
├── DEPLOYMENT_GUIDE.md       # Deployment and troubleshooting
└── LAN_ACCESS_GUIDE.md       # LAN access configuration
```

The backend provides data via REST API; the frontend uses Axios with JWT to call APIs. SQLAlchemy handles persistence, and business write operations generate asset logs or system operation logs. All business timestamps are stored as timezone-naive datetimes in China timezone (UTC+8).

## 🔐 Security Considerations

**⚠️ Default Password Security Warning**: The demo environment uses the default administrator account `admin / admin123`. This is a **publicly known default credential** and must be changed immediately after first login. For production deployment, make sure to change the default password before exposing the system to any network. Do not continue using `admin123` in any network environment.

The system has implemented the following basic security controls:

- JWT authentication and role-based API access control.
- bcrypt password hashing; plaintext passwords are not stored.
- Password expiration after 90 days for non-administrators, forced password change on first login, and password history check.
- Key create/update/delete operations record user, resource, and timestamp for audit trails.
- Asset deletion requires administrator permissions and a deletion reason, with deletion records preserved.
- The system always retains at least one active administrator account.

Before production deployment, complete the following:

1. Change the default administrator password; do not continue using `admin123` in production.
2. Configure `SECRET_KEY` with a random long string; do not commit real `.env` files.
3. Use a least-privilege database account and regularly back up PostgreSQL data.
4. Enable HTTPS via Nginx, IIS, or other reverse proxies; do not directly expose the dev server.
5. Open only necessary ports and limit CORS and LAN access by actual domain/IP.

## 📖 Documentation

- [Deployment and Troubleshooting Guide](DEPLOYMENT_GUIDE.md): Environment setup, initial deployment, migration, testing, and common issues.
- [LAN Access Guide](LAN_ACCESS_GUIDE.md): LAN addresses, ports, and Windows firewall configuration.
- [FastAPI Online API Documentation](http://localhost:8000/docs): OpenAPI/Swagger UI accessible after backend startup.

## 🚀 Deployment

### Prerequisites

- Python 3.10+
- Node.js 18+
- PostgreSQL 12+
- Windows 10/11 or Windows Server

### 1. Create Database

```sql
CREATE DATABASE it_assets;
```

### 2. Configure Environment Variables

```bat
copy backend\.env.example backend\.env
copy frontend\.env.example frontend\.env
```

Edit `backend/.env`:

```env
DATABASE_URL=postgresql+psycopg://postgres:your_password@localhost:5432/it_assets
SECRET_KEY=please_replace_with_a_random_long_key
```

For local development, configure `frontend/.env`:

```env
VITE_API_URL=http://localhost:8000
```

### 3. Install Dependencies and Initialize

```bat
cd backend
pip install -r requirements.txt
python init_admin.py

cd ..\frontend
npm install
```

To load repeatable demo data:

```bat
cd /d backend
python seed_demo_data.py
```

### 4. Start System

In the project root directory:

```bat
start_system.bat
```

Or start separately:

```bat
backend\start_backend.bat
start_frontend.bat
```

| Service | Address |
|---|---|
| Web UI | http://localhost:5173 |
| REST API | http://localhost:8000 |
| API Docs | http://localhost:8000/docs |

First initialization creates the default administrator `admin / admin123`. Please change the password immediately after login. For complete deployment, migration, and troubleshooting steps, refer to the [Deployment and Troubleshooting Guide](DEPLOYMENT_GUIDE.md).
