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
[![Tests](https://img.shields.io/badge/Tests-80%20Pytest-6A9BCC?style=flat-square&logo=pytest&logoColor=white)](https://pytest.org)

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
| Extract | Data from CSV, Excel, and JSON sources |
| Profile | Incoming datasets for quality assessment |
| Standardize | Source-specific structures into a canonical schema |
| Clean | Normalize values such as gender and dates |
| Validate | Apply reusable data-quality rules |
| Separate | Valid and rejected records with validation reasons |
| Load | Valid records into PostgreSQL |
| Handle | Repeated loads through PostgreSQL upserts |
| Track | Pipeline executions, processing counts, and timing |
| Monitor | Execution metrics, quality reports, and logs |
| Retry | Transient database failures with controlled exponential backoff |
| Protect | Uncertain commit outcomes from unsafe automatic retries |
| Migrate | Database schema changes through Alembic |
| Test | Unit tests and PostgreSQL integration tests |

---

## 🛠 Key Engineering Principles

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

Unexpected failures trigger transaction rollback. The pipeline logs diagnostic information and records failed executions through an independent database session.

### Controlled Database Retries

The database retry mechanism:

- Identifies transient PostgreSQL errors using SQLSTATE codes.
- Retries eligible failures within a configurable limit.
- Uses exponential backoff between retry attempts.
- Creates a fresh database session for every persistence attempt.
- Stops retrying permanent database errors.
- Avoids automatic retries when a commit outcome is uncertain.

### Commit Outcome Protection

A connection failure during commit introduces uncertainty. The database might have committed the transaction even though the application did not receive confirmation.

The pipeline identifies uncertain commit outcomes and stops automatic retries and failure auditing. This avoids duplicate writes and misleading execution records.

### Data Quality Before Loading

Invalid records are separated before they reach the main patient table. Their original payloads and validation reasons are retained for investigation.

### Idempotent Database Loading

PostgreSQL conflict handling prevents repeated pipeline executions from creating duplicate patient records. Existing records are updated when their patient IDs conflict with incoming records.

### Version-Controlled Database Schema

Alembic manages database schema changes through versioned migration scripts. Normal application startup does not automatically create or modify database tables.

### Database Integration Testing

The project includes opt-in PostgreSQL integration tests that exercise real database interactions.

These tests verify database connectivity, persistence of patients and rejected records, ETL execution tracking, and transaction rollback. A dedicated test database and transaction-isolation fixture protect the database from unintended changes.

---

## 🛠 Technology Stack

| Technology | Purpose |
|---|---|
| Python | ETL implementation |
| Pandas | Data processing and transformation |
| PostgreSQL | Centralized relational database |
| SQLAlchemy | Database access, ORM, and transaction management |
| Alembic | Database schema versioning and migrations |
| OpenPyXL | Excel file extraction |
| PyYAML | YAML configuration loading |
| python-dotenv | Environment variable management |
| psycopg2-binary | PostgreSQL database connectivity |
| Pytest | Automated unit and integration testing |
| Git | Version control |
| Python Logging | Application logging and troubleshooting |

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
                   │ ETLRunRepository • DataQualityReport        │
                   │ StageTimer • Centralized Logging            │
                   │                                             │
                   │              PostgreSQL                     │
                   │                etl_runs                     │
                   └─────────────────────────────────────────────┘

                   Database Reliability
                          │
             ┌────────────┼─────────────┐
             ▼            ▼             ▼
         SQLAlchemy    Retry Logic   Transaction
         Sessions      & Backoff     Management
             │            │             │
             └────────────┼─────────────┘
                          │
                          ▼
                  Fresh Session Retries
                  Commit Outcome Protection

                   Database Schema Management
                              │
                              ▼
                         Alembic

                   Database Integration Testing
                              │
                              ▼
                   Dedicated PostgreSQL Test DB
                              │
                              ▼
                   Transaction Rollback Fixture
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
│   │   ├── models.py
│   │   └── retry.py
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
│   │   ├── profiler.py
│   │   └── report.py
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
│   ├── integration/
│   │   ├── conftest.py
│   │   ├── test_persistence.py
│   │   └── test_postgres_connection.py
│   │
│   ├── test_cleaner.py
│   ├── test_config_loader.py
│   ├── test_data_quality_report.py
│   ├── test_database_retry.py
│   ├── test_etl_pipeline.py
│   ├── test_extractor_factory.py
│   ├── test_json_extractor.py
│   ├── test_orchestrator.py
│   ├── test_profiler.py
│   ├── test_run_tracker.py
│   ├── test_settings.py
│   ├── test_standardizer.py
│   ├── test_timer.py
│   └── test_validator.py
│
├── .env.example
├── .gitignore
├── alembic.ini
├── LICENSE
├── main.py
├── pytest.ini
├── README.md
└── requirements.txt
```

---

## 🔄 ETL Workflow

### 1. Extraction

The pipeline identifies the appropriate extractor through `ExtractorFactory`.

```python
extractor = ExtractorFactory.create(source_type)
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

### 9. Transaction Management and Retry Handling

The pipeline uses SQLAlchemy sessions to manage database transactions.

Each persistence attempt follows this sequence:

```text
Create fresh database session
          │
          ▼
Save ETL execution record
          │
          ▼
Flush execution record
          │
          ▼
Save rejected records
          │
          ▼
Load valid records
          │
          ▼
Update execution metrics
          │
          ▼
Commit transaction
```

All persistence operations belong to one transaction. A failure before a successful commit triggers rollback.

For eligible transient database failures, the pipeline retries persistence using a fresh session. Extraction, profiling, transformation, and validation do not run again.

The retry mechanism uses exponential backoff and configurable retry limits.

A connection failure during commit introduces a separate risk. The database might have committed the transaction even though the application did not receive confirmation.

The pipeline identifies these uncertain outcomes and stops automatic retries and failure auditing.

For confirmed failures, the pipeline records a failed execution through an independent database session.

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

The pipeline also produces consolidated data-quality reports containing:

- Extracted record count
- Dataset dimensions
- Missing values
- Duplicate rows
- Valid record count
- Rejected record count
- Validation issue totals
- Validation issue counts by rule

These metrics provide visibility into both dataset quality and pipeline execution.

### 12. Logging

Centralized logging provides operational visibility and supports troubleshooting.

Example log output:

```text
2026-07-27 07:30:06,603 | INFO | Starting extraction
2026-07-27 07:30:06,642 | INFO | Extracted 3 records
2026-07-27 07:30:06,665 | INFO | Standardizing columns
```

The pipeline also logs:

- Per-source execution summaries
- Successful and failed source counts
- Total loaded records
- Stage execution durations
- Transient database retry attempts
- Persistence failures and rollback errors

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

It coordinates processing without tightly coupling individual stages. During extraction and transformation, the database session is not required. Each persistence attempt receives its own session.

---

## 🎯 Engineering Challenges Addressed

| Challenge | Solution |
|---|---|
| Heterogeneous Source Schemas | Source-specific standardization into a canonical schema |
| Poor Source Data Quality | Transformation, validation, and valid/rejected record separation |
| Duplicate Records | `DuplicatePatientIdRule` |
| Database Conflicts | PostgreSQL `ON CONFLICT` upsert |
| Pipeline Failures | SQLAlchemy transactions, rollback, and independent failed-run tracking |
| Transient Database Failures | SQLSTATE classification, controlled retries, and exponential backoff |
| Failed Transaction Reuse | Fresh database session for every persistence attempt |
| Uncertain Commit Outcomes | Stop automatic retries and failure auditing |
| Operational Troubleshooting | Centralized logging, ETL execution history, stage timing, and rejected-record tracking |
| Data Quality Visibility | Consolidated profiling and validation reports |
| Schema Evolution | Alembic version-controlled database migrations |
| Multiple Source Execution | YAML-based source configuration and independent source-level orchestration results |
| Database Integration Verification | Real PostgreSQL tests with isolated transaction rollback |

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

#### 6. Configure database retry settings

The pipeline supports configurable retry limits and delays.

```env
DB_MAX_RETRIES=3
DB_RETRY_BASE_DELAY=1.0
DB_RETRY_MAX_DELAY=8.0
```

| Variable | Description | Default |
|---|---|---|
| `DB_MAX_RETRIES` | Maximum number of retries after the initial attempt | `3` |
| `DB_RETRY_BASE_DELAY` | Initial retry delay in seconds | `1.0` |
| `DB_RETRY_MAX_DELAY` | Maximum retry delay in seconds | `8.0` |

The retry mechanism uses exponential backoff.

A retry limit of three allows up to four total persistence attempts, including the initial attempt.

#### 7. Apply database migrations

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

#### 8. Run the ETL pipeline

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

The project uses `pytest` for automated unit and PostgreSQL integration testing.

The project contains 80 automated tests:

- 77 unit tests, run by default.
- 3 PostgreSQL integration tests, which require explicit opt-in.

### Run the Unit Test Suite

Run the complete default test suite:

```bash
python -m pytest -v
```

Expected result:

```text
77 passed, 3 skipped
```

The three integration tests skip automatically unless the opt-in environment variable is set.

### Run a Specific Test Module

```bash
python -m pytest tests/test_validator.py -v
```

### Run PostgreSQL Integration Tests

The integration tests exercise real PostgreSQL interactions rather than mocked database sessions.

They verify:

- PostgreSQL database connectivity.
- The expected Alembic migration revision.
- Patient, rejected-record, and ETL execution persistence.
- Database transaction rollback after a persistence failure.

The integration tests require a dedicated PostgreSQL test database with the following configuration:

| Setting | Required value |
|---|---|
| Database name | `healthcare_dw_migration_test` |
| Alembic revision | `cb83a997ea91` |
| Opt-in environment variable | `RUN_POSTGRES_INTEGRATION=1` |

The database must have the project migrations applied before running the tests.

In Windows PowerShell:

```powershell
$env:RUN_POSTGRES_INTEGRATION = "1"
python -m pytest tests/integration -v
Remove-Item Env:RUN_POSTGRES_INTEGRATION
```

In Linux/macOS:

```bash
RUN_POSTGRES_INTEGRATION=1 python -m pytest tests/integration -v
```

Expected integration test result:

```text
3 passed
```

### Integration Test Database Safety

The integration fixture applies several safeguards:

- Requires explicit opt-in through `RUN_POSTGRES_INTEGRATION=1`.
- Verifies `DATABASE_NAME` matches `healthcare_dw_migration_test`.
- Checks the actual connected PostgreSQL database.
- Verifies the expected Alembic revision.
- Uses a dedicated SQLAlchemy engine with `NullPool`.
- Wraps each test in an outer database transaction.
- Rolls back the outer transaction during fixture teardown.
- Does not create or modify tables through `Base.metadata.create_all()`.

These safeguards prevent integration tests from running against the normal application database.

### Test Coverage

The automated test suite covers:

- Source configuration validation
- Extractor factory selection
- CSV, Excel, and JSON extraction
- Data cleaning and schema standardization
- Patient data validation
- Dataset profiling
- Consolidated data-quality reporting
- Database retry classification
- Exponential backoff and retry limits
- Fresh-session persistence retries
- Retry exhaustion and failure auditing
- Uncertain commit outcome handling
- Pipeline execution timing
- Multi-source orchestration
- ETL execution tracking
- Application settings
- PostgreSQL database connectivity
- Patient and rejected-record persistence
- ETL execution persistence
- Database transaction rollback

---

## 📊 Current Capabilities

| Category | Capabilities |
|---|---|
| Extraction | CSV, Excel, JSON |
| Configuration | YAML-based source definitions and validation |
| Orchestration | Multi-source execution with independent source-level results |
| Profiling | Dataset dimensions, missing values, duplicate detection |
| Transformation | Column standardization, gender normalization, date normalization |
| Validation | Patient ID, duplicate patient ID, gender, date of birth, phone number |
| Data Quality Reporting | Consolidated profiling and validation metrics |
| Loading | PostgreSQL persistence with upsert support |
| Rejected Records | Original payload preservation, validation reasons, ETL run association |
| Transactions | Atomic persistence, rollback, independent failure tracking |
| Database Reliability | Transient error classification, exponential backoff, fresh-session retries, uncertain commit protection |
| Database Migrations | Alembic-based schema versioning and migration management |
| Monitoring | ETL execution tracking, stage-level timing, per-source execution summaries |
| Logging | Centralized execution and error logging |
| Unit Testing | 77 automated pytest tests |
| Integration Testing | 3 opt-in PostgreSQL integration tests with transaction rollback |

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
| Consolidated data-quality reporting | ✅ |
| Controlled database retry mechanisms | ✅ |
| Fresh-session persistence retries | ✅ |
| Uncertain commit outcome protection | ✅ |
| Pipeline execution summaries | ✅ |
| Retry and failure-handling tests | ✅ |
| PostgreSQL integration tests | ✅ |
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
| Data reconciliation | Low |
| Pipeline metrics dashboard | Low |
| Dockerized deployment | Low |
| CI/CD automation | Low |
| HL7 FHIR integration | Low |

---

## 💡 What This Project Demonstrates

This project demonstrates practical experience with:

| Category | Skills |
|---|---|
| Languages | Python, SQL |
| Databases | PostgreSQL |
| Libraries | Pandas, SQLAlchemy, OpenPyXL |
| Architecture | ETL, Data Integration, Data Harmonization |
| Quality | Data Validation, Data Quality, Data Warehousing |
| Patterns | Repository Pattern, Factory Pattern, Context Object |
| Testing | Unit Testing, PostgreSQL Integration Testing, Pytest, Failure Simulation |
| Observability | Logging, Execution Tracking, Stage Timing |
| Reliability | Database Transactions, Controlled Retries, Exponential Backoff, Upserts |
| Database Management | Alembic, Schema Versioning, Migrations |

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

### Why use fresh sessions for retries?

A failed transaction leaves a SQLAlchemy session in a state requiring rollback. Reusing the same session for another persistence attempt introduces unnecessary risk.

Creating a fresh session for each attempt gives every transaction a clean database interaction context.

### Why use exponential backoff?

Repeatedly retrying a failed database operation without delays increases pressure on an already struggling database.

Exponential backoff increases the delay between attempts while respecting a configured maximum. This gives the database time to recover.

### Why distinguish uncertain commit outcomes?

A connection failure during commit does not always mean the database rolled back the transaction.

The database might have committed successfully before the connection failed. Retrying blindly risks duplicate or inconsistent execution records.

The pipeline stops automatic retries when it detects an uncertain commit outcome.

### Why track execution history?

ETL pipelines are operational systems. Knowing whether a pipeline ran, how many records it processed, how long execution took, and whether execution failed is essential for troubleshooting.

### Why measure each stage?

Stage-level timing helps identify bottlenecks. As data volume increases, these measurements help identify where optimization is needed.

### Why use Alembic instead of creating tables during application startup?

Database schema changes need controlled versioning. Alembic provides migration history, repeatable schema upgrades, and a clear separation between application execution and database lifecycle management.

### Why add PostgreSQL integration tests?

Unit tests verify individual components and simulate database interactions. Integration tests verify how those components behave against a real PostgreSQL database.

This project tests database connectivity, persistence, ETL run relationships, and transaction rollback using a dedicated test database.

The fixture uses an outer transaction and rolls back test changes after each test. This keeps the integration tests isolated from one another.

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