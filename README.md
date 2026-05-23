# KOBİ AI — Intelligent 2-Stage OCR Service

An enterprise-grade, highly dynamic, and intelligent 2-stage Document OCR & Information Extraction Service built for Turkish SME (KOBİ) operations. Powered by **Google Gemini API** (`gemini-2.5-flash` or newer) and **FastAPI**, it allows automatic classification of any commercial document (invoices, vehicle reports, payrolls, bank slips, tax records, etc.) and extracts exactly the fields required by the destination databases with zero-shot generalization.

---

## 🌟 Core Features

- **🧠 Multimodal 2-Stage Pipeline**: 
  - **Stage 1 (Classification)**: Zero-shot classification of document images/PDFs into predefined commercial categories with confidence scores and explainable reasoning.
  - **Stage 2 (Structured Extraction)**: Deep field extraction customized dynamically for the classified category, strictly conforming to defined JSON schemas.
- **⚙️ Dynamic Configuration & Target Schema Definition**: All document types, their target tables (`target_tables`), and their schema layouts (types like `date`, `decimal`, `enum`, lists, etc.) are declared centrally in `ocr_extraction_map.json`. The engine dynamically formats these maps into structured LLM prompts.
- **🧹 Data Normalization & Validation**:
  - Automatically formats all dates into standard `YYYY-MM-DD` ISO format.
  - Standardizes currency and decimals (e.g. `12500.00`).
  - Ensures robust parsing of arrays and nested items.
  - Returns `null` safely for missing fields instead of throwing errors.
- **⚡ High-Performance FastAPI Backend**: Fully async endpoint execution, comprehensive CORS support, and automatic API documentation.

---

## 🏗️ Architecture & Processing Workflow

The diagram below represents how an incoming document is processed asynchronously through the 2-stage Gemini pipeline:

```mermaid
graph TD
    A[Client Uploads Document] --> B[FastAPI Endpoint]
    B --> C{Stage 1: Classification}
    C -->|Upload Doc + Prompt| D[Gemini LLM]
    D -->|Classification Result JSON| E{Is Document Supported?}
    E -->|No| F[Return Classification + Extraction: null]
    E -->|Yes| G[Load Specific Schema from Map]
    G --> H{Stage 2: Structured Field Extraction}
    H -->|Upload Doc + Dynamic Prompt| I[Gemini LLM]
    I -->|Highly Detailed Field JSON| J[FastAPI Response Formatter]
    J --> K[Return Pydantic Validated JSON Response]
```

---

## 📂 Project Structure

```bash
kobi-ai-asistanv1/
├── ocr_extraction_map.json  # ⚙️ Central config mapping document types, fields & schemas
├── ocr_service/
│   ├── .env.example         # 📄 Example environment configuration
│   ├── config.py            # 🔌 Configuration loader (.env & extraction map mapping)
│   ├── gemini_client.py     # 🤖 Stage 1 & Stage 2 Gemini interaction controller
│   ├── main.py              # 🚀 FastAPI application entrypoint & API endpoints
│   ├── prompts.py           # 📝 System instructions & template prompts for Gemini
│   ├── requirements.txt     # 📦 Python project dependencies
│   └── schemas.py           # 🛡️ Pydantic models for API request/response validation
└── README.md                # 📘 Project documentation (English)
```

---

## 📊 Predefined Document Types (`ocr_extraction_map.json`)

The service supports 15 highly specialized Turkish SME document categories out-of-the-box:

| Category Key | Document Label | Target Database Tables (`target_tables`) | Primary Fields Extracted |
| :--- | :--- | :--- | :--- |
| `vehicle_purchase_invoice` | Vehicle Purchase Invoice | `vehicles`, `vehicle_purchases`, `suppliers` | Invoice info, Buyer/Seller specs, Vehicle VIN, total values, payments |
| `vehicle_sales_invoice` | Vehicle Sales Invoice | `vehicle_sales`, `customers`, `accounts_receivable` | Invoice details, Buyer details, Vehicle specs, Financial totals, Warranty |
| `paint_bodywork_invoice`| Paint / Bodywork Invoice | `vehicle_expenses` | Service shop, Vehicle plate, Line items (labor, material cost), Totals |
| `spare_parts_invoice` | Spare Parts Invoice | `vehicle_expenses` | Supplier details, Spare part line items (OEM numbers, prices), Totals |
| `mechanical_maintenance_invoice`| Mechanical / Maintenance Invoice| `vehicle_expenses` | Service center, maintenance line items, parts, labor, total costs |
| `appraisal_report` | Appraisal Report | `vehicles` | Report metadata, Panel conditions (accident/paint specs), Mechanical, Tyres |
| `rent_invoice` | Rent Invoice / Receipt | `general_expenses` | Landlord info, rent period, stopage rate, base rent, KDV, Grand total |
| `utility_invoice` | Electricity / Water / Natural Gas Invoice | `general_expenses` | Subscriber metadata, energy type, consumption metrics (kWh/m³), taxes |
| `payroll_slip` | Payroll Slip | `payroll_records`, `employees` | Period, Employee personal info, Earnings, Deductions (SGK, Taxes), Employer costs |
| `bank_receipt` | Bank Receipt / Account Statement | `bank_transactions`, `bank_accounts` | Bank details, transaction type (EFT, POS, EFT), sender/receiver IBANs |
| `advertising_invoice` | Advertising / Listing Invoice | `general_expenses` | Platform (sahibinden, Google Ads), service items, durations, payment totals |
| `notary_contract` | Notary Sales Contract | `vehicle_purchases`, `vehicle_sales`, `vehicles` | Notary records, Seller/Buyer TCs, Vehicle data, sales value, notary fees |
| `insurance_policy` | Car Insurance / Traffic Insurance Policy | `vehicle_expenses`, `vehicles` | Policy number, company, duration dates, vehicle details, premiums |
| `inspection_document` | Vehicle Inspection Certificate | `vehicles`, `vehicle_expenses` | Inspection center, date, results (pass/fail), visual/brake controls, cost |
| `tax_declaration` | Tax Declaration / Accrual | `tax_records` | Tax type (KDV, Muhtasar), period, tax base, due taxes, due dates |

