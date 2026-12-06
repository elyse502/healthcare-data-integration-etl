 <div align="center">

# 🏥 Healthcare Data Integration ETL Pipeline 📈

## Config-Driven Healthcare Data Integration ETL Pipeline

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Processing-150458?style=for-the-badge&logo=pandas&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.x-D71F00?style=for-the-badge&logo=sqlalchemy&logoColor=white)
![Alembic](https://img.shields.io/badge/Alembic-Migrations-6BA81E?style=for-the-badge)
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

```text
Patient ID | Name    | Gender | DOB        | Phone        | District
P001       | Alice   | Female | 1999-01-15 | 0788123456   | Gasabo
P002       | John    | Male   | 1999-02-20 | 250788123456 | Kicukiro
```

Another system might provide:

```text
ID   | Full Name | Sex  | Birth Date | Telephone    | District Name
P003 | David     | Male | 12/03/1998 | 0788555666   | Huye
```

Both datasets represent similar business information, but their structures and formats differ.

This project demonstrates how to build a configuration-driven ETL pipeline that extracts data from heterogeneous sources, standardizes their structures, applies data-quality checks, and loads validated records into a centralized PostgreSQL database.

The pipeline uses three synthetic healthcare datasets in CSV, Excel, and JSON formats. These datasets provide a controlled environment for demonstrating common data integration and quality-management challenges.

The project demonstrates integration patterns and engineering practices. It does not connect to live healthcare systems or process real patient records.

### Core Capabilities

| Capability | Description |
|---|---|
| **Extract** | Data from heterogeneous sources using CSV, Excel, and JSON extractors |
| **Profile** | Incoming datasets for quality assessment |
| **Standardize** | Source-specific structures into a canonical schema |
| **Clean** | Normalize values such as gender and dates |
| **Validate** | Apply reusable data-quality rules |
| **Separate** | Valid and rejected records with validation reasons |
| **Load** | Valid records into PostgreSQL |
| **Handle** | Repeated loads through PostgreSQL upserts |
| **Track** | Pipeline executions, processing counts, and timing |
| **Monitor** | Pipeline stages through execution metrics and logs |
| **Migrate** | Database schema changes through Alembic |

---

## 🛠 Key Engineering Principles

The project applies engineering principles commonly used in data integration systems.

### Separation of Concerns

Each stage has a focused responsibility:

```text
Extraction → Profiling → Transformation → Validation → Loading
```

The orchestration layer coordinates these components without implementing their internal business logic.

### Reusable Components

Extraction, validation, transformation, database loading, logging, monitoring, and execution tracking are separated into reusable components.

### Configuration-Driven Source Management

Source definitions are maintained in a YAML configuration file.

The configuration loader validates source names, formats, and file paths before execution. Source-specific transformation mappings keep source differences separate from the shared pipeline logic.

### Fail Fast on Pipeline Failures

Unexpected failures trigger transaction rollback. The pipeline logs the error and records the failed execution through an independent database session.

### Data Quality Before Loading

Invalid records are separated before they reach the main patient table. Their original payloads and validation reasons are retained for investigation.

### Idempotent Database Loading

PostgreSQL conflict handling prevents repeated pipeline executions from creating duplicate patient records. Existing records are updated when their patient IDs conflict with incoming records.

### Version-Controlled Database Schema

Alembic manages database schema changes through versioned migration scripts. Normal application startup does not automatically create or modify database tables.

---

## 🛠 Technology Stack

| Technology | Purpose |
|---|---|
| **Python** | ETL implementation |
| **Pandas** | Data processing and transformation |
| **PostgreSQL** | Centralized relational database |
| **SQLAlchemy** | Database access, ORM, and transaction management |
| **Alembic** | Database schema versioning and migrations |
| **OpenPyXL** | Excel file extraction |
| **PyYAML** | YAML configuration loading |
| **python-dotenv** | Environment variable management |
| **psycopg2-binary** | PostgreSQL database connectivity |
| **Pytest** | Automated testing |
| **Git** | Version control |
| **Python Logging** | Application logging and troubleshooting |

---

## 🏗 System Architecture

```text
                   ┌─────────────────────────────────────────────┐
                   │              Source Systems                 │
                   │                                             │
                   │           CSV │ Excel │ JSON                │
                   └───────────────┴───────┴─────────────────────┘
                                          │
                                          ▼
                   ┌─────────────────────────────────────────────┐
                   │              Extraction Layer               │
                   │                                             │
                   │              ExtractorFactory               │
                   │       CSVExtractor │ ExcelExtractor         │
                   │              JSONExtractor                  │
                   └─────────────────────────────────────────────┘
                                          │
                                          ▼
                   ┌─────────────────────────────────────────────┐
                   │              Profiling Layer                │
                   │                                             │
                   │              DataProfiler                   │
                   │       • Row count • Column information     │
                   │       • Missing values • Duplicates        │
                   └─────────────────────────────────────────────┘
                                          │
                                          ▼
                   ┌─────────────────────────────────────────────┐
                   │           Transformation Layer              │
                   │                                             │
                   │       Standardizer │ Cleaner                 │
                   │       • Column mapping • Date normalization │
                   │       • Gender normalization                │
                   └─────────────────────────────────────────────┘
                                          │
                                          ▼
                   ┌─────────────────────────────────────────────┐
                   │            Validation Layer                 │
                   │                                             │
                   │          Validation Rules Engine            │
                   │       • Patient ID • Gender • DOB           │
                   │       • Phone • Duplicate                    │
                   └─────────────────────────────────────────────┘
                                          │
                       ┌──────────────────┴──────────────────┐
                       │                                     │
                       ▼                                     ▼
         ┌────────────────────────┐             ┌────────────────────────┐
         │     Valid Records      │             │    Rejected Records     │
         │                        │             │                         │
         │   PatientRepository    │             │ RejectedRecordRepository│
         │                        │             │                         │
         │   PostgreSQL           │             │   PostgreSQL            │
         │   patients             │             │   rejected_records      │
         └────────────────────────┘             └────────────────────────┘
                       │                                     │
                       └──────────────────┬──────────────────┘
                                          │
                                          ▼
                   ┌─────────────────────────────────────────────┐
                   │           Monitoring & Tracking             │
                   │                                             │
                   │       ETLRunRepository • Logs • Timers      │
                   │                                             │
                   │              PostgreSQL                     │
                   │                etl_runs                     │
                   └─────────────────────────────────────────────┘

                   Database Schema Management
                              │
                              ▼
                         Alembic
```

---

## 📁 Project Structure

```text
healthcare-data-integration-etl/
│
├── alembic/
│   ├── versions/
│   │   ├── 8eca51f2ffad_baseline_existing_database_schema.py
│   │   └── cb83a997ea91_add_etl_run_relationship_to_rejected_records.py
│   ├── env.py
│   └── script.py.mako
│
├── config/
│   └── sources.yaml
│
├── data/
│   └── raw/
│       ├── hospital_a/
│       │   └── patients.csv
│       ├── hospital_b/
│       │   └── patients.xlsx
│       └── hospital_c/
│           └── patients.json
│
├── logs/
│
├── src/
│   ├── config/
│   │   ├── loader.py
│   │   └── settings.py
│   │
│   ├── database/
│   │   ├── connection.py
│   │   └── models.py
│   │
│   ├── docs/
│   │   ├── MM.md
│   │   └── QUESTIONS.md
│   │
│   ├── extract/
│   │   ├── base.py
│   │   ├── csv_extractor.py
│   │   ├── excel_extractor.py
│   │   ├── factory.py
│   │   ├── json_extractor.py
│   │   └── schemas.py
│   │
│   ├── load/
│   │   ├── loader.py
│   │   ├── rejected_repository.py
│   │   ├── repository.py
│   │   └── run_repository.py
│   │
│   ├── logging/
│   │   └── logger.py
│   │
│   ├── monitoring/
│   │   ├── run_tracker.py
│   │   └── timer.py
│   │
│   ├── pipeline/
│   │   ├── context.py
│   │   ├── etl_pipeline.py
│   │   └── orchestrator.py
│   │
│   ├── profiling/
│   │   └── profiler.py
│   │
│   ├── transform/
│   │   ├── cleaners.py
│   │   ├── mappings.py
│   │   └── standardizer.py
│   │
│   ├── utils/
│   │   ├── create_excel.py
│   │   └── json.py
│   │
│   └── validate/
│       ├── rules/
│       │   ├── base.py
│       │   ├── date_of_birth.py
│       │   ├── duplicate_patient.py
│       │   ├── gender.py
│       │   ├── patient_id.py
│       │   └── phone.py
│       ├── issue.py
│       ├── report.py
│       ├── result.py
│       ├── rules.py
│       └── validator.py
│
├── tests/
│   ├── test_cleaner.py
│   ├── test_config_loader.py
│   ├── test_etl_pipeline.py
│   ├── test_extractor_factory.py
│   ├── test_json_extractor.py
│   ├── test_orchestrator.py
│   ├── test_run_tracker.py
│   ├── test_standardizer.py
│   └── test_validator.py
│
├── .env.example
├── .gitignore
├── alembic.ini
├── LICENSE
├── main.py
├── README.md
└── requirements.txt
```

---

## 🔄 ETL Workflow

### 1. Extraction

The pipeline identifies the appropriate extractor through `ExtractorFactory`.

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

Example profile:

```python
DatasetProfile(
    rows=3,
    columns=6,
    column_names=[
        'Patient ID',
        'Name',
        'Gender',
        'DOB',
        'Phone',
        'District'
    ],
    missing_values={'DOB': 1},
    duplicate_rows=0
)
```

This provides an early view of source-data quality before transformation begins.

### 3. Data Harmonization

Different source systems use different column names. The standardization layer converts their structures into a canonical schema.

| Source A | Source B | Target |
|---|---|---|
| Patient ID | ID | patient_id |
| Name | Full Name | full_name |
| Gender | Sex | gender |
| DOB | Birth Date | date_of_birth |
| Phone | Telephone | phone_number |
| District | District Name | district |

### 4. Data Cleaning

The transformation layer performs cleaning operations.

**Gender Normalization:**

```text
M, Male → Male
F, Female → Female
```

**Date Normalization:**

```text
15/01/1999 → 1999-01-15
1999-01-15 → 1999-01-15
```

### 5. Validation

The validator produces a structured `ValidationResult` containing:

- Valid data
- Invalid data
- Validation report
- Validation issues

**Validation Issue Example:**

```python
ValidationIssue(
    row_index=4,
    rule="PhoneNumberRule",
    message="Invalid phone number"
)
```

The validation engine applies reusable rules for patient IDs, duplicate patient IDs, gender, dates of birth, and phone numbers.

### 6. Rejected Records

Invalid records do not reach the main patient table.

Instead, the pipeline persists rejected records in a dedicated PostgreSQL table.

A rejected record retains information such as:

```text
Source: hospital_a
Reason: Invalid gender, Invalid phone number
Payload: { ... }
```

The original record payload and validation reasons support later investigation and data-quality remediation.

Rejected records also reference their originating ETL execution through `etl_run_id`.

### 7. Loading

Only validated records proceed to the patient-loading stage.

The persistence architecture separates database responsibilities into repositories:

```text
ETLPipeline
    │
    ▼
DataLoader
    │
    ├── PatientRepository
    │       │
    │       ▼
    │   patients
    │
    ├── RejectedRecordRepository
    │       │
    │       ▼
    │   rejected_records
    │
    └── ETLRunRepository
            │
            ▼
          etl_runs
```

### 8. Idempotent Loading

PostgreSQL conflict handling supports safe pipeline reruns.

```text
Record doesn't exist → INSERT
Record already exists → UPDATE
```

The patient ID acts as the conflict key for patient-record upserts.

This prevents repeated executions from creating duplicate patient records.

### 9. Transaction Management

The pipeline uses SQLAlchemy sessions to manage database transactions.

The normal successful execution follows this general flow:

```text
Start transaction
       │
       ▼
Save rejected records
       │
       ▼
Load valid records
       │
       ▼
Save ETL execution
       │
       ▼
COMMIT
```

On an unexpected failure:

```text
ROLLBACK
    │
    ▼
Log failure
    │
    ▼
Save failed execution
    │
    ▼
Propagate error
```

Failed execution tracking uses an independent database session. This allows the failure record to persist even after the main transaction rolls back.

### 10. Execution Tracking

The pipeline stores execution history in the `etl_runs` table.

Execution information includes:

- Source system
- Source file
- Extracted record count
- Loaded record count
- Rejected record count
- Execution duration
- Execution status
- Error message when applicable

### 11. Execution Monitoring

Stage-level timing provides visibility into pipeline performance.

Example execution summary:

```text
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

The displayed values are illustrative. Actual durations depend on the execution environment and input data.

### 12. Logging

Centralized logging provides operational visibility and supports troubleshooting.

Example log output:

```text
2026-07-27 07:30:06,603 | INFO | Starting extraction
2026-07-27 07:30:06,642 | INFO | Extracted 3 records
2026-07-27 07:30:06,665 | INFO | Standardizing columns
```

---

## 🗄️ Database Design

The application uses PostgreSQL to store validated patient records, rejected records, and ETL execution history.

```text
                    PostgreSQL
                         │
          ┌──────────────┼────────────────┐
          │              │                │
          ▼              ▼                ▼
       patients    rejected_records    etl_runs
```

### patients

Stores validated healthcare records.

### rejected_records

Stores records rejected by validation, including their original payloads, validation reasons, and associated ETL execution when available.

### etl_runs

Stores execution history for ETL jobs, including processing counts, duration, status, and error information.

### alembic_version

Alembic maintains this table to track the database migration revision currently applied to the database.

---

## 🏛 Design Patterns Used

### Factory Pattern

`ExtractorFactory` selects the appropriate extractor based on the configured source format.

```text
ExtractorFactory
      │
      ├── CSVExtractor
      ├── ExcelExtractor
      └── JSONExtractor
```

### Repository Pattern

Database persistence is separated into repository classes:

- `PatientRepository`
- `RejectedRecordRepository`
- `ETLRunRepository`

Each repository handles persistence responsibilities for its corresponding database entity.

### Strategy-Style Validation Rules

Each validation rule encapsulates one validation concern:

- `PatientIdRule`
- `GenderRule`
- `DateOfBirthRule`
- `PhoneNumberRule`
- `DuplicatePatientIdRule`

This structure supports reusable validation logic and easier extension.

### Context Object

`PipelineContext` carries shared state across pipeline stages.

It helps coordinate processing without tightly coupling individual stages.

---

## 🎯 Engineering Challenges Addressed

| Challenge | Solution |
|---|---|
| **Heterogeneous Source Schemas** | Source-specific standardization into a canonical schema |
| **Poor Source Data Quality** | Transformation, validation, and valid/rejected record separation |
| **Duplicate Records** | `DuplicatePatientIdRule` |
| **Database Conflicts** | PostgreSQL `ON CONFLICT` upsert |
| **Pipeline Failures** | SQLAlchemy transactions, rollback, and independent failed-run tracking |
| **Operational Troubleshooting** | Centralized logging, ETL execution history, stage timing, and rejected-record tracking |
| **Schema Evolution** | Alembic version-controlled database migrations |
| **Multiple Source Execution** | YAML-based source configuration and independent source-level orchestration results |

---

## 🚀 Running the Project

### Prerequisites

- Python 3.11 or higher
- PostgreSQL 16 or higher
- Git

### Step-by-Step Setup

#### 1. Clone the repository

```bash
git clone https://github.com/elyse502/healthcare-data-integration-etl.git
cd healthcare-data-integration-etl
```

#### 2. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Linux/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

#### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

#### 4. Create a PostgreSQL database

Create the database through PostgreSQL:

```sql
CREATE DATABASE healthcare_dw;
```

#### 5. Configure environment variables

Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Linux/macOS:

```bash
cp .env.example .env
```

Update `.env` with your database credentials:

```env
DATABASE_HOST=localhost
DATABASE_PORT=5432
DATABASE_NAME=healthcare_dw
DATABASE_USER=your_database_user
DATABASE_PASSWORD=your_database_password
```

Keep your `.env` file private. Do not commit database credentials.

#### 6. Apply database migrations

The project uses Alembic to manage database schema creation and changes.

Run:

```bash
python -m alembic upgrade head
```

This applies all migrations required to create the application database schema.

Verify the current migration revision:

```bash
python -m alembic current
```

#### 7. Run the ETL pipeline

```bash
python main.py
```

The application reads source definitions from:

```text
config/sources.yaml
```

It then processes the configured CSV, Excel, and JSON datasets.

Note: Apply database migrations before running the application. Normal application startup does not automatically create database tables.

---

## 🧪 Testing

The project uses `pytest` for automated testing.

Run the complete test suite:

```bash
python -m pytest
```

Run a specific test module:

```bash
python -m pytest tests/test_validator.py -v
```

Current tests cover:

- Source configuration validation
- Extractor factory selection
- JSON extraction
- Data cleaning and schema standardization
- Patient data validation
- ETL pipeline execution
- Source orchestration
- ETL run tracking

The current automated test suite contains 30 tests.

---

## 📊 Current Capabilities

| Category | Capabilities |
|---|---|
| **Extraction** | CSV, Excel, JSON |
| **Configuration** | YAML-based source definitions, source-specific configuration validation |
| **Orchestration** | Multi-source execution with independent source-level results |
| **Profiling** | Row count, column information, missing values, duplicate detection |
| **Transformation** | Column standardization, gender normalization, date normalization |
| **Validation** | Patient ID, duplicate patient ID, gender, date of birth, phone number |
| **Loading** | PostgreSQL persistence with upsert support |
| **Rejected Records** | Original payload preservation, validation reasons, ETL run association |
| **Transactions** | SQLAlchemy transaction management, rollback, independent failure tracking |
| **Database Migrations** | Alembic-based schema versioning and migration management |
| **Monitoring** | ETL execution tracking, stage-level timing, centralized logging |
| **Testing** | Automated pytest suite with 30 tests |

---

## 🗺 Development Roadmap

### Completed

| Feature | Status |
|---|---|
| Modular extraction architecture | ✅ |
| CSV / Excel / JSON extraction | ✅ |
| YAML-based source configuration | ✅ |
| Multi-source orchestration | ✅ |
| Dataset profiling | ✅ |
| Source schema standardization | ✅ |
| Data cleaning | ✅ |
| Validation engine | ✅ |
| Reusable validation rule architecture | ✅ |
| Valid / rejected record separation | ✅ |
| Rejected record persistence | ✅ |
| ETL run association for rejected records | ✅ |
| PostgreSQL loading | ✅ |
| Idempotent database loading | ✅ |
| Transaction management and rollback | ✅ |
| Independent failed-run tracking | ✅ |
| Alembic database migrations | ✅ |
| ETL execution tracking | ✅ |
| Stage-level pipeline timing | ✅ |
| Centralized logging | ✅ |
| Automated test suite | ✅ |

### Planned

| Feature | Priority |
|---|---|
| Additional healthcare data-quality rules | High |
| Incremental loading strategies | High |
| API-based extraction | Medium |
| FastAPI integration | Medium |
| Airflow orchestration | Medium |
| Scheduled ETL execution | Medium |
| Retry mechanisms | Medium |
| Pipeline health monitoring | Medium |
| Data reconciliation | Low |
| Pipeline metrics and dashboard | Low |
| Dockerized deployment | Low |
| CI/CD automation | Low |
| HL7 FHIR integration | Low |

---

## 💡 What This Project Demonstrates

This project demonstrates practical experience with:

| Category | Skills |
|---|---|
| **Languages** | Python, SQL |
| **Databases** | PostgreSQL |
| **Libraries** | Pandas, SQLAlchemy, OpenPyXL |
| **Architecture** | ETL, Data Integration, Data Harmonization |
| **Quality** | Data Validation, Data Quality, Data Warehousing |
| **Patterns** | Repository Pattern, Factory Pattern |
| **Testing** | Automated Testing, Pytest |
| **Observability** | Logging, Monitoring, Error Handling |
| **Reliability** | Database Transactions, Upserts |
| **Database Management** | Alembic, Schema Versioning, Migrations |

---

## 🗣 Interview Discussion Points

### Why separate extraction from transformation?

Source-specific extraction logic should not be coupled to business transformation logic. This allows new source formats to be introduced without rewriting downstream processing.

### Why validate before loading?

Invalid data should not contaminate the main patient table. Separating rejected records also creates an audit trail for data-quality remediation.

### Why use both duplicate validation and database upserts?

They solve different problems.

`DuplicatePatientIdRule` detects duplicate patient IDs within an incoming dataset. PostgreSQL upsert handling protects against conflicts with records already stored in the database.

### Why use transactions?

A pipeline should avoid partial writes. If a database operation fails, the main transaction rolls back so the database does not retain an incomplete set of writes.

### Why track execution history?

ETL pipelines are operational systems. Knowing whether a pipeline ran, how many records it processed, how long execution took, and whether execution failed is essential for troubleshooting.

### Why measure each stage?

Stage-level timing helps identify bottlenecks. As data volume increases, these measurements help identify where optimization is needed.

### Why use Alembic instead of creating tables during application startup?

Database schema changes need controlled versioning. Alembic provides migration history, repeatable schema upgrades, and a clear separation between application execution and database lifecycle management.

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

This project is licensed under the **MIT License**. See the [LICENSE](https://github.com/elyse502/healthcare-data-integration-etl/blob/main/LICENSE) file for details.

```text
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