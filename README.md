<div align="center">

# 🏥 Healthcare Data Integration ETL Pipeline 📈

## Production-Grade Data Integration for Healthcare Systems

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-2.x-150458?style=for-the-badge&logo=pandas&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.x-D71F00?style=for-the-badge&logo=sqlalchemy&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-24.x-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

[![GitHub](https://img.shields.io/badge/GitHub-Repository-181717?style=flat-square&logo=github&logoColor=white)](https://github.com/elyse502/healthcare-data-integration-etl)
[![Tests](https://img.shields.io/badge/Tests-Pytest-6A9BCC?style=flat-square&logo=pytest&logoColor=white)](https://pytest.org)

**Building Reliable Healthcare Data Pipelines from Heterogeneous Sources**

</div>

---

## 📋 Table of Contents

- [Project Overview](#-project-overview)
- [Key Engineering Principles](#-key-engineering-principles)
- [Technology Stack](#-technology-stack)
- [System Architecture](#-system-architecture)
- [Project Structure](#-project-structure)
- [ETL Workflow](#-etl-workflow)
- [Database Design](#-database-design)
- [Design Patterns Used](#-design-patterns-used)
- [Engineering Challenges Addressed](#-engineering-challenges-addressed)
- [Running the Project](#-running-the-project)
- [Testing](#-testing)
- [Current Capabilities](#-current-capabilities)
- [Development Roadmap](#-development-roadmap)
- [What This Project Demonstrates](#-what-this-project-demonstrates)
- [Interview Discussion Points](#-interview-discussion-points)
- [Author](#-author)
- [License](#-license)

---

## 🌍 Project Overview

Healthcare organizations often receive data from multiple systems using different structures and formats. One system might provide:

```
Patient ID | Name    | Gender | DOB        | Phone        | District
P001       | Alice   | Female | 1999-01-15 | 0788123456   | Gasabo
P002       | John    | Male   | 1999-02-20 | 250788123456 | Kicukiro
```

while another might provide:

```
ID   | Full Name | Sex  | Birth Date | Telephone    | District Name
P003 | David     | Male | 12/03/1998 | 0788555666   | Huye
```

Both datasets represent the same business information, but their structures differ. This project demonstrates how to build an ETL pipeline that handles these integration challenges.

### Core Capabilities

| Capability      | Description                                        |
| --------------- | -------------------------------------------------- |
| **Extract**     | Data from heterogeneous sources (CSV, Excel, JSON) |
| **Profile**     | Incoming datasets for quality assessment           |
| **Standardize** | Source-specific structures to canonical schema     |
| **Clean**       | Normalize values (gender, dates, phone numbers)    |
| **Validate**    | Data against reusable quality rules                |
| **Separate**    | Valid and rejected records with validation reasons |
| **Load**        | Valid records into PostgreSQL                      |
| **Handle**      | Repeated loads through PostgreSQL upserts          |
| **Track**       | Pipeline executions with timing and metrics        |
| **Log**         | Structured logs for troubleshooting                |

---

## 🛠 Key Engineering Principles

The project follows several principles used in production data engineering systems.

### Separation of Concerns

Each stage has a focused responsibility:

```
Extraction → Profiling → Transformation → Validation → Loading
```

The orchestration layer coordinates these components without implementing their internal business logic.

### Reusable Components

Extraction, validation, transformation, database loading, logging, monitoring, and execution tracking are separated into reusable components.

### Configuration Through Source Systems

Source-specific transformation logic is handled through the `source_system` parameter rather than hardcoding every source into the pipeline.

### Fail Fast on Pipeline Failures

Unexpected failures are logged and propagated after transaction rollback.

### Data Quality Before Loading

Invalid records are separated before they reach the warehouse.

### Idempotent Database Loading

PostgreSQL conflict handling prevents repeated pipeline executions from creating duplicate patient records.

---

## 🛠 Technology Stack

<div align="center">

| Technology     | Purpose                          | Badge                                                                                              |
| -------------- | -------------------------------- | -------------------------------------------------------------------------------------------------- |
| **Python**     | ETL Implementation               | ![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)          |
| **Pandas**     | Data Processing & Transformation | ![Pandas](https://img.shields.io/badge/Pandas-2.x-150458?logo=pandas&logoColor=white)              |
| **PostgreSQL** | Centralized Data Store           | ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-4169E1?logo=postgresql&logoColor=white)   |
| **SQLAlchemy** | Database Access & ORM            | ![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.x-D71F00?logo=sqlalchemy&logoColor=white)  |
| **OpenPyXL**   | Excel Extraction                 | ![OpenPyXL](https://img.shields.io/badge/OpenPyXL-3.x-217346?logo=microsoft-excel&logoColor=white) |
| **Requests**   | API Integration Foundation       | ![Requests](https://img.shields.io/badge/Requests-2.x-5A9BD5?logo=python&logoColor=white)          |
| **Pytest**     | Automated Testing                | ![Pytest](https://img.shields.io/badge/Pytest-7.x-6A9BCC?logo=pytest&logoColor=white)              |
| **Docker**     | Environment & Database           | ![Docker](https://img.shields.io/badge/Docker-24.x-2496ED?logo=docker&logoColor=white)             |
| **Git**        | Version Control                  | ![Git](https://img.shields.io/badge/Git-2.x-F05032?logo=git&logoColor=white)                       |
| **Logging**    | Operational Observability        | ![Logging](https://img.shields.io/badge/Logging-Structured-4CAF50?logo=python&logoColor=white)     |

</div>

---

## 🏗 System Architecture

```console
                    ┌─────────────────────────────────────────────┐
                    │              Source Systems                 │
                    │                                             │
                    │      CSV  │  Excel  │  JSON  │  API        │
                    └──────────┴─────────┴────────┴──────────────┘
                                           │
                                           ▼
                    ┌─────────────────────────────────────────────┐
                    │              Extraction Layer               │
                    │                                             │
                    │            ExtractorFactory                 │
                    │      CSVExtractor │ ExcelExtractor          │
                    │      JSONExtractor                         │
                    └─────────────────────────────────────────────┘
                                           │
                                           ▼
                    ┌─────────────────────────────────────────────┐
                    │              Profiling Layer                │
                    │                                             │
                    │            DataProfiler                     │
                    │    • Row count • Column info               │
                    │    • Missing values • Duplicates           │
                    └─────────────────────────────────────────────┘
                                           │
                                           ▼
                    ┌─────────────────────────────────────────────┐
                    │           Transformation Layer              │
                    │                                             │
                    │    Standardizer │ Cleaner                   │
                    │    • Column mapping • Date normalization   │
                    │    • Gender normalization                  │
                    └─────────────────────────────────────────────┘
                                           │
                                           ▼
                    ┌─────────────────────────────────────────────┐
                    │            Validation Layer                 │
                    │                                             │
                    │         Validation Rules Engine             │
                    │    • Patient ID • Gender • DOB             │
                    │    • Phone • Duplicate                     │
                    └─────────────────────────────────────────────┘
                                           │
                        ┌──────────────────┴──────────────────┐
                        │                                     │
                        ▼                                     ▼
          ┌───────────────────────┐             ┌───────────────────────┐
          │    Valid Records      │             │  Rejected Records     │
          │                       │             │                       │
          │    PostgreSQL         │             │    PostgreSQL         │
          │    patients table     │             │    rejected_records   │
          └───────────────────────┘             └───────────────────────┘
                        │                                     │
                        └──────────────────┬──────────────────┘
                                           │
                                           ▼
                    ┌─────────────────────────────────────────────┐
                    │           Monitoring & Tracking             │
                    │                                             │
                    │       etl_runs • Logs • Timers             │
                    └─────────────────────────────────────────────┘
```

---

## 📁 Project Structure

```console
healthcare-data-integration-etl/
│
├── 📁 data/
│   └── 📁 raw/
│       ├── 📁 hospital_a/
│       ├── 📁 hospital_b/
│       └── ...
│
├── 📁 logs/
│   └── 📄 etl.log
│
├── 📁 src/
│   │
│   ├── 📁 database/
│   │   ├── 📄 connection.py          # Database connection management
│   │   ├── 📄 init_db.py             # Schema initialization
│   │   └── 📄 models.py              # SQLAlchemy ORM models
│   │
│   ├── 📁 extract/
│   │   ├── 📄 csv_extractor.py       # CSV file extraction
│   │   ├── 📄 excel_extractor.py     # Excel file extraction
│   │   ├── 📄 json_extractor.py      # JSON file extraction
│   │   └── 📄 factory.py             # Extractor factory pattern
│   │
│   ├── 📁 load/
│   │   ├── 📄 loader.py              # Data loading orchestration
│   │   ├── 📄 repository.py          # Patient repository
│   │   ├── 📄 rejected_repository.py # Rejected records repository
│   │   └── 📄 run_repository.py      # ETL run tracking
│   │
│   ├── 📁 logging/
│   │   └── 📄 logger.py              # Centralized logging configuration
│   │
│   ├── 📁 monitoring/
│   │   └── 📄 timer.py               # Execution timing utilities
│   │
│   ├── 📁 pipeline/
│   │   ├── 📄 context.py             # Pipeline execution context
│   │   └── 📄 etl_pipeline.py        # Main ETL orchestration
│   │
│   ├── 📁 profiling/
│   │   └── 📄 profiler.py            # Data profiling utilities
│   │
│   ├── 📁 transform/
│   │   ├── 📄 cleaners.py            # Data cleaning operations
│   │   └── 📄 standardizer.py        # Schema standardization
│   │
│   ├── 📁 utils/
│   │   └── 📄 json.py                # JSON utilities
│   │
│   └── 📁 validate/
│       ├── 📄 issue.py               # Validation issue model
│       ├── 📄 report.py              # Validation report
│       ├── 📄 result.py              # Validation result
│       ├── 📄 validator.py           # Validation engine
│       └── 📁 rules/
│           ├── 📄 base.py            # Base validation rule
│           ├── 📄 patient_id.py      # Patient ID validation
│           ├── 📄 gender.py           # Gender validation
│           ├── 📄 date_of_birth.py    # Date of birth validation
│           ├── 📄 phone.py            # Phone number validation
│           └── 📄 duplicate_patient.py # Duplicate detection
│
├── 📁 tests/
│   ├── 📄 test_cleaner.py
│   ├── 📄 test_standardizer.py
│   └── 📄 test_validator.py
│
├── 📄 main.py                         # Application entry point
├── 📄 requirements.txt                # Python dependencies
├── 📄 .env.example                    # Environment variables template
├── 📄 .gitignore                      # Git ignore rules
└── 📄 README.md                       # Documentation
```

---

## 🔄 ETL Workflow

### 1. Extraction

The pipeline identifies the appropriate extractor using `ExtractorFactory`.

```python
extractor = ExtractorFactory.create(source)
dataframe = extractor.extract(source)
```

Supported source formats:

- CSV files
- Excel files
- JSON files

### 2. Data Profiling

Before transformation, the pipeline profiles the incoming dataset.

```python
DatasetProfile(
    rows=3,
    columns=6,
    column_names=['Patient ID', 'Name', 'Gender', 'DOB', 'Phone', 'District'],
    missing_values={'DOB': 1},
    duplicate_rows=0
)
```

This provides an early view of source-data quality before transformation begins.

### 3. Data Harmonization

Different source systems use different column names. The standardization layer converts both structures into a canonical schema:

| Source A   | Source B      | Target        |
| ---------- | ------------- | ------------- |
| Patient ID | ID            | patient_id    |
| Name       | Full Name     | full_name     |
| Gender     | Sex           | gender        |
| DOB        | Birth Date    | date_of_birth |
| Phone      | Telephone     | phone_number  |
| District   | District Name | district      |

### 4. Data Cleaning

The transformation layer performs source-independent cleaning operations.

**Gender Normalization:**

```
M, Male → Male
F, Female → Female
```

**Date Normalization:**

```
15/01/1999 → 1999-01-15
1999-01-15 → 1999-01-15
```

### 5. Validation

The validator produces a structured `ValidationResult` containing:

- Valid data
- Invalid data
- Validation report
- Validation issues

**Validation Issues Example:**

```python
ValidationIssue(
    row_index=4,
    rule="PhoneNumberRule",
    message="Invalid phone number"
)
```

### 6. Rejected Records

Invalid records never reach the main patient table. Instead, they are persisted in a dedicated rejected-records table:

```
Source: hospital_a
Reason: Invalid gender, Invalid phone number
Payload: { ... }
```

### 7. Loading

Only validated records proceed to the loading stage. The loading architecture separates:

- ETLPipeline → DataLoader → PatientRepository → PostgreSQL

### 8. Idempotent Loading

PostgreSQL conflict handling ensures safe reruns:

```
Record doesn't exist → INSERT
Record already exists → UPDATE
```

### 9. Transaction Management

The pipeline uses a SQLAlchemy session for the complete database transaction:

```
Start transaction → Save rejected records → Load valid records → Save ETL execution → COMMIT
```

On failure: `ROLLBACK → Log failure → Save failed execution → Propagate error`

### 10. Execution Tracking

Each pipeline execution is tracked in the database:

```
Source system | Source file | Extracted records | Loaded records | Duration | Status | Error message
```

### 11. Execution Monitoring

Stage-level timing provides visibility into performance:

```groovy
============================================================
ETL EXECUTION SUMMARY
============================================================
Extraction        : 0.040 s
Profiling         : 0.022 s
Transformation    : 0.041 s
Validation        : 0.016 s
Loading           : 0.066 s
------------------------------------------------------------
Total             : 0.184 s
============================================================
```

### 12. Logging

Centralized logging provides operational visibility:

```groovy
2026-07-27 07:30:06,603 | INFO | Starting extraction
2026-07-27 07:30:06,642 | INFO | Extracted 3 records
2026-07-27 07:30:06,665 | INFO | Standardizing columns
```

---

## 🗄️ Database Design

```console
                    PostgreSQL
                         │
        ┌────────────────┼─────────────────┐
        │                │                 │
        ▼                ▼                 ▼
   patients       rejected_records      etl_runs
```

### patients

Stores validated healthcare records.

### rejected_records

Stores records rejected by validation together with their validation reasons and original payload.

### etl_runs

Stores execution history for ETL jobs.

---

## 🏛 Design Patterns Used

### Factory Pattern

`ExtractorFactory` selects the correct extractor based on the source format:

```
ExtractorFactory → CSVExtractor → ExcelExtractor → JSONExtractor
```

### Repository Pattern

Database persistence is separated into repository classes:

- `PatientRepository`
- `RejectedRecordRepository`
- `ETLRunRepository`

### Strategy-style Validation Rules

Each validation rule encapsulates one validation concern:

- `PatientIdRule`
- `GenderRule`
- `DateOfBirthRule`
- `PhoneNumberRule`
- `DuplicatePatientIdRule`

### Context Object

`PipelineContext` carries shared state across pipeline stages.

---

## 🎯 Engineering Challenges Addressed

| Challenge                        | Solution                                                                              |
| -------------------------------- | ------------------------------------------------------------------------------------- |
| **Heterogeneous Source Schemas** | Source-specific standardization to canonical schema                                   |
| **Poor Source Data Quality**     | Transformation → Validation → Valid/Rejected separation                               |
| **Duplicate Records**            | DuplicatePatientIdRule                                                                |
| **Database Conflicts**           | PostgreSQL ON CONFLICT upsert                                                         |
| **Pipeline Failures**            | SQLAlchemy transaction → COMMIT/ROLLBACK                                              |
| **Operational Troubleshooting**  | Centralized logging + ETL execution history + Stage timing + Rejected record tracking |

---

## 🚀 Running the Project

### Prerequisites

- Python 3.10 or higher
- PostgreSQL 16 or higher
- Docker (optional for database)

### Step-by-Step Setup

```bash
# 1. Clone the repository
git clone https://github.com/elyse502/healthcare-data-integration-etl.git
cd healthcare-data-integration-etl

# 2. Create a virtual environment
# Windows
python -m venv .venv
.venv\Scripts\activate

# Linux/macOS
python3 -m venv .venv
source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure PostgreSQL
# Create a database and configure .env
cp .env.example .env

# Edit .env with your database credentials
# DATABASE_URL=postgresql://username:password@localhost:5432/healthcare_dw

# 5. Initialize the database
python -c "from src.database.init_db import init_db; init_db()"

# 6. Run the pipeline
python main.py
```

### Using Docker

```bash
# Start PostgreSQL container
docker-compose up -d

# Run the pipeline
python main.py
```

---

## 🧪 Testing

The project uses `pytest` for automated testing.

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src tests/

# Run specific test file
pytest tests/test_validator.py
```

Current tests cover:

- Transformation cleaning
- Column standardization
- Validation rules
- Validation counts
- Valid/rejected record separation
- Validation issue tracking

---

## 📊 Current Capabilities

| Category           | Capabilities                                                          |
| ------------------ | --------------------------------------------------------------------- |
| **Extraction**     | CSV, Excel, JSON                                                      |
| **Profiling**      | Row count, column info, missing values, duplicates                    |
| **Transformation** | Column standardization, gender normalization, date normalization      |
| **Validation**     | Patient ID, duplicate patient ID, gender, date of birth, phone number |
| **Loading**        | PostgreSQL with upsert support                                        |
| **Error Handling** | Transaction rollback, rejected records, structured logging            |
| **Monitoring**     | Stage-level timing, execution tracking, centralized logs              |
| **Testing**        | Pytest automated tests                                                |

---

## 🗺 Development Roadmap

### Completed

| Feature                         | Status |
| ------------------------------- | ------ |
| Modular extraction architecture | ✅     |
| CSV / Excel / JSON extraction   | ✅     |
| Dataset profiling               | ✅     |
| Source schema standardization   | ✅     |
| Data cleaning                   | ✅     |
| Validation engine               | ✅     |
| Validation rule architecture    | ✅     |
| Rejected record persistence     | ✅     |
| PostgreSQL loading              | ✅     |
| Idempotent database loading     | ✅     |
| Transaction management          | ✅     |
| ETL execution tracking          | ✅     |
| Pipeline timing                 | ✅     |
| Centralized logging             | ✅     |
| Automated validation tests      | ✅     |

### Planned

| Feature                                  | Priority |
| ---------------------------------------- | -------- |
| More granular validation error messages  | High     |
| Additional healthcare data-quality rules | High     |
| Incremental loading strategies           | High     |
| Configuration-driven source definitions  | Medium   |
| API-based extraction                     | Medium   |
| FastAPI integration                      | Medium   |
| Airflow orchestration                    | Medium   |
| Scheduled ETL execution                  | Medium   |
| Pipeline health monitoring               | Medium   |
| Retry mechanisms                         | Medium   |
| Data reconciliation                      | Low      |
| Pipeline metrics                         | Low      |
| Dockerized production deployment         | Low      |
| CI/CD                                    | Low      |
| HL7 FHIR integration                     | Low      |

---

## 💡 What This Project Demonstrates

This project demonstrates practical experience with:

| Category          | Skills                                          |
| ----------------- | ----------------------------------------------- |
| **Languages**     | Python, SQL                                     |
| **Databases**     | PostgreSQL                                      |
| **Libraries**     | Pandas, SQLAlchemy                              |
| **Architecture**  | ETL, Data Integration, Data Harmonization       |
| **Quality**       | Data Validation, Data Quality, Data Warehousing |
| **Patterns**      | Repository Pattern, Factory Pattern             |
| **Testing**       | Automated Testing, Pytest                       |
| **Observability** | Logging, Monitoring, Error Handling             |
| **Reliability**   | Database Transactions, Upserts                  |

---

## 🗣 Interview Discussion Points

### Why separate extraction from transformation?

Source-specific extraction logic should not be coupled to business transformation logic. This allows new source formats to be introduced without rewriting downstream processing.

### Why validate before loading?

Invalid data should not contaminate the analytical warehouse. Separating rejected records also creates an audit trail for data-quality remediation.

### Why use both duplicate validation and database upserts?

They solve different problems. `DuplicatePatientIdRule` detects inconsistent records within the incoming dataset. PostgreSQL upsert handling protects against conflicts with records already stored in the warehouse.

### Why use transactions?

A pipeline should avoid partial writes. If loading fails, the transaction rolls back so the database does not contain an incomplete execution.

### Why track execution history?

ETL pipelines are operational systems. Knowing whether a pipeline ran, how many records it processed, how long it took, and whether it failed is essential for troubleshooting.

### Why measure each stage?

Stage-level timing helps identify bottlenecks. As data volume increases, these measurements help identify where optimization is needed.

---

## 👨‍💻 Author

### **Elysée NIYIBIZI**

_B.Sc. Hons Computer Science | Junior Fullstack Software Engineer_

<div align="center">

[![Portfolio](https://img.shields.io/badge/Portfolio-elyseedev.netlify.app-000000?style=for-the-badge&logo=vercel&logoColor=white)](https://elyseedev.netlify.app)
[![GitHub](https://img.shields.io/badge/GitHub-elyse502-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/elyse502)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Niyibizi_Elys%C3%A9e-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/niyibizi-elys%C3%A9e)
[![Email](https://img.shields.io/badge/Email-elyseniyibizi502@gmail.com-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:elyseniyibizi502@gmail.com)

</div>

**Specialties:**

- Backend Development
- Data Engineering
- ETL Pipelines
- Python Development
- PostgreSQL
- API Integration
- Healthcare Data Integration

---

## 📄 License

This project is licensed under the **MIT License** - see the [LICENSE](https://github.com/elyse502/healthcare-data-integration-etl/blob/main/LICENSE) file for details.

```
MIT License

Copyright (c) 2026 Elysée NIYIBIZI

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction...
```

---

<div align="center">

### ⭐ Star this repository if you find it helpful for learning ETL engineering!

**Built with 💻, Python, and Data Engineering Passion**

---

_Extract • Transform • Load • Validate • Monitor_

</div>