---

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.10+
- Gemini API Key from Google AI Studio.

### Step-by-Step Installation

1. **Clone the Repository** (if not already cloned):
   ```bash
   git clone <repository_url>
   cd kobi-ai-asistanv1
   ```

2. **Create and Activate a Virtual Environment**:
   ```bash
   # On macOS/Linux:
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r ocr_service/requirements.txt
   ```

4. **Setup Environment Variables**:
   Copy `.env.example` to `.env` inside the `ocr_service` directory:
   ```bash
   cp ocr_service/.env.example ocr_service/.env
   ```
   Open `ocr_service/.env` and insert your Gemini API Key:
   ```env
   GEMINI_API_KEY=your_actual_gemini_api_key_here
   GEMINI_MODEL=gemini-2.5-flash
   MAX_FILE_SIZE_MB=20
   ```

---

## 🚀 Running the Service

Start the FastAPI server using `uvicorn`:

```bash
cd ocr_service
uvicorn main:app --host 0.0.0.0 --port 8001 --reload
```

Once running, the interactive Swagger documentation will be available at:
- **Swagger UI**: [http://localhost:8001/docs](http://localhost:8001/docs)
- **ReDoc**: [http://localhost:8001/redoc](http://localhost:8001/redoc)

---

## 📡 API Endpoints Documentation

### 1. Health Check
- **Endpoint**: `GET /health`
- **Description**: Verifies API availability and returns the total count of loaded document configurations.
- **Response**:
  ```json
  {
    "status": "ok",
    "document_types": 15
  }
  ```

---

### 2. Supported Document Types
- **Endpoint**: `GET /document-types`
- **Description**: Returns all supported document types along with their English labels.
- **Response**:
  ```json
  [
    {
      "key": "vehicle_purchase_invoice",
      "label": "Vehicle Purchase Invoice"
    },
    {
      "key": "payroll_slip",
      "label": "Payroll Slip"
    }
  ]
  ```

---

### 3. Stage-1 Only: Document Classification
- **Endpoint**: `POST /classify`
- **Content-Type**: `multipart/form-data`
- **Parameters**: 
  - `file`: Document File (PDF, PNG, JPG, JPEG, WEBP, etc.)
- **Description**: Analyzes the visual content of the file and decides which supported category it belongs to, without performing detailed data extraction.
- **Response**:
  ```json
  {
    "success": true,
    "classification": {
      "document_type": "bank_receipt",
      "document_label": "Bank Receipt / Account Statement",
      "confidence": 0.98,
      "reasoning": "Visual is a transaction receipt for a money transfer showing the Ziraat Bank logo."
    }
  }
  ```

---

### 4. Full Pipeline: Classify & Extract
- **Endpoint**: `POST /extract`
- **Content-Type**: `multipart/form-data`
- **Parameters**:
  - `file`: Document File (PDF, PNG, JPG, JPEG, WEBP, etc.)
- **Description**: Upload a document to automatically classify it, then dynamically construct a custom schema and extract all configured fields from it.
- **Response**:
  ```json
  {
    "success": true,
    "classification": {
      "document_type": "paint_bodywork_invoice",
      "document_label": "Paint / Bodywork Invoice",
      "confidence": 0.95,
      "reasoning": "Visual is an invoice for left front fender repair and front bumper painting operations."
    },
    "extraction": {
      "document_type": "paint_bodywork_invoice",
      "document_label": "Paint / Bodywork Invoice",
      "target_tables": ["vehicle_expenses"],
      "extracted_data": {
        "invoice_details": {
          "invoice_no": "GIB2026000123",
          "invoice_date": "2026-04-12"
        },
        "business_details": {
          "business_name": "Öz Oto Kaporta A.Ş.",
          "tax_id": "1234567890",
          "phone": "+905321112233"
        },
        "vehicle_details": {
          "plate": "34ABC123",
          "make_model": "Renault Megane 2020"
        },
        "service_items": [
          {
            "service_name": "Left Front Fender Repair",
            "service_type": "bodywork",
            "part_name": "Left Front Fender",
            "labor_cost": 2500.00,
            "material_cost": 500.00,
            "item_total": 3000.00
          },
          {
            "service_name": "Front Bumper Local Painting",
            "service_type": "paint",
            "part_name": "Front Bumper",
            "labor_cost": 1500.00,
            "material_cost": 800.00,
            "item_total": 2300.00
          }
        ],
        "amount_details": {
          "subtotal": 5300.00,
          "vat_rate": 20.0,
          "vat_amount": 1060.00,
          "total_amount": 6360.00
        },
        "payment_method": "credit_card"
      }
    },
    "processing_time_seconds": 3.82
  }
  ```

---

### 5. Direct Extraction (Type Known)
- **Endpoint**: `POST /extract/{document_type}`
- **Content-Type**: `multipart/form-data`
- **Parameters**:
  - `document_type`: The key of the target category (e.g. `appraisal_report`)
  - `file`: Document File (PDF, PNG, JPG, JPEG, WEBP, etc.)
- **Description**: Skip the classification stage and immediately extract fields using the specified category schema.
- **Response**:
  ```json
  {
    "success": true,
    "extraction": {
      "document_type": "appraisal_report",
      "document_label": "Appraisal Report",
      "target_tables": ["vehicles"],
      "extracted_data": {
        "report_details": {
          "report_no": "EXP-9921",
          "report_date": "2026-05-10",
          "appraisal_company": "Dyno-Test Maslak"
        },
        "vehicle_details": {
          "plate": "06XYZ99",
          "vin": "VF1JZ0B0A12345678",
          "make": "Renault",
          "model": "Scenic",
          "model_year": 2018,
          "mileage": 142000,
          "fuel_type": "Diesel",
          "transmission_type": "Automatic",
          "color": "Metallic Grey"
        },
        "body_panel_status": {
          "roof": "original",
          "hood": "painted",
          "trunk": "original",
          "front_bumper": "damaged",
          "rear_bumper": "original",
          "left_front_fender": "replaced",
          "right_front_fender": "original",
          "left_front_door": "original",
          "right_front_door": "original",
          "left_rear_door": "original",
          "right_rear_door": "original",
          "left_rear_fender": "original",
          "right_rear_fender": "original",
          "left_sill": "original",
          "right_sill": "original"
        },
        "mechanical_inspection": {
          "engine_condition": "good",
          "transmission_condition": "good",
          "brake_condition": "good",
          "suspension_condition": "fair",
          "exhaust_emission": "good"
        },
        "tire_status": {
          "left_front_depth_mm": 5.2,
          "right_front_depth_mm": 5.2,
          "left_rear_depth_mm": 6.0,
          "right_rear_depth_mm": 6.0,
          "tire_brand": "Michelin",
          "tire_size": "205/55 R16"
        },
        "electrical_electronics": {
          "air_conditioning": "working",
          "obd_connected": true,
          "abs": true,
          "airbag": true,
          "has_error_codes": false,
          "error_codes": null
        },
        "general_evaluation": {
          "score": 85.5,
          "has_damage_record": true,
          "tramer_record_amount": 12000.00,
          "paint_thickness_measurement": "90-120 microns",
          "notes": "Scratches exist on front bumper. Left front fender has been replaced with the original part."
        }
      }
    }
  }
  ```

---

## 🛠️ Adding New Document Types

Extending the system to support a new document type is a zero-code operation!

1. Open `ocr_extraction_map.json`.
2. Add a new JSON key inside `ocr_extraction_map` containing:
   - `label`: Friendly, human-readable name of the document.
   - `target_tables`: Array of tables where this data will be stored.
   - `fields`: A complete JSON layout of keys and primitive types (`string`, `int`, `decimal`, `date`, `boolean`, `enum — val1 / val2`, arrays).
3. Save the file.
4. Restart the service. The Stage-1 classifier will automatically learn the new category, and Stage-2 will immediately start extracting according to the new schema without any code changes!

---

## 🔒 Security & Performance Guidelines

- **🔒 Allowed Formats**: Only `.pdf`, `.png`, `.jpg`, `.jpeg`, `.webp`, `.tiff`, and `.bmp` files are supported. Standard security validations run on file uploads.
- **⚖️ File Size Limits**: Files up to 20MB are processed by default (can be updated via `MAX_FILE_SIZE_MB` in `.env`).
- **🚀 Gemini Speed**: By using the highly optimized `gemini-2.5-flash` model, typical document classification and extraction processes complete inside 2-4 seconds.
