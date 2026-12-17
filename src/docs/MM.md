<details>
    <summary><b>Sprint-1</b></summary>

Excellent. This is exactly how I wanted us to approach it.

From now on, I'm going to mentor you like you're a junior data engineer joining a team. I'll explain not only "what" we're building, but "why" we're building it that way. Along the way, I'll point out interview questions, trade-offs, and how a senior engineer thinks about the problem.

---

# Sprint 1: Project Foundation

Today our goal is not to write ETL code.

Our goal is to build the foundation.

Many beginners think software development starts with code.

It doesn't.

It starts with architecture.

Think of constructing a hospital. You don't install medical equipment before laying the foundation.

The same principle applies here.

---

# What are we building?

Imagine the Ministry of Health receives data from three hospitals every night.

Hospital A exports:

```
patients.csv
```

Hospital B exports:

```
patients.xlsx
```

Hospital C exposes:

```
patients.json
```

Our system will automatically:

```
Extract
        ↓
Transform
        ↓
Validate
        ↓
Load
        ↓
PostgreSQL
```

Later we'll introduce:

```
Airflow
```

to schedule this every night.

Eventually the architecture will look like this:

```text
                    CSV
                     │
                     │
                 Excel Files
                     │
                     │
                  JSON Files
                     │
                     ▼
              Extract Layer
                     │
                     ▼
             Transform Layer
                     │
                     ▼
             Validation Layer
                     │
                     ▼
                Load Layer
                     │
                     ▼
          PostgreSQL Data Warehouse
                     │
             Analytics Tables
                     │
                  Dashboards
```

Notice something.

Every layer has exactly one responsibility.

This is one of the most important engineering principles you'll learn.

> A module should have one reason to change.

Interviewers love asking about this because it leads into discussions of maintainability and testing.

---

# Choosing a Project Structure

A common beginner project looks like this:

```
project/
    main.py
    helper.py
    utils.py
```

It works...

...until the project grows to 20 files.

Then everything becomes difficult to navigate.

Instead, we'll organize the project by responsibility.

```
healthcare-data-integration-etl/
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── reports/
│
├── src/
│   ├── extract/
│   ├── transform/
│   ├── validate/
│   ├── load/
│   ├── database/
│   ├── utils/
│   └── config/
│
├── tests/
│
├── logs/
│
├── docs/
│
├── .env.example
├── .gitignore
├── README.md
├── requirements.txt
└── main.py
```

Let's understand every folder.

---

## data/

Stores datasets.

```
raw/
```

Original files.

Never modify these.

Think of them as evidence.

If something goes wrong later, you always have the originals.

---

```
processed/
```

Cleaned datasets.

These are ready to load.

---

```
reports/
```

Validation reports.

For example:

```
validation_report_2026_07_17.csv
```

showing:

```
Missing IDs

Duplicate Patients

Invalid Dates

Negative Ages
```

---

## src/

Contains all application code.

You'll notice something.

We don't have

```
helpers.py
```

or

```
utilities.py
```

with hundreds of unrelated functions.

Everything has a clear home.

---

### extract/

Responsible only for reading data.

Examples:

```
csv_extractor.py

excel_extractor.py

json_extractor.py
```

They never clean data.

They never validate data.

They only read.

---

### transform/

Responsible for cleaning.

Examples:

```
normalize_gender()

parse_dates()

remove_duplicates()
```

---

### validate/

Checks whether data is acceptable.

Examples:

```
patient_id exists

date format valid

age >= 0

gender valid
```

---

### load/

Everything related to PostgreSQL.

Nothing else.

---

### database/

Contains:

- database connection
- SQLAlchemy engine
- sessions
- models

---

### utils/

Reusable pieces.

Examples:

- logger
- file utilities
- date helpers

---

### config/

Configuration.

Environment variables.

Settings.

Database URLs.

---

## logs/

Application logs.

Example:

```
etl.log
```

Instead of:

```
print("Error")
```

we'll write structured logs like:

```
INFO  Connected to PostgreSQL

INFO  Reading CSV

WARNING 12 duplicate records removed

ERROR Invalid patient ID
```

This becomes invaluable when troubleshooting.

---

## docs/

Architecture.

Flow diagrams.

Design decisions.

Future developers shouldn't have to reverse-engineer the project.

---

## tests/

Every production project should include tests.

We'll add them after the pipeline is working.

---

# Why `src/`?

This is a common interview question.

Without `src/`:

```
README.md

main.py

database.py

loader.py

transform.py

extract.py

...
```

The project root becomes cluttered.

With `src/`:

```
root

documentation

configuration

application code
```

are clearly separated.

Many Python teams use this layout because it scales well.

---

# Our First Real Commit

Now we create the directory structure and placeholder files.

```bash
mkdir -p data/raw data/processed data/reports
mkdir -p src/extract src/transform src/validate src/load src/database src/utils src/config
mkdir tests docs logs

touch README.md
touch requirements.txt
touch .gitignore
touch .env.example
touch main.py
```

---

# Interview Insight

Here's a question you might get:

> Why did you separate Extract, Transform, Validate, and Load into different modules?

A strong answer is:

> "Each stage has a single responsibility. Separating them improves maintainability, testing, and reuse. For example, if the data source changes from CSV to an API, only the Extract layer changes. If business rules change, only the Transform or Validation layer changes. This reduces coupling and makes the pipeline easier to extend."

That's the kind of reasoning that distinguishes someone who understands architecture from someone who only knows syntax.

---

We're officially building this as a production-grade data engineering project. The next milestone is one of the most important because we'll set up the Python environment, dependency management, code quality tools, and configuration in a way that mirrors what you'd find on a professional engineering team. From that point onward, every feature we add will fit into a solid foundation.

</details>

<br/><hr/><br/>

<details>
    <summary><b>Sprint-2</b></summary>

Perfect. Before writing any ETL logic, we need to establish our development environment. This is another area where interviewers often separate people who have built projects from those who only followed tutorials.

# Sprint 2: Python Environment & Dependency Management

## Step 1: Create a Virtual Environment

Inside the project root:

```bash
python -m venv .venv
```

Activate it:

### Windows PowerShell

```bash
.venv\Scripts\Activate.ps1
```

### Git Bash

```bash
source .venv/Scripts/activate
```

### Linux/macOS

```bash
source .venv/bin/activate
```

You should now see:

```bash
(.venv)
```

at the beginning of your terminal prompt.

---

## Why use a virtual environment?

Imagine:

Project A:

```text
pandas==2.1
```

Project B:

```text
pandas==3.0
```

Without virtual environments, dependencies from one project can break another.

A virtual environment gives each project its own isolated dependencies.

Interview question:

> Why use virtual environments?

Answer:

> Virtual environments isolate project dependencies, prevent version conflicts, improve reproducibility, and ensure every developer runs the project with the same package versions.

---

# Step 2: Create `.gitignore`

Add:

```gitignore
# Virtual environments
.venv/

# Environment variables
.env

# Python cache
__pycache__/
*.py[cod]

# Logs
logs/

# IDE files
.vscode/
.idea/

# OS files
.DS_Store
Thumbs.db

# Test coverage
.coverage
htmlcov/

# Pytest cache
.pytest_cache/

# Build artifacts
dist/
build/
*.egg-info/

# Jupyter
.ipynb_checkpoints/
```

---

## Why don't we commit `.venv`?

Because:

- It is huge.
- It differs across operating systems.
- Dependencies belong in `requirements.txt`.
- Every developer should generate it locally.

---

# Step 3: Install Our Initial Dependencies

```bash
pip install pandas
pip install sqlalchemy
pip install psycopg2-binary
pip install python-dotenv
pip install openpyxl
```

Instead of installing one by one, you can also do:

```bash
pip install pandas sqlalchemy psycopg2-binary python-dotenv openpyxl
```

---

## Why each dependency?

### pandas

For reading and transforming datasets.

```python
pd.read_csv()
pd.read_excel()
pd.read_json()
```

---

### sqlalchemy

Database ORM and connection management.

We'll use it to interact with PostgreSQL cleanly.

---

### psycopg2-binary

PostgreSQL driver.

SQLAlchemy uses it underneath to communicate with PostgreSQL.

---

### python-dotenv

Loads environment variables from `.env`.

Never hardcode:

```python
password = "admin123"
```

We'll instead use:

```python
DATABASE_URL=...
```

---

### openpyxl

Allows Pandas to read Excel files.

Without it:

```python
pd.read_excel()
```

fails.

---

# Step 4: Freeze Dependencies

After installation:

```bash
pip freeze > requirements.txt
```

This creates reproducible environments.

Another developer only needs:

```bash
pip install -r requirements.txt
```

---

# Current Project State

```text
healthcare-data-integration-etl/
│
├── data/
├── docs/
├── logs/
├── src/
├── tests/
├── .env.example
├── .gitignore
├── requirements.txt
├── README.md
└── main.py
```

And now:

```text
✔ Virtual environment
✔ Dependency management
✔ PostgreSQL driver
✔ Pandas
✔ SQLAlchemy
✔ dotenv
✔ Excel support
✔ Git ignore rules
```

This is already much closer to how a real Python data engineering project starts than most ETL tutorials.

Next, we'll configure environment variables and PostgreSQL, then build our first production-grade database connection layer. That database layer will remain untouched while the entire ETL pipeline grows around it, which is exactly what good architecture aims for.

</details>

<br/><hr/><br/>

<details>
    <summary><b>Sprint-3</b></summary>

Excellent. This is where our project starts looking like something you'd find inside a real company.

Up to now we've prepared the workspace.

Now we're going to answer a question every ETL project has to solve:

> "How does the application know which database to connect to?"

Many beginners write something like this:

```python
connection = psycopg2.connect(
    host="localhost",
    database="healthcare_db",
    user="postgres",
    password="1234"
)
```

This works...

...until you push the code to GitHub.

Now everyone knows your database password.

Never do this.

---

# Sprint 3: Configuration Management

## What is Configuration?

Configuration is information your application needs that changes depending on where it runs.

For example:

On your laptop

```text
Database = localhost
```

On production

```text
Database = 10.1.3.52
```

Notice something.

The code is identical.

Only the configuration changes.

That's why we separate configuration from application logic.

---

# Step 1

Let's create our configuration files.

Inside:

```
src/config/
```

create

```
settings.py
```

Our project now becomes

```
src/

    config/

        settings.py
```

---

# Why "settings.py"?

Because later it will become the single place responsible for loading:

- Database URL

- Log level

- Data folders

- API URLs

- Batch size

- Retry counts

- Timeouts

Instead of searching your project for

```
localhost
```

you'll simply open

```
settings.py
```

---

# Step 2

Create

```
.env
```

This file is NOT committed.

Inside it:

```text
DATABASE_HOST=localhost
DATABASE_PORT=5432
DATABASE_NAME=healthcare_dw
DATABASE_USER=postgres
DATABASE_PASSWORD=your_password
```

Notice we separated every value.

Later we'll assemble them into a connection string.

---

# Why not only store DATABASE_URL?

Because beginners learn more from seeing every component individually.

Eventually we'll generate

```
postgresql://postgres:password@localhost:5432/healthcare_dw
```

from these pieces.

Understanding this makes debugging much easier.

---

# Step 3

Update

```
.env.example
```

This file IS committed.

```text
DATABASE_HOST=localhost
DATABASE_PORT=5432
DATABASE_NAME=healthcare_dw
DATABASE_USER=your_username
DATABASE_PASSWORD=your_password
```

Never commit real secrets.

Only placeholders.

This tells another developer

> "Here's what environment variables you need."

---

# Step 4

Now let's write our first production Python module.

`src/config/settings.py`

```python
from dataclasses import dataclass
from dotenv import load_dotenv
import os

load_dotenv()


@dataclass(frozen=True)
class Settings:
    database_host: str
    database_port: int
    database_name: str
    database_user: str
    database_password: str


settings = Settings(
    database_host=os.getenv("DATABASE_HOST", "localhost"),
    database_port=int(os.getenv("DATABASE_PORT", 5432)),
    database_name=os.getenv("DATABASE_NAME", "healthcare_dw"),
    database_user=os.getenv("DATABASE_USER", "postgres"),
    database_password=os.getenv("DATABASE_PASSWORD", ""),
)
```

---

## Why a `dataclass`?

You might wonder why we didn't do this:

```python
DATABASE_HOST = ...
DATABASE_PORT = ...
```

We could.

But a dataclass gives us a structured configuration object.

Later we can write:

```python
settings.database_name
```

instead of

```python
os.getenv(...)
```

everywhere.

One source of truth.

---

## Why `frozen=True`?

This makes the object immutable.

Once loaded:

```python
settings.database_host
```

cannot accidentally become

```python
settings.database_host = "google.com"
```

Configuration should not change while the application is running.

---

# Step 5

Let's verify everything works.

Update `main.py` temporarily:

```python
from src.config.settings import settings


def main():
    print(settings)


if __name__ == "__main__":
    main()
```

Run

```bash
python main.py
```

You should see something like

```
Settings(
    database_host='localhost',
    database_port=5432,
    database_name='healthcare_dw',
    database_user='postgres',
    database_password='********'
)
```

(Your password will display as plain text unless you customize the representation. We'll improve that later.)

---

# Why are we testing so early?

Because every layer should be verified before building on top of it.

Imagine spending two days building an ETL pipeline only to discover your environment variables never loaded correctly.

Professional teams validate each layer as they go.

---

# Git Commit

```bash
git add .

git commit -m "feat: add environment-based application configuration"
```

Notice we switched from `chore` to `feat`.

Why?

Because this commit introduces actual application functionality. The application now knows how to load its configuration, which is a user-facing capability of the system, even though it's foundational.

---

# Interview Discussion

Here's a question I often ask junior engineers:

> "Why don't you call `os.getenv()` everywhere you need a configuration value?"

A strong answer would be:

> "I centralize configuration in a dedicated settings module so the application has a single source of truth. It avoids duplicated environment lookups, improves readability, makes testing easier by allowing the settings object to be mocked or replaced, and keeps configuration separate from business logic."

That answer shows you understand software design, not only Python syntax.

---

### Before we continue

The next sprint is where the ETL project truly begins. We'll install PostgreSQL, create our data warehouse schema, learn why ETL projects use staging tables, and build a reusable database connection layer with SQLAlchemy. That database layer will support every extraction, transformation, and loading step that follows. This is also where you'll start learning concepts such as transactions, connection pooling, sessions, and why data engineers rarely write raw database connection code throughout their projects.

</details>

<br/><hr/><br/>

<details>
    <summary><b>Sprint-4</b></summary>

This is my favorite part because we're about to build the foundation that every ETL pipeline depends on.

From this point forward, think like a data engineer, not a Python developer.

A Python developer asks:

> "How do I connect to PostgreSQL?"

A data engineer asks:

> "How should I design the warehouse so millions of records remain manageable?"

Those are two very different questions.

---

# Sprint 4: Designing the Data Warehouse

Before writing SQLAlchemy code, we need to answer another important question.

## What data are we integrating?

Remember our scenario.

Three hospitals send patient records every night.

Hospital A

```text
patients.csv
```

Hospital B

```text
patients.xlsx
```

Hospital C

```text
patients.json
```

They don't all follow the same format.

Hospital A

| Patient ID | Name  | Gender | Birth Date |
| ---------- | ----- | ------ | ---------- |
| P001       | Alice | F      | 1999-01-15 |

Hospital B

| ID   | Full Name   | Sex    | DOB        |
| ---- | ----------- | ------ | ---------- |
| P001 | Alice Smith | Female | 15/01/1999 |

Hospital C

```json
{
  "patient_id": "P001",
  "patient_name": "Alice Smith",
  "gender": "female",
  "date_of_birth": "1999-01-15"
}
```

Our ETL pipeline will standardize these into one format.

---

# Where do we put the raw data?

Many beginners load directly into the final table.

Don't.

Professional ETL pipelines almost always use a staging layer.

The flow becomes:

```text
CSV / Excel / JSON
          │
          ▼
     Staging Tables
          │
          ▼
 Transformation
          │
          ▼
 Validation
          │
          ▼
 Warehouse Tables
```

Why?

Suppose today's data contains 50,000 records.

One thousand are invalid.

If you loaded directly into production tables, you've already polluted your warehouse.

Instead:

```
Raw Data

↓

Staging

↓

Validate

↓

Warehouse
```

The warehouse only receives trusted data.

This is an important interview topic.

---

# Our Database Design

We'll keep it simple but realistic.

```
healthcare_dw

│

├── staging_patients

├── patients

├── etl_job_runs

└── data_quality_reports
```

Let's examine each table.

---

## staging_patients

Temporary storage.

Contains exactly what hospitals send.

No cleaning.

No transformations.

Purpose:

- Debugging
- Auditing
- Validation

---

## patients

Final warehouse table.

Every record is:

- Clean
- Valid
- Standardized
- Analytics-ready

---

## etl_job_runs

Tracks every pipeline execution.

Example

| Run ID | Started | Finished | Status  |
| ------ | ------- | -------- | ------- |
| 1      | 08:00   | 08:01    | Success |

Large companies always monitor ETL jobs.

If someone asks:

> "Did yesterday's pipeline run?"

The answer comes from this table.

---

## data_quality_reports

Stores validation results.

Example

| Rule               | Failed |
| ------------------ | ------ |
| Missing IDs        | 5      |
| Invalid DOB        | 12     |
| Duplicate Patients | 8      |

Instead of searching log files, analysts query this table.

---

# Folder Structure Update

Our project grows.

```
src/

    database/

        connection.py

        models.py

        init_db.py
```

Notice something.

Each file has one job.

```
connection.py
```

Creates database connections.

---

```
models.py
```

Defines tables.

---

```
init_db.py
```

Creates the database schema.

Single Responsibility Principle again.

---

# SQLAlchemy Architecture

We'll use SQLAlchemy because it separates concerns cleanly.

```
Application

↓

SQLAlchemy ORM

↓

PostgreSQL Driver

↓

PostgreSQL
```

We write Python.

SQLAlchemy translates it into SQL.

The PostgreSQL driver sends the SQL to the database.

---

# Why SQLAlchemy?

Interview question:

> "Why not use psycopg2 directly?"

A good answer:

- Cleaner code
- Easier maintenance
- Connection pooling
- Transaction management
- Database portability
- ORM support when appropriate
- Strong ecosystem

We still use `psycopg2` underneath, but SQLAlchemy manages much of the repetitive work.

---

# What Happens Next?

The next sprint is where we'll write our first "real" backend code.

We'll build:

```
Database Engine

↓

Session Factory

↓

Connection Test

↓

Automatic Schema Creation
```

You'll learn:

- What an engine is
- What a session is
- Why sessions are not connections
- What connection pooling is
- How transactions work
- Why ETL pipelines rely on transactions to protect data integrity
- How SQLAlchemy organizes database access

This is where the project starts to feel like a production data engineering system rather than a collection of scripts.

One small suggestion before we move on: after a few more foundational sprints, we'll create our first sample datasets and run the pipeline end to end. Seeing data move from raw files into a PostgreSQL warehouse will make every concept we've covered feel much more concrete and easier to remember.

</details>

<br/><hr/><br/>

<details>
<summary><b>Sprint-5</b></summary>

This is the point where we stop talking about architecture and start building the engine that powers the entire ETL pipeline.

Everything we build after this will rely on the database layer.

This is exactly why we're spending time getting it right.

---

# Sprint 5: Building the Database Layer

## First, let's answer a question.

Suppose I ask you:

> "How does SQLAlchemy talk to PostgreSQL?"

Many people answer:

> "Through a connection."

That's true, but incomplete.

The flow is actually:

```text
Your Python Code
        │
        ▼
SQLAlchemy Session
        │
        ▼
SQLAlchemy Engine
        │
        ▼
Connection Pool
        │
        ▼
psycopg2 Driver
        │
        ▼
PostgreSQL
```

Every layer has a purpose.

Let's understand each one.

---

# The Engine

Think of the Engine as the application's gateway to the database.

It knows:

- Which database we're using.
- Where it's located.
- Which driver to use.
- How to create connections.
- How to reuse existing connections.

It does not execute your business logic.

It simply manages access to the database.

Interview question:

> What is a SQLAlchemy Engine?

Answer:

> The Engine is the central object responsible for managing database connectivity. It creates and manages a pool of database connections and serves as the entry point for communicating with the database.

---

# Why Connection Pooling?

Imagine 100 users start the ETL job at the same time.

Without pooling:

```text
Request 1 → Open Connection
Request 2 → Open Connection
Request 3 → Open Connection
...
```

Opening database connections is expensive.

Instead:

```text
Pool

Connection 1
Connection 2
Connection 3
Connection 4

Reuse
Reuse
Reuse
Reuse
```

The Engine keeps a pool of reusable connections.

This is one reason SQLAlchemy scales well.

---

# Creating `connection.py`

```python
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from src.config.settings import settings

DATABASE_URL = (
    f"postgresql://{settings.database_user}:"
    f"{settings.database_password}@"
    f"{settings.database_host}:"
    f"{settings.database_port}/"
    f"{settings.database_name}"
)

engine = create_engine(
    DATABASE_URL,
    echo=False,
    future=True,
)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
)
```

---

## Let's understand every line.

### `DATABASE_URL`

This builds:

```text
postgresql://postgres:password@localhost:5432/healthcare_dw
```

This is the standard PostgreSQL connection string.

---

### `create_engine()`

This creates the Engine.

Notice something important.

It does not connect immediately.

It waits until the first query.

This behavior is called lazy connection.

Interview question:

> Does `create_engine()` immediately connect to PostgreSQL?

Answer:

> No. SQLAlchemy creates the Engine immediately, but establishes a database connection only when one is first needed.

---

### `echo=False`

If you change it to:

```python
echo=True
```

Every SQL query appears in the terminal.

Very useful while learning.

Later we'll replace this with structured logging.

---

### `future=True`

Enables SQLAlchemy's modern 2.x behavior.

Good practice for new projects.

---

# What is `SessionLocal`?

This confuses many beginners.

A Session is not a database connection.

Think of it like this.

```text
Engine
      │
Creates Sessions
      │
Session performs work
      │
Connection borrowed from pool
      │
Connection returned to pool
```

The Session manages your interaction with the database.

It tracks:

- Inserts
- Updates
- Deletes
- Transactions

Interview question:

> Why don't we use the Engine directly?

Answer:

> Because the Session provides a higher-level interface for working with the database. It manages transactions, tracks object changes, and coordinates communication with the Engine.

---

# Why `autocommit=False`?

Imagine this ETL job.

```text
Insert Patient

Insert Visit

Insert Laboratory Result
```

Then suddenly:

```text
Power Failure
```

Without transactions:

```text
Patient inserted

Visit inserted

Laboratory missing
```

The database becomes inconsistent.

Instead:

```text
BEGIN

Insert Patient

Insert Visit

Insert Lab

COMMIT
```

If anything fails:

```text
ROLLBACK
```

Everything is undone.

This is one of the most important guarantees in ETL.

Either all related data is loaded, or none of it is.

---

# Testing the Connection

Create a temporary `main.py`.

```python
from sqlalchemy import text

from src.database.connection import engine


def main():
    with engine.connect() as connection:
        result = connection.execute(text("SELECT version();"))

        print(result.scalar())


if __name__ == "__main__":
    main()
```

Run:

```bash
python main.py
```

Expected output:

```text
PostgreSQL 17.x ...
```

If you see the PostgreSQL version, your Engine works.

---

# What if it fails?

This is another interview opportunity.

Suppose you get:

```text
OperationalError
```

How would you debug?

A systematic approach:

1. Is PostgreSQL running?
2. Does the database exist?
3. Is the username correct?
4. Is the password correct?
5. Is the port correct?
6. Is the `.env` file loading?
7. Can I connect using `psql`?

Interviewers value this methodical troubleshooting process.

---

# What We've Built So Far

```text
src/

config/
    settings.py

database/
    connection.py
    models.py
    init_db.py
```

We now have:

- Configuration management.
- Environment-based settings.
- PostgreSQL connection.
- SQLAlchemy Engine.
- Session factory.
- Connection pooling.
- Transaction support.

Notice that we still haven't created a single table. That's intentional.

A common mistake is to jump straight into writing SQL. Experienced engineers first establish reliable connectivity. Only then do they define the schema.

## Next Sprint: Designing the Warehouse Schema

This is where the project starts to resemble a real healthcare data warehouse. We'll design the tables, discuss normalization versus denormalization, explain why ETL pipelines often use staging tables, define SQLAlchemy models, and automatically create the database schema. By the end of that sprint, you'll have a functioning PostgreSQL warehouse ready to receive healthcare data.

</details>

<br/><hr/><br/>

<details>
    <summary><b>Sprint-6</b></summary>

Awesome. We've reached the point where we're no longer building infrastructure. We're now designing the data model.

This is one of the most important parts of the project because **bad database design is expensive to fix later**.

A senior data engineer spends far more time thinking about the schema than writing code.

---

# Sprint 6: Designing the Data Warehouse Schema

Let's pause coding for a minute and think like engineers.

## The question

If the Ministry of Health asks:

> "How many patients visited Hospital A last month?"

Where does that information come from?

It comes from data that was extracted from many systems, standardized, validated, and stored in a warehouse.

Our warehouse is going to be the **single source of truth**.

---

# OLTP vs OLAP

Before creating tables, you need one concept every ETL engineer should know.

There are two kinds of databases.

## OLTP (Operational Database)

This is where day-to-day work happens.

Example:

A receptionist registers a patient.

A doctor updates a diagnosis.

A nurse records a vaccination.

Characteristics:

- Many inserts
- Many updates
- Small transactions
- Fast writes
- Supports daily operations

Example:

```text
Hospital Management System
```

---

## OLAP (Data Warehouse)

This is where analysts work.

Nobody edits patient records here.

Instead they ask questions like:

- How many malaria cases this year?
- Which district has the highest vaccination rate?
- Average patient age?
- Monthly admissions?

Characteristics:

- Mostly reads
- Large analytical queries
- Historical data
- Optimized for reporting

Our project is building an **OLAP warehouse**, not a hospital management system.

This distinction comes up often in ETL interviews.

---

# Designing the Flow

Remember our architecture.

```text
CSV
Excel
JSON
      │
      ▼
Staging Tables
      │
      ▼
Transformation
      │
      ▼
Validation
      │
      ▼
Warehouse Tables
```

We'll now design those tables.

---

# Table 1: staging_patients

Purpose:

Receive raw data exactly as it arrives.

Example:

| source_system | patient_id | full_name   | gender | dob        |
| ------------- | ---------- | ----------- | ------ | ---------- |
| Hospital A    | P001       | Alice       | F      | 1999-01-15 |
| Hospital B    | P001       | Alice Smith | Female | 15/01/1999 |

Notice something.

We don't clean anything here.

Why?

Because staging is our audit trail.

If tomorrow someone asks:

> "Why was this patient rejected?"

We inspect staging.

---

Suggested columns

```text
id
source_system
patient_id
full_name
gender
date_of_birth
phone_number
district
loaded_at
```

---

# Table 2: patients

This is our warehouse.

Everything here is standardized.

Example

| patient_id | full_name   | gender | date_of_birth |
| ---------- | ----------- | ------ | ------------- |
| P001       | Alice Smith | Female | 1999-01-15    |

No duplicates.

No invalid dates.

No inconsistent gender values.

Everything is clean.

---

Suggested columns

```text
id
patient_id
full_name
gender
date_of_birth
phone_number
district
created_at
updated_at
```

Notice we keep timestamps.

Interview question:

> Why include created_at and updated_at?

Answer:

Because they provide auditability, support incremental processing, simplify debugging, and help identify when records were inserted or modified.

---

# Table 3: etl_job_runs

This is one of my favorite tables.

Imagine Airflow runs the pipeline every night.

How do we know yesterday succeeded?

This table.

Example

| id  | started_at | finished_at | status  | records_loaded |
| --- | ---------- | ----------- | ------- | -------------- |
| 17  | 00:00      | 00:01       | SUCCESS | 45,230         |

Now we have monitoring.

---

Suggested columns

```text
id
job_name
started_at
finished_at
status
records_processed
records_loaded
records_failed
error_message
```

---

# Table 4: data_quality_reports

Instead of only logging validation issues, we'll store them.

Example

| rule               | failed |
| ------------------ | ------ |
| Missing IDs        | 5      |
| Invalid DOB        | 9      |
| Duplicate Patients | 3      |

Analysts love this.

Managers love this.

Engineers love this.

---

Suggested columns

```text
id
rule_name
failed_records
report_date
notes
```

---

# Final Database Design

```text
healthcare_dw
│
├── staging_patients
│
├── patients
│
├── etl_job_runs
│
└── data_quality_reports
```

Simple.

Clean.

Realistic.

Easy to extend.

---

# Why not 20 tables?

Because we're building a portfolio project.

A good portfolio project shows engineering quality, not unnecessary complexity.

Later we can add:

- hospitals
- visits
- laboratory_results
- vaccinations
- diagnoses

The architecture won't change.

That's good design.

---

# Creating the SQLAlchemy Models

Create the base class first.

`src/database/models.py`

```python
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    """Base class for all ORM models."""
```

Why?

Every table inherits from `Base`.

Instead of repeating configuration.

---

Later we'll create:

```python
class StagingPatient(Base):
```

```python
class Patient(Base):
```

```python
class ETLJobRun(Base):
```

```python
class DataQualityReport(Base):
```

Each one becomes one table.

---

# Creating the Database

Now create `init_db.py`

```python
from src.database.connection import engine
from src.database.models import Base


def create_database():
    """Create all database tables."""
    Base.metadata.create_all(bind=engine)
```

This is one of SQLAlchemy's nicest features.

Instead of manually writing:

```sql
CREATE TABLE ...
```

SQLAlchemy generates the SQL for us.

---

Update `main.py`

```python
from src.database.init_db import create_database


def main():
    create_database()
    print("Database schema created successfully.")


if __name__ == "__main__":
    main()
```

Run:

```bash
python main.py
```

At this stage, nothing happens because we haven't defined any tables yet.

That's expected.

We only created the foundation.

---

# Interview Corner

Here's a question I've asked candidates:

> Why use a staging table instead of loading directly into the warehouse?

A strong answer:

> "The staging table preserves the raw source data exactly as received. It allows validation, auditing, troubleshooting, and replaying failed ETL jobs without requesting the source systems to resend data. Only validated and transformed records are promoted into the warehouse, ensuring analytical tables remain clean and reliable."

That answer immediately tells an interviewer you understand real-world ETL systems.

---

## One adjustment to our roadmap

Up to now, we've been building from the database outward. If we continue that way, we'll end up writing ORM models before we even know what the incoming data looks like.

In practice, data engineers often start by examining the source data first.

So after the next sprint, I'd like us to create realistic sample datasets from three hospitals (`patients.csv`, `patients.xlsx`, and `patients.json`) with intentionally inconsistent formats. We'll use those files to drive our schema and transformation rules. This mirrors how ETL projects are built in industry and will make every later decision feel much more natural.

</details>

<br/><hr/><br/>

<details>
    <summary><b>Sprint-7</b></summary>

I'm glad you brought us to this point because this is where I would intentionally change our approach.

This is something I would do on a real engineering team, and it's an important lesson.

## We've reached our first architecture review.

Up to now we've built:

```
Repository
✔
Project structure
✔
Configuration
✔
Database connection
✔
ORM foundation
✔
Schema initialization
✔
```

Everything looks good.

But...

I **would not continue creating ORM models yet.**

Why?

Because we don't yet know our source data.

And in ETL,

> The source data drives the warehouse design.

Not the other way around.

---

# This is how real ETL projects usually begin

Suppose the Ministry of Health comes to us.

They don't say

> "Build a patients table."

Instead they say

> "Here are exports from our systems."

Hospital A sends

```
patients.csv
```

Hospital B sends

```
patients.xlsx
```

Hospital C sends

```
patients.json
```

Our very first engineering task is not coding.

It's understanding the data.

Senior data engineers call this

> Source System Analysis

or

> Data Profiling

This is one of the most important ETL skills.

---

# Our roadmap changes slightly

Instead of

```
Database
↓

Extract
↓

Transform
```

We'll do

```
Understand source systems
↓

Profile data

↓

Design warehouse

↓

Extract

↓

Transform

↓

Validate

↓

Load
```

This is much closer to how professional ETL teams work.

---

# Sprint 7: Data Profiling

This sprint has zero business logic.

Our job is simply to understand our inputs.

We'll create three realistic datasets.

---

## Hospital A (CSV)

```
patients.csv
```

| Patient ID | Name        | Gender | DOB        | Phone      | District |
| ---------- | ----------- | ------ | ---------- | ---------- | -------- |
| P001       | Alice Smith | F      | 1999-01-15 | 0788123456 | Gasabo   |
| P002       | John Doe    | M      | 2001-03-11 | 0788456789 | Kicukiro |

---

## Hospital B (Excel)

```
patients.xlsx
```

| ID   | Full Name   | Sex    | Birth Date | Telephone     | District Name |
| ---- | ----------- | ------ | ---------- | ------------- | ------------- |
| P001 | Alice Smith | Female | 15/01/1999 | +250788123456 | Gasabo        |
| P003 | David Paul  | Male   | 2000-12-01 | 250788999111  | Nyarugenge    |

Notice the differences.

- ID instead of Patient ID
- Full Name instead of Name
- Sex instead of Gender
- Different date format
- Different phone format

This is exactly what ETL engineers deal with.

---

## Hospital C (JSON)

```json
[
  {
    "patient_id": "P004",
    "patient_name": "Jane Doe",
    "gender": "female",
    "dob": "1998-05-18",
    "phone": "0788000000",
    "district": "Gasabo"
  }
]
```

Different again.

---

# Why intentionally make them inconsistent?

Because if every source looked like this

```
Patient ID
Name
Gender
DOB
```

there would be almost no transformation work.

Real-world ETL exists because every source system has different conventions.

---

# Our project structure now becomes

```
healthcare-data-integration-etl/

data/

    raw/

        hospital_a/

            patients.csv

        hospital_b/

            patients.xlsx

        hospital_c/

            patients.json
```

Already this feels like a production project.

---

# What will we build next?

Not the Extract layer.

First we'll build a **Profiler**.

Most tutorials skip this.

Real companies don't.

The profiler will answer questions like:

```
How many rows?

Missing values?

Duplicate IDs?

Unique genders?

Date formats?

Invalid phone numbers?

Null percentages?
```

Imagine loading one million records.

Would you rather discover bad data:

After loading?

Or before?

Exactly.

Profiling is the first line of defense.

---

# The Profiler Module

We'll create

```
src/

    profiling/

        profiler.py
```

Notice something.

We didn't put this under

```
utils/
```

because profiling is a feature.

Not a helper.

This distinction matters in larger codebases.

---

# What will the profiler produce?

Instead of printing:

```
Rows: 100
```

We'll generate a report like:

```
==================================================
Healthcare Dataset Profile
==================================================

Source:
Hospital A

Rows:
2

Columns:
6

Missing Values:
0

Duplicate Patient IDs:
1

Gender Values:
F
M

Date Format:
YYYY-MM-DD

Phone Formats:
0788...
```

Later this becomes

```
profile_report.json
```

or

```
profile_report.csv
```

for auditing.

---

# First Data Engineering Principle

Everything we build from this point follows one rule:

> Never transform data you haven't profiled.

This principle saves companies thousands of debugging hours.

---

# Overview

This sprint consists of:

- Creating realistic datasets
- Creating the `profiling` package
- Adding placeholder `profiler.py`

---

## Before we write the profiler

I want to make one improvement to the entire project.

The datasets we've discussed are intentionally tiny so they're easy to read, but they won't teach you much about ETL.

Instead, we'll generate realistic datasets with around:

- 1,000 patients from Hospital A
- 1,000 patients from Hospital B
- 1,000 patients from Hospital C

We'll deliberately introduce:

- Missing values
- Duplicate patient IDs
- Invalid dates
- Different gender representations
- Different phone number formats
- Inconsistent district names
- Extra whitespace
- Mixed letter casing

This gives us about 3,000 records to process, which is large enough to make profiling, cleaning, validation, and loading meaningful while still being easy to run on your laptop.

From that point onward, every transformation and validation rule we write will solve a real problem visible in the data, exactly like an ETL engineer would experience on the job. I think this will make the project much more impressive on your resume and much more valuable for interviews.

</details>

<br/><hr/><br/>

<details>
    <summary><b>Sprint-8</b></summary>

I like where we are now because we've reached the point where we'll stop "building folders" and start behaving like data engineers.

This sprint is the first one where you'll write code that actually provides business value.

---

# Sprint 8: Data Profiling

## What is Data Profiling?

Imagine this conversation.

Manager:

> "Here are three datasets. Please build an ETL pipeline."

Junior Engineer:

> "Okay, I'll start cleaning the data."

Senior Engineer:

> "Wait. What does the data look like?"

This is data profiling.

You inspect the data before touching it.

---

## Why is profiling important?

Suppose Hospital A sends:

| Patient ID | Gender |
| ---------- | ------ |
| P001       | F      |
| P002       | M      |

Hospital B sends:

| ID   | Sex    |
| ---- | ------ |
| P003 | Female |
| P004 | Male   |

Hospital C sends:

| patient_id | gender |
| ---------- | ------ |
| P005       | female |
| P006       | FEMALE |

If you immediately transform the data, you might miss cases like `"FEMALE"` or `"female "`.

Profiling tells you exactly what exists so your transformation rules are based on facts rather than assumptions.

---

# Goal of this Sprint

We'll build a reusable profiling module that answers questions like:

- How many rows are in the dataset?
- How many columns?
- What are the column names?
- What data types does Pandas infer?
- How many missing values exist?
- How many duplicate rows exist?
- What are the unique values for categorical columns?
- What percentage of each column is missing?

This is the type of report a data engineer reviews before writing transformation logic.

---

# Project Structure Update

```text
src/
│
├── config/
├── database/
├── extract/
├── transform/
├── validate/
├── load/
├── profiling/
│   ├── __init__.py
│   └── profiler.py
│
└── utils/
```

Create the package:

```bash
mkdir src/profiling
touch src/profiling/__init__.py
touch src/profiling/profiler.py
```

---

# Designing Before Coding

A beginner might write:

```python
def profile_csv():
```

But then what happens when we want to profile Excel?

Or JSON?

We'd end up with:

```python
profile_csv()

profile_excel()

profile_json()
```

That's repetitive.

Instead, let's ask:

> What do all three formats have in common?

Answer:

Once they're loaded with Pandas, they're all `DataFrame` objects.

So our profiler shouldn't care whether the data came from CSV, Excel, JSON, or an API.

It should accept a `DataFrame`.

This is called programming to an abstraction.

---

# First Version of the Profiler

`src/profiling/profiler.py`

```python
from dataclasses import dataclass

import pandas as pd


@dataclass(frozen=True)
class DatasetProfile:
    rows: int
    columns: int
    column_names: list[str]
    data_types: dict[str, str]
    missing_values: dict[str, int]
    duplicate_rows: int


class DataProfiler:
    """Profiles pandas DataFrames."""

    def profile(self, dataframe: pd.DataFrame) -> DatasetProfile:
        return DatasetProfile(
            rows=len(dataframe),
            columns=len(dataframe.columns),
            column_names=list(dataframe.columns),
            data_types={
                column: str(dtype)
                for column, dtype in dataframe.dtypes.items()
            },
            missing_values=dataframe.isnull().sum().to_dict(),
            duplicate_rows=int(dataframe.duplicated().sum()),
        )
```

---

# Why a `DatasetProfile` dataclass?

Imagine returning a dictionary:

```python
return {
    "rows": ...
}
```

This works.

But a dataclass gives us:

- Type safety
- Autocompletion
- Better readability
- Easier testing
- Easier extension later

If tomorrow we add:

```python
memory_usage
```

or

```python
null_percentage
```

we only update the dataclass.

---

# Why a Class Instead of a Function?

Today our profiler is small.

Later we'll add:

- Memory usage
- Numeric summaries
- Date detection
- Invalid phone formats
- Duplicate patient IDs
- Outlier detection
- Data quality scoring

Putting everything inside one function would become messy.

A class gives us room to grow.

---

# Testing the Profiler

Let's temporarily use a tiny DataFrame.

```python
import pandas as pd

from src.profiling.profiler import DataProfiler

data = pd.DataFrame(
    {
        "patient_id": ["P001", "P002", "P002"],
        "gender": ["F", "M", None],
    }
)

profile = DataProfiler().profile(data)

print(profile)
```

Expected output:

```text
DatasetProfile(
    rows=3,
    columns=2,
    column_names=['patient_id', 'gender'],
    data_types={
        'patient_id': 'object',
        'gender': 'object'
    },
    missing_values={
        'patient_id': 0,
        'gender': 1
    },
    duplicate_rows=0
)
```

Notice something interesting.

The duplicate patient ID isn't counted as a duplicate row because the entire row is different.

This leads to an important lesson.

There are different kinds of duplicates:

- Duplicate rows
- Duplicate business keys (such as `patient_id`)

We'll handle business-key duplicates later in the validation layer.

---

# Interview Corner

Here's a question I'd expect for an ETL role:

> "Why profile data before writing transformation rules?"

A strong answer is:

> "Profiling gives an objective view of the incoming data. It reveals missing values, inconsistent formats, duplicates, unexpected categories, and inferred data types. Writing transformation rules without profiling often leads to incorrect assumptions and brittle pipelines. Profiling ensures that transformations are based on actual source data rather than expectations."

---

## Before the next sprint

This is where the project starts becoming exciting.

We'll stop creating sample DataFrames and build the first real ETL component: the **Extract layer**.

We'll design it so adding a new data source later, such as XML, Parquet, or a REST API, requires only creating a new extractor rather than changing existing code. That's the kind of extensible design interviewers like to see because it demonstrates you understand the Open/Closed Principle and how production ETL systems evolve over time.

</details>

<br/><hr/><br/>

<details>
    <summary><b>Sprint-9</b></summary>

This is where the ETL pipeline truly begins.

Up to now, we've built supporting infrastructure. Now we'll implement the first stage of ETL:

> Extract

This is also a good point to explain one of the biggest misconceptions beginners have.

Many people think Extract simply means:

```python
pd.read_csv(...)
```

That's not what a production Extract layer is.

Reading a file is only one small part of extraction.

A real Extract layer is responsible for:

- Locating data
- Reading data
- Verifying the source exists
- Handling failures
- Returning data in a standard format
- Logging what happened

Notice what it does not do:

- Clean data
- Remove duplicates
- Rename columns
- Validate records

Those belong to later stages.

Keeping these responsibilities separate is what makes an ETL pipeline maintainable.

---

# Sprint 9: Building the Extract Layer

## First Design Decision

Should we write:

```
extract_csv.py
extract_excel.py
extract_json.py
```

It would work.

But there's a problem.

What happens six months later when someone asks you to support:

- XML
- Parquet
- REST API
- SFTP
- Amazon S3

You keep adding more and more unrelated scripts.

Instead, we'll design the Extract layer around a common interface.

Our structure becomes:

```text
src/
└── extract/
    ├── __init__.py
    ├── base.py
    ├── csv_extractor.py
    ├── excel_extractor.py
    ├── json_extractor.py
    └── factory.py
```

This might feel like more work now, but it makes the project much easier to extend.

---

# Step 1: Create the Base Extractor

`src/extract/base.py`

```python
from abc import ABC, abstractmethod
from pathlib import Path

import pandas as pd


class BaseExtractor(ABC):
    """Abstract base class for all extractors."""

    @abstractmethod
    def extract(self, source: Path) -> pd.DataFrame:
        """Read data from a source and return a DataFrame."""
        raise NotImplementedError
```

---

## Why use an abstract base class?

Without one, every extractor might have a different method name.

For example:

```python
csv.load()
excel.read()
json.fetch()
```

That's inconsistent.

Instead, every extractor must implement:

```python
extract(...)
```

Now the rest of the application doesn't care where the data came from.

It only knows:

> "I have an extractor."

This is an example of programming to an interface.

---

# Step 2: CSV Extractor

`src/extract/csv_extractor.py`

```python
from pathlib import Path

import pandas as pd

from src.extract.base import BaseExtractor


class CSVExtractor(BaseExtractor):
    """Extract data from CSV files."""

    def extract(self, source: Path) -> pd.DataFrame:
        return pd.read_csv(source)
```

Notice how small it is.

That's a good sign.

Each class should have one responsibility.

---

# Step 3: Excel Extractor

```python
from pathlib import Path

import pandas as pd

from src.extract.base import BaseExtractor


class ExcelExtractor(BaseExtractor):
    """Extract data from Excel files."""

    def extract(self, source: Path) -> pd.DataFrame:
        return pd.read_excel(source)
```

---

# Step 4: JSON Extractor

```python
from pathlib import Path

import pandas as pd

from src.extract.base import BaseExtractor


class JSONExtractor(BaseExtractor):
    """Extract data from JSON files."""

    def extract(self, source: Path) -> pd.DataFrame:
        return pd.read_json(source)
```

---

# Step 5: Why a Factory?

Suppose tomorrow you want to read:

```text
patients.csv
```

Should the rest of the application know it needs a `CSVExtractor`?

Not really.

It should simply say:

> "Here's a file."

The factory decides which extractor to use.

`src/extract/factory.py`

```python
from pathlib import Path

from src.extract.csv_extractor import CSVExtractor
from src.extract.excel_extractor import ExcelExtractor
from src.extract.json_extractor import JSONExtractor


class ExtractorFactory:
    """Creates extractors based on file type."""

    @staticmethod
    def create(source: Path):
        suffix = source.suffix.lower()

        if suffix == ".csv":
            return CSVExtractor()

        if suffix in {".xlsx", ".xls"}:
            return ExcelExtractor()

        if suffix == ".json":
            return JSONExtractor()

        raise ValueError(f"Unsupported file type: {suffix}")
```

---

## Why is this better?

Without a factory:

```python
if file.endswith(".csv"):
    ...

elif file.endswith(".xlsx"):
    ...

elif ...
```

Everywhere in your application.

With a factory:

```python
extractor = ExtractorFactory.create(path)

dataframe = extractor.extract(path)
```

One place decides how files are handled.

This is easier to maintain.

---

# Testing

Create a temporary script in `main.py`:

```python
from pathlib import Path

from src.extract.factory import ExtractorFactory


source = Path("data/raw/hospital_a/patients.csv")

extractor = ExtractorFactory.create(source)

df = extractor.extract(source)

print(df.head())
```

When you switch to Excel, the only thing that changes is the file path.

The application code stays the same.

That's good abstraction.

---

# What We Haven't Done Yet

Notice our extractors don't:

- Check if the file exists.
- Log extraction.
- Catch exceptions.
- Measure execution time.

That's intentional.

We're building incrementally.

We'll add those concerns in later sprints once the basic functionality works.

---

# Interview Corner

Here's a question you might get:

> "Why did you create separate extractors instead of putting everything into one function?"

A strong answer:

> "Each extractor has a single responsibility for reading one file format. Using a shared interface and a factory makes the Extract layer extensible. Supporting a new source, such as Parquet or a REST API, only requires implementing another extractor without modifying the rest of the pipeline. This follows the Open/Closed Principle and keeps the code easier to test and maintain."

---

## One improvement I'd make before continuing

Up to now we've been writing the project from the inside out. Before we move to the Transform layer, I'd like to introduce **end-to-end pipeline orchestration**.

We'll create an `ETLPipeline` class that coordinates:

```text
Extract
   ↓
Profile
   ↓
Transform
   ↓
Validate
   ↓
Load
```

Initially, only the Extract and Profile stages will do real work. The others will be placeholders. This gives us a complete pipeline from the beginning, and each new sprint will replace a placeholder with a working implementation. That's much closer to how production teams evolve complex systems and will make it easier for you to understand how all the pieces fit together rather than treating each stage as an isolated exercise.

</details>

<br/><hr/><br/>

<details>
    <summary><b>Sprint-10</b></summary>

I think this is the perfect moment to pause and make one architectural improvement.

Up to now, we've been building individual pieces:

- Configuration
- Database
- Profiling
- Extractors

Those are all important.

But if I joined a company and saw this repository, my next question would be:

> "Who coordinates all these components?"

Right now, nothing does.

In production ETL systems, there is always an orchestrator.

Examples:

- Apache Airflow
- Prefect
- Dagster
- Luigi

These tools schedule pipelines, but they don't contain your business logic.

Your application still needs its own pipeline coordinator.

That's what we'll build now.

---

# Sprint 10: Building the ETL Pipeline Orchestrator

## What is an Orchestrator?

Imagine a hospital sends a file.

Should `main.py` do this?

```python
extract()

profile()

transform()

validate()

load()
```

It works...

But after a few months:

```python
extract()

profile()

transform()

validate()

load()

send_email()

archive_files()

cleanup()

generate_reports()

...
```

Now `main.py` becomes hundreds of lines long.

Instead, we create a dedicated object responsible for running the ETL process.

---

# New Project Structure

```text
src/

    pipeline/

        __init__.py

        etl_pipeline.py
```

Notice something.

We didn't create:

```text
pipeline.py
```

We created a package.

Why?

Because later this package will contain:

```text
pipeline/

    etl_pipeline.py

    scheduler.py

    metrics.py

    context.py
```

Thinking ahead saves refactoring later.

---

# What is a Pipeline?

A pipeline is simply an ordered sequence of steps.

Ours looks like this:

```text
Extract
    ↓
Profile
    ↓
Transform
    ↓
Validate
    ↓
Load
```

Each stage has exactly one responsibility.

---

# Designing Before Coding

Before writing code, let's define the public API.

I want someone to use our project like this:

```python
pipeline = ETLPipeline()

pipeline.run(source)
```

That's it.

Notice they don't care:

- Which extractor is used
- Which database is used
- How profiling works
- How loading works

Good APIs hide complexity.

---

# First Version

`src/pipeline/etl_pipeline.py`

```python
from pathlib import Path

from src.extract.factory import ExtractorFactory
from src.profiling.profiler import DataProfiler


class ETLPipeline:
    """Coordinates the ETL workflow."""

    def __init__(self):
        self.profiler = DataProfiler()

    def run(self, source: Path):
        extractor = ExtractorFactory.create(source)

        dataframe = extractor.extract(source)

        profile = self.profiler.profile(dataframe)

        print(profile)

        return dataframe
```

Very small.

Very clean.

---

# Why isn't Transform here yet?

Because we haven't built it.

Good software grows incrementally.

Instead of pretending Transform exists, we'll integrate it when it's ready.

Professional teams do this all the time.

---

# Updating `main.py`

Notice how simple it becomes.

```python
from pathlib import Path

from src.pipeline.etl_pipeline import ETLPipeline


def main():
    pipeline = ETLPipeline()

    pipeline.run(
        Path("data/raw/hospital_a/patients.csv")
    )


if __name__ == "__main__":
    main()
```

That's beautiful.

`main.py` now has one responsibility:

Start the application.

Nothing more.

---

# What Happens Internally?

When you execute:

```python
pipeline.run(...)
```

This happens.

```text
main.py

      │

      ▼

ETLPipeline

      │

      ▼

ExtractorFactory

      │

      ▼

CSVExtractor

      │

      ▼

Pandas DataFrame

      │

      ▼

DataProfiler

      │

      ▼

DatasetProfile
```

Every component has one responsibility.

---

# Why is this architecture good?

Imagine tomorrow we add:

```
APIExtractor
```

Do we modify the pipeline?

No.

The pipeline doesn't care.

The factory handles it.

Suppose we later replace:

```
DataProfiler
```

with a more advanced one.

Do we rewrite `main.py`?

No.

The pipeline coordinates everything.

This is called loose coupling.

Interviewers love hearing those words because loosely coupled systems are easier to maintain and test.

---

# Interview Discussion

Here's a question I might ask:

> "Why create an `ETLPipeline` class instead of putting all the logic in `main.py`?"

A strong answer:

> "The `ETLPipeline` class centralizes workflow orchestration while keeping business logic separate from the application's entry point. `main.py` is only responsible for starting the program, while the pipeline coordinates each ETL stage. This improves maintainability, testability, and makes it easier to extend the workflow without turning the entry point into a large procedural script."

---

# 🚨 Before We Go Further

This is where I want to make the biggest improvement to the project.

Up to now we've been building pieces like many tutorials do.

From the next sprint onward, I'd like us to switch to a **professional, feature-driven workflow**.

Instead of saying:

> "Today we'll build the Transform layer."

We'll work from a real business requirement.

For example:

> "Hospital A uses `F` and `M`, Hospital B uses `Female` and `Male`, and Hospital C uses lowercase values. The analytics team requires a standardized `gender` field."

From that single requirement, we'll:

1. Analyze the problem.
2. Write transformation rules.
3. Implement the code.
4. Add unit tests.
5. Run the pipeline.
6. Verify the warehouse.
7. Commit the change.

That's exactly how data engineering teams work. They don't build abstract "transform modules." They implement business requirements one at a time. It will also make the project much easier to understand, and every commit will tell the story of how the pipeline evolved to solve real integration problems. I believe that's the approach that will teach you the most and give you the strongest interview stories.

</details>

<br/><hr/><br/>

<details>
    <summary><b>Sprint-11</b></summary>

Excellent. This is exactly where I wanted us to change gears.

From this point onward, **we stop building architecture and start delivering business features**.

This is how professional data engineering teams work.

A product owner doesn't say:

> "Implement the Transform layer."

They say:

> "Hospital systems don't use the same column names. Make the data consistent."

That's our first real requirement.

---

# Sprint 11: Business Requirement #1

## User Story

> As a Data Analyst, I want patient records from every hospital to have the same column names so I can query the warehouse without worrying about where the data came from.

Simple.

Realistic.

Measurable.

---

# Understanding the Problem

Let's look at our three hospitals.

### Hospital A

| Patient ID | Name | Gender | DOB | Phone | District |
| ---------- | ---- | ------ | --- | ----- | -------- |

### Hospital B

| ID  | Full Name | Sex | Birth Date | Telephone | District Name |
| --- | --------- | --- | ---------- | --------- | ------------- |

### Hospital C

| patient_id | patient_name | gender | dob | phone | district |
| ---------- | ------------ | ------ | --- | ----- | -------- |

Imagine writing SQL like:

```sql
SELECT patient_id FROM patients;
```

Which patient_id?

Hospital A doesn't have one.

Hospital B doesn't have one.

Hospital C does.

That's impossible to work with.

---

# Data Standardization

One of the first responsibilities of ETL is creating a **canonical data model**.

We'll define one standard for every incoming source.

| Standard Column | Hospital A | Hospital B    | Hospital C   |
| --------------- | ---------- | ------------- | ------------ |
| patient_id      | Patient ID | ID            | patient_id   |
| full_name       | Name       | Full Name     | patient_name |
| gender          | Gender     | Sex           | gender       |
| date_of_birth   | DOB        | Birth Date    | dob          |
| phone_number    | Phone      | Telephone     | phone        |
| district        | District   | District Name | district     |

This table becomes our source of truth.

---

# Where Should This Live?

Some beginners hardcode mappings inside functions.

```python
if hospital == "A":
    ...
```

That doesn't scale.

Instead, we'll create a dedicated mapping configuration.

New folder:

```text
src/
    transform/
        mappings.py
        standardizer.py
```

Notice the difference.

- `mappings.py` stores business rules.
- `standardizer.py` applies them.

Business rules and logic stay separate.

---

# Step 1: Create `mappings.py`

```python
COLUMN_MAPPINGS = {
    "hospital_a": {
        "Patient ID": "patient_id",
        "Name": "full_name",
        "Gender": "gender",
        "DOB": "date_of_birth",
        "Phone": "phone_number",
        "District": "district",
    },
    "hospital_b": {
        "ID": "patient_id",
        "Full Name": "full_name",
        "Sex": "gender",
        "Birth Date": "date_of_birth",
        "Telephone": "phone_number",
        "District Name": "district",
    },
    "hospital_c": {
        "patient_id": "patient_id",
        "patient_name": "full_name",
        "gender": "gender",
        "dob": "date_of_birth",
        "phone": "phone_number",
        "district": "district",
    },
}
```

Notice something important.

There isn't a single `if` statement.

Adding Hospital D later only means adding another dictionary.

No existing code changes.

That's the Open/Closed Principle in practice.

---

# Step 2: Build the Standardizer

`standardizer.py`

```python
import pandas as pd

from src.transform.mappings import COLUMN_MAPPINGS


class DataStandardizer:
    """Standardizes source datasets into a common schema."""

    def standardize(
        self,
        dataframe: pd.DataFrame,
        source_system: str,
    ) -> pd.DataFrame:

        mapping = COLUMN_MAPPINGS[source_system]

        dataframe = dataframe.rename(columns=mapping)

        return dataframe
```

That's all.

Notice how small the code is.

The complexity lives in the mapping, not the algorithm.

That's a sign of good design.

---

# Updating the Pipeline

Our ETL pipeline grows.

```text
Extract

↓

Profile

↓

Standardize Columns

↓

Return DataFrame
```

Update `ETLPipeline`:

```python
self.standardizer = DataStandardizer()
```

Then:

```python
dataframe = self.standardizer.standardize(
    dataframe,
    source_system="hospital_a",
)
```

Now every downstream component receives identical column names.

---

# Why Standardize Early?

Suppose Validation comes first.

Validation would need rules like:

```python
if hospital == "A":
    check("Patient ID")

elif hospital == "B":
    check("ID")
```

Messy.

Instead, Validation always sees:

```text
patient_id
```

Transform once.

Reuse everywhere.

---

# Testing

Run:

```python
print(dataframe.columns.tolist())
```

Expected output:

```text
[
    "patient_id",
    "full_name",
    "gender",
    "date_of_birth",
    "phone_number",
    "district"
]
```

No matter which hospital the data came from.

That's exactly what we want.

---

# Git Commit

```bash
git add .

git commit -m "feat(transform): standardize source column names"
```

Notice the commit scope:

```text
feat(transform):
```

As projects grow, scoped commits become much easier to scan in Git history.

---

# Interview Question

A recruiter asks:

> "Why did you standardize column names before validation?"

A strong answer:

> "Validation should operate on a consistent schema. By standardizing column names immediately after extraction, every downstream component works with the same data model. This removes source-specific logic from validation, loading, and reporting, making the pipeline easier to maintain and extend."

---

## A suggestion before Sprint 12

We're about to enter the heart of ETL: data cleaning.

Rather than building one giant `transform.py`, we'll implement one business rule per commit.

For example:

- Standardize gender values.
- Normalize phone numbers.
- Parse dates.
- Trim whitespace.
- Normalize text casing.
- Remove duplicate records.

Each rule will have:

1. A clear business requirement.
2. A focused implementation.
3. A unit test.
4. A dedicated commit.

By the end, your Git history will read like the evolution of a real production ETL system, and you'll have excellent stories to discuss during interviews.

---

<details>
    <summary><b>Updatings ETLPipeline</b></summary>

Perfect. You're asking exactly the right question.

This is the moment where many tutorials lose people because they say "update the pipeline" without showing the actual file and the exact lines to change.

Let's do it step by step.

### Your current file

Open:

`src/pipeline/etl_pipeline.py`

Right now it probably looks similar to this:

Python

Run

```
from pathlib import Path

from src.extract.factory import ExtractorFactory
from src.profiling.profiler import DataProfiler


class ETLPipeline:
    \"\"\"Coordinates the ETL workflow.\"\"\"

    def __init__(self):
        self.profiler = DataProfiler()

    def run(self, source: Path):
        extractor = ExtractorFactory.create(source)

        dataframe = extractor.extract(source)

        profile = self.profiler.profile(dataframe)

        print(profile)

        return dataframe
```

### Step 1: Import the standardizer

Add this line at the top:

Python

Run

```
from src.transform.standardizer import DataStandardizer
```

So the imports become:

Python

Run

```
from pathlib import Path

from src.extract.factory import ExtractorFactory
from src.profiling.profiler import DataProfiler
from src.transform.standardizer import DataStandardizer
```

### Step 2: Initialize the standardizer

Inside `__init__`, add:

Python

Run

```
self.standardizer = DataStandardizer()
```

Your `__init__` becomes:

Python

Run

```
def __init__(self):
    self.profiler = DataProfiler()
    self.standardizer = DataStandardizer()
```

This means:

- `self.profiler` → profiles datasets

- `self.standardizer` → standardizes column names

Think of `self` as "this pipeline object owns these components."

### Step 3: Apply the standardization

Find this section:

Python

Run

```
dataframe = extractor.extract(source)

profile = self.profiler.profile(dataframe)

print(profile)

return dataframe
```

Replace it with this:

Python

Run

```
dataframe = extractor.extract(source)

profile = self.profiler.profile(dataframe)
print(profile)

dataframe = self.standardizer.standardize(
    dataframe,
    source_system=\"hospital_a\",
)

print(\"Standardized columns:\")
print(dataframe.columns.tolist())

return dataframe
```

### What changed?

Before:

```
Extract
↓
Profile
↓
Return
```

After:

```
Extract
↓
Profile
↓
Standardize
↓
Return
```

The new line:

Python

Run

```
dataframe = self.standardizer.standardize(...)
```

takes the extracted DataFrame and renames its columns according to the mapping for `hospital_a`.

### Step 4: Complete file

Your entire `etl_pipeline.py` should now be:

Python

Run

```
from pathlib import Path

from src.extract.factory import ExtractorFactory
from src.profiling.profiler import DataProfiler
from src.transform.standardizer import DataStandardizer


class ETLPipeline:
    \"\"\"Coordinates the ETL workflow.\"\"\"

    def __init__(self):
        self.profiler = DataProfiler()
        self.standardizer = DataStandardizer()

    def run(self, source: Path):
        extractor = ExtractorFactory.create(source)

        dataframe = extractor.extract(source)

        profile = self.profiler.profile(dataframe)
        print(profile)

        dataframe = self.standardizer.standardize(
            dataframe,
            source_system=\"hospital_a\",
        )

        print(\"Standardized columns:\")
        print(dataframe.columns.tolist())

        return dataframe
```

### Step 5: Make sure your CSV exists

You need this file:

`data/raw/hospital_a/patients.csv`

Example content:

csv

```
Patient ID,Name,Gender,DOB,Phone,District
P001,Alice Smith,F,1999-01-15,0788123456,Gasabo
P002,John Doe,M,2001-03-11,0788456789,Kicukiro
```

### Step 6: Update `main.py`

Make sure `main.py` contains:

Python

Run

```
from pathlib import Path

from src.pipeline.etl_pipeline import ETLPipeline


def main():
    pipeline = ETLPipeline()

    dataframe = pipeline.run(
        Path(\"data/raw/hospital_a/patients.csv\")
    )

    print(\"\nPreview:\")
    print(dataframe.head())


if __name__ == \"__main__\":
    main()
```

### Step 7: Run the project

In your terminal:

Bash

```
python main.py
```

### Expected output

You should see something similar to:

Terminal

`DatasetProfile(rows=2, columns=6, column_names=['Patient ID', 'Name', 'Gender', 'DOB', 'Phone', 'District'], data_types={'Patient ID': 'object', 'Name': 'object', 'Gender': 'object', 'DOB': 'object', 'Phone': 'int64', 'District': 'object'}, missing_values={'Patient ID': 0, 'Name': 0, 'Gender': 0, 'DOB': 0, 'Phone': 0, 'District': 0}, duplicate_rows=0) Standardized columns: ['patient_id', 'full_name', 'gender', 'date_of_birth', 'phone_number', 'district'] Preview: patient_id full_name gender date_of_birth phone_number district 0 P001 Alice Smith F 1999-01-15 788123456 Gasabo 1 P002 John Doe M 2001-03-11 788456789 Kicukiro`

### What did we prove?

This is the key ETL concept.

### Before extraction

Columns:

```
Patient ID
Name
Gender
DOB
Phone
District
```

### After standardization

Columns:

```
patient_id
full_name
gender
date_of_birth
phone_number
district
```

The pipeline has transformed a source-specific schema into a canonical schema.

This is exactly what enterprise ETL systems do.

### One subtle thing you probably noticed

`Phone` became `int64`.

That is actually a problem.

Pandas removed the leading zero from:

```
0788123456
```

and turned it into:

```
788123456
```

This is not a bug in our code.

This is a real-world ETL problem.

Phone numbers are identifiers, not quantities.

In the next sprint, we'll fix this properly by controlling data types during extraction, preserving leading zeros, and introducing our first production-grade data quality rule. This is exactly the kind of issue interviewers love because it shows whether you understand the difference between data representation and business meaning.

---

<details>
    <summary><b>For different Format</b></summary>

Excellent catch! This is exactly the kind of debugging process a data engineer goes through. Let's investigate it like professionals instead of guessing.

## Step 1: What does this tell us?

For the CSV, it works:

```text
Patient ID  → patient_id
Name        → full_name
Gender      → gender
```

For the Excel file, nothing changes:

```text
ID
Full Name
Sex
Birth Date
...
```

That means one of two things is happening:

1. The wrong mapping is being selected.
2. The mapping lookup is failing.

Since there is no error, the most likely cause is that the wrong `source_system` is being passed to the standardizer.

---

## Step 2: Check your `main.py`

If your `main.py` looks like this:

```python
pipeline.run(Path("data/raw/hospital_b/patients.xlsx"))
```

but your `ETLPipeline` still contains:

```python
dataframe = self.standardizer.standardize(
    dataframe,
    source_system="hospital_a",
)
```

then that's a bug.

Why?

Because you're telling the pipeline:

> "This Excel file came from Hospital A."

So it tries to use this mapping:

```python
{
    "Patient ID": "patient_id",
    "Name": "full_name",
    ...
}
```

But your Excel columns are:

```text
ID
Full Name
Sex
Birth Date
```

None of those keys exist in the Hospital A mapping.

`DataFrame.rename()` silently ignores keys that don't exist.

That's why nothing changes.

---

## Step 3: Verify your mapping

Show me your `mappings.py`.

It should contain something like:

```python
COLUMN_MAPPINGS = {
    "hospital_a": {
        "Patient ID": "patient_id",
        "Name": "full_name",
        "Gender": "gender",
        "DOB": "date_of_birth",
        "Phone": "phone_number",
        "District": "district",
    },
    "hospital_b": {
        "ID": "patient_id",
        "Full Name": "full_name",
        "Sex": "gender",
        "Birth Date": "date_of_birth",
        "Telephone": "phone_number",
        "District Name": "district",
    },
}
```

Notice the keys are exactly the Excel column names.

---

## Step 4: This reveals another design problem

This is actually a flaw in our current implementation.

Right now we have:

```python
pipeline.run(source)
```

Inside the pipeline we wrote:

```python
source_system="hospital_a"
```

Hardcoding the source system is not good design.

Every time you change the input file, you'd also have to change the code.

A production ETL pipeline should infer the source automatically.

---

## A better design

Instead of:

```python
pipeline.run(Path(...))
```

we'll pass both values:

```python
pipeline.run(
    source=Path("data/raw/hospital_b/patients.xlsx"),
    source_system="hospital_b",
)
```

Then in `ETLPipeline`:

```python
def run(self, source: Path, source_system: str):
    extractor = ExtractorFactory.create(source)

    dataframe = extractor.extract(source)

    profile = self.profiler.profile(dataframe)

    dataframe = self.standardizer.standardize(
        dataframe,
        source_system=source_system,
    )
```

Now when testing Hospital B:

```python
pipeline.run(
    Path("data/raw/hospital_b/patients.xlsx"),
    "hospital_b",
)
```

the output becomes:

```text
patient_id
full_name
gender
date_of_birth
phone_number
district
```

---

## Even better (the approach I'd use)

Since your directory structure is:

```text
data/
    raw/
        hospital_a/
        hospital_b/
        hospital_c/
```

we don't even need to pass `source_system`.

We already know it.

From:

```text
data/raw/hospital_b/patients.xlsx
```

we can extract:

```python
source.parent.name
```

which returns:

```text
hospital_b
```

Then the pipeline becomes:

```python
source_system = source.parent.name

dataframe = self.standardizer.standardize(
    dataframe,
    source_system=source_system,
)
```

Now your code becomes:

```python
pipeline.run(Path("data/raw/hospital_b/patients.xlsx"))
```

and the correct mapping is selected automatically.

## This is the approach I recommend

It's more scalable, removes duplicate information, and follows the principle of deriving metadata from the source whenever possible. If you add a new folder named `hospital_d`, the pipeline automatically picks up `"hospital_d"` as the source system without changing any code. That's exactly the kind of design decision that demonstrates good engineering in an interview.

</details>

</details>

</details>

<br/><hr/><br/>

<details>
    <summary><b>Sprint-12</b></summary>

Excellent. This is where the project starts becoming interesting.

We've now solved our first real business problem:

> Different hospitals use different column names.

Now we move to another problem that every data engineer faces.

---

# Sprint 12: Business Requirement #2

## User Story

> As a data analyst, I want gender values to be standardized so reports produce consistent results regardless of how hospitals record gender.

---

## The Problem

Our hospitals currently send:

### Hospital A

| gender |
| ------ |
| F      |
| M      |

---

### Hospital B

| gender |
| ------ |
| Female |
| Male   |

---

### Hospital C

| gender |
| ------ |
| female |
| male   |
| FEMALE |
| Male   |
| f      |

Imagine an analyst runs:

```sql
SELECT gender, COUNT(*)
FROM patients
GROUP BY gender;
```

Without cleaning, the result becomes:

| gender | count |
| ------ | ----: |
| F      |   150 |
| Female |   300 |
| female |   210 |
| FEMALE |    12 |
| Male   |   275 |
| M      |   180 |

That report is useless.

The business wants exactly:

| gender | count |
| ------ | ----: |
| Female |   672 |
| Male   |   455 |

---

# Important ETL Principle

We are **not changing the meaning** of the data.

We're standardizing its representation.

That's an important distinction.

---

# Where Should This Logic Live?

Many beginners would do:

```python
df["gender"] = ...
```

inside `ETLPipeline`.

Don't.

Business rules belong in the Transform layer.

Let's improve our structure.

```text
src/
└── transform/
    ├── mappings.py
    ├── standardizer.py
    ├── cleaners.py
    └── __init__.py
```

Notice we didn't add another function to `standardizer.py`.

Why?

Because:

- `standardizer.py` → column names
- `cleaners.py` → data values

Different responsibilities.

---

# Step 1: Create `cleaners.py`

We'll create a class instead of free functions because later it will grow to handle:

- Gender
- Phone numbers
- Districts
- Dates
- Names

```python
import pandas as pd


class DataCleaner:
    """Applies business cleaning rules."""

    GENDER_MAPPING = {
        "F": "Female",
        "Female": "Female",
        "female": "Female",
        "FEMALE": "Female",
        "f": "Female",

        "M": "Male",
        "Male": "Male",
        "male": "Male",
        "MALE": "Male",
        "m": "Male",
    }

    def clean_gender(self, dataframe: pd.DataFrame) -> pd.DataFrame:
        dataframe = dataframe.copy()

        dataframe["gender"] = (
            dataframe["gender"]
            .astype(str)
            .str.strip()
            .map(self.GENDER_MAPPING)
        )

        return dataframe
```

---

# Why `copy()`?

This is a great interview question.

Without it:

```python
dataframe["gender"] = ...
```

we modify the original DataFrame.

Sometimes that's fine.

Sometimes another component still needs the original.

Making a copy avoids unexpected side effects.

---

# Why `str.strip()`?

Suppose one hospital sends:

```text
Female
```

Another sends:

```text
Female
```

(with a trailing space)

Without `strip()`, those are different values.

Always trim whitespace before comparing text.

---

# Why `map()`?

We could write:

```python
if value == ...
```

for every row.

That would be slow and verbose.

`Series.map()` is vectorized and much faster.

Pandas performs the transformation efficiently across the whole column.

---

# Step 2: Update the Pipeline

Add the cleaner.

```python
from src.transform.cleaners import DataCleaner
```

In `__init__`:

```python
self.cleaner = DataCleaner()
```

After standardization:

```python
dataframe = self.cleaner.clean_gender(dataframe)
```

Now the flow is:

```text
Extract
      ↓
Profile
      ↓
Standardize Columns
      ↓
Clean Gender Values
      ↓
Return DataFrame
```

Notice how every stage performs exactly one task.

---

# Step 3: Test

Before cleaning:

```text
F
M
Female
female
MALE
```

After cleaning:

```text
Female
Male
Female
Female
Male
```

You can verify with:

```python
print(dataframe["gender"].unique())
```

Expected:

```text
['Female', 'Male']
```

Only two values remain.

That's exactly what we want.

---

# What Did We Learn?

This sprint introduced several core ETL concepts:

- Business rules belong in the Transform layer.
- Keep each transformation focused on one responsibility.
- Use vectorized Pandas operations instead of row-by-row loops.
- Standardize values before validation and loading.
- Small, focused transformations are easier to test and maintain.

---

# Interview Question

An interviewer might ask:

> "Why did you use a mapping dictionary instead of multiple `if` statements?"

A good answer is:

> "A mapping dictionary separates business rules from transformation logic. It makes the code easier to extend because adding a new representation, such as `FEMALE ` with extra whitespace or another accepted value, only requires updating the mapping rather than changing the algorithm. Using `Series.map()` is also vectorized, making it more efficient than iterating over rows."

---

## Looking Ahead

The next sprint will tackle another real-world problem that every ETL engineer encounters: **date normalization**.

Right now our datasets contain formats like:

- `1999-01-15`
- `15/01/1999`
- `01-15-1999`

Before data reaches the warehouse, all of these need to become a single ISO 8601 format (`YYYY-MM-DD`). Along the way, you'll learn about `pd.to_datetime()`, handling invalid dates, the difference between parsing errors and validation failures, and why date handling is one of the most common sources of ETL bugs. This is another topic that frequently appears in Python ETL interviews.

</details>

<br/><hr/><br/>

<details>
    <summary><b>Sprint-13</b></summary>

Perfect. This is one of the most important ETL transformations you'll ever learn.

I've worked with systems where **more than half of the ETL bugs were related to dates**.

So we're going to treat this like a real business requirement.

---

# Sprint 13: Business Requirement #3

## User Story

> As a data analyst, I want all dates of birth stored in one standard format so reports, filtering, and age calculations are accurate.

---

# The Problem

Our hospitals send:

Hospital A

```text
1999-01-15
```

Hospital B

```text
15/01/1999
```

Hospital C

```text
January 15, 1999
```

Some records might even contain:

```text
1999/15/01
```

or

```text
unknown
```

or

```text
15-15-1999
```

Imagine running:

```sql
WHERE date_of_birth > '2000-01-01'
```

If some dates are strings and others use different formats, your query becomes unreliable.

Our warehouse needs exactly one representation.

---

# First Engineering Decision

Should we store dates as strings?

No.

This is one of the biggest beginner mistakes.

Instead of:

```text
1999-01-15
```

as text,

we want a real date type.

Why?

Because databases understand dates.

Then SQL supports things like:

```sql
AGE(CURRENT_DATE, date_of_birth)
```

or

```sql
EXTRACT(YEAR FROM date_of_birth)
```

without extra conversion.

---

# Designing the Cleaner

Our `DataCleaner` already exists.

We'll extend it instead of creating another class.

Why?

Because we're still cleaning values.

Column names belong in the Standardizer.

Column values belong in the Cleaner.

---

# Step 1: Add `clean_date_of_birth()`

Inside `cleaners.py`:

```python
def clean_date_of_birth(
    self,
    dataframe: pd.DataFrame,
) -> pd.DataFrame:
    dataframe = dataframe.copy()

    dataframe["date_of_birth"] = pd.to_datetime(
        dataframe["date_of_birth"],
        errors="coerce",
        dayfirst=True,
    )

    return dataframe
```

Very small.

Very powerful.

---

# Let's understand every argument.

## `pd.to_datetime()`

This is Pandas' built-in parser.

It understands many common formats automatically.

---

## `errors="coerce"`

This is extremely important.

Suppose the value is:

```text
banana
```

Without:

```python
errors="coerce"
```

your ETL job crashes.

With it:

```text
NaT
```

is produced.

`NaT`

means

> Not a Time

It's the datetime equivalent of `NaN`.

Now the pipeline continues running.

Later, the Validation layer will decide whether missing dates are acceptable.

Notice the separation of responsibilities:

- Transform → Parse the value.
- Validate → Decide if it's valid.

---

## `dayfirst=True`

Why?

Hospital B uses:

```text
15/01/1999
```

Without `dayfirst=True`, Pandas might interpret:

```text
04/05/2025
```

as:

- April 5th

instead of

- 4 May

This is one of the most common ETL bugs worldwide.

---

# Step 2: Update the Pipeline

After cleaning gender:

```python
dataframe = self.cleaner.clean_gender(dataframe)

dataframe = self.cleaner.clean_date_of_birth(dataframe)
```

Now the pipeline becomes:

```text
Extract
     ↓
Profile
     ↓
Standardize Columns
     ↓
Clean Gender
     ↓
Normalize Dates
     ↓
Return DataFrame
```

---

# Step 3: Test

Before:

| date_of_birth    |
| ---------------- |
| 1999-01-15       |
| 15/01/1999       |
| January 15, 1999 |
| invalid          |

After:

| date_of_birth |
| ------------- |
| 1999-01-15    |
| 1999-01-15    |
| 1999-01-15    |
| NaT           |

Notice something.

We haven't rejected the invalid record.

That's intentional.

Cleaning and validation are different stages.

---

# Let's Verify the Type

Run:

```python
print(dataframe.dtypes)
```

Expected:

```text
patient_id                object
full_name                 object
gender                    object
date_of_birth     datetime64[ns]
phone_number              object
district                  object
```

This is much better than storing dates as plain strings.

---

# Why Not Convert Back to a String?

Some tutorials do this:

```python
.strftime("%Y-%m-%d")
```

I wouldn't.

Why?

Because once you convert back to a string, you lose the advantages of a true datetime type.

We'll keep it as a datetime in Pandas.

When we load into PostgreSQL, SQLAlchemy will map it to a `DATE` column.

That's exactly what we want.

---

# Interview Corner

A common question is:

> "Why did you use `errors='coerce'` instead of raising an exception?"

A strong answer:

> "ETL pipelines should process as much valid data as possible. Invalid date values are converted to `NaT` so the pipeline continues running. The Validation layer then identifies and reports those records according to business rules, rather than failing the entire job because of a few bad rows."

That answer demonstrates a key ETL principle: resilient pipelines.

---

# Before Sprint 14

We're about to address another issue you've already encountered naturally:

```text
0788123456
```

became

```text
788123456
```

because Pandas treated the phone number as an integer.

This is an excellent real-world example of why ETL engineers care about data types during extraction. In the next sprint, we'll redesign our extractors to preserve business identifiers such as phone numbers by explicitly controlling column types. You'll learn why identifiers should almost never be stored as numeric types and how to make your extraction layer smarter without moving business logic into it. This change will also improve the quality of every downstream transformation.

</details>

<br/><hr/><br/>

<details>
    <summary><b>Sprint-14</b></summary>

Excellent. This sprint is one of my favorites because it teaches a lesson that separates junior developers from data engineers.

You already discovered the bug yourself.

```text
0788123456
```

became

```text
788123456
```

Nothing crashed.

No exception occurred.

The pipeline "worked."

But the data became wrong.

This is the most dangerous kind of ETL bug: **silent data corruption**.

---

# Sprint 14: Preserve Business Identifiers During Extraction

## User Story

> As a data engineer, I want business identifiers such as phone numbers and patient IDs preserved exactly as received so downstream systems receive accurate data.

---

# First Principle

Ask yourself:

Is a phone number a number?

Mathematically:

```text
0788123456 + 1
```

doesn't make sense.

Can you multiply a phone number?

Divide it?

Average it?

No.

A phone number is an identifier.

Identifiers are text.

The same applies to:

- Patient IDs
- National IDs
- Passport numbers
- Medical Record Numbers (MRNs)
- ZIP codes
- Postal codes

If you store them as integers, you lose information.

---

# Where Should We Fix This?

Many beginners write:

```python
df["phone_number"] = df["phone_number"].astype(str)
```

inside the cleaning step.

That works...

But it's the wrong layer.

Remember our ETL responsibilities:

| Stage     | Responsibility         |
| --------- | ---------------------- |
| Extract   | Read data correctly    |
| Transform | Change business values |
| Validate  | Check quality          |
| Load      | Save data              |

The Extract layer should read the data using the correct data types.

---

# Updating the CSV Extractor

Instead of:

```python
return pd.read_csv(source)
```

we'll explicitly define data types.

```python
from pathlib import Path

import pandas as pd

from src.extract.base import BaseExtractor


class CSVExtractor(BaseExtractor):
    """Extract data from CSV files."""

    def extract(self, source: Path) -> pd.DataFrame:
        return pd.read_csv(
            source,
            dtype={
                "Patient ID": "string",
                "Phone": "string",
            },
        )
```

Notice something.

We're preserving identifiers exactly as they appear.

---

# Updating the Excel Extractor

Excel is slightly different.

```python
class ExcelExtractor(BaseExtractor):
    """Extract data from Excel files."""

    def extract(self, source: Path) -> pd.DataFrame:
        return pd.read_excel(
            source,
            dtype={
                "ID": "string",
                "Telephone": "string",
            },
        )
```

---

# Updating the JSON Extractor

JSON usually preserves strings naturally.

But we still make it explicit.

```python
class JSONExtractor(BaseExtractor):
    """Extract data from JSON files."""

    def extract(self, source: Path) -> pd.DataFrame:
        dataframe = pd.read_json(source)

        dataframe["patient_id"] = dataframe["patient_id"].astype("string")
        dataframe["phone"] = dataframe["phone"].astype("string")

        return dataframe
```

---

# Why Not Convert Every Column to String?

I've seen beginners do this:

```python
df = df.astype(str)
```

Never do that.

Why?

Because then:

Dates become strings again.

Numbers become strings.

Booleans become strings.

You lose useful types.

Only preserve identifiers as strings.

---

# Verify the Fix

Run:

```python
print(dataframe.dtypes)
```

Expected:

```text
patient_id         string
full_name          object
gender             object
date_of_birth      datetime64[ns]
phone_number       string
district           object
```

Much better.

---

# Verify the Values

Run:

```python
print(dataframe["phone_number"])
```

Expected:

```text
0    0788123456
1    0788456789
```

Notice the leading zero is still there.

Mission accomplished.

---

# Another Real-World Scenario

Suppose another hospital sends:

```text
00123456789
```

If Pandas reads it as an integer:

```text
123456789
```

You've permanently lost the leading zeros.

No cleaning function can recover them because the original information is gone.

That's why data engineers care so much about reading data correctly.

---

# Small Refactor

Our extractors now repeat the `dtype` dictionaries.

As the project grows, duplication becomes a maintenance problem.

Let's centralize the schema.

Create:

```text
src/
    extract/
        schemas.py
```

```python
CSV_DTYPES = {
    "Patient ID": "string",
    "Phone": "string",
}

EXCEL_DTYPES = {
    "ID": "string",
    "Telephone": "string",
}
```

Then use:

```python
from src.extract.schemas import CSV_DTYPES

return pd.read_csv(
    source,
    dtype=CSV_DTYPES,
)
```

Now if another identifier column is added, we update one place.

---

# Interview Question

A hiring manager asks:

> "Why store phone numbers as strings instead of integers?"

A strong answer:

> "Phone numbers are business identifiers, not numeric values. They aren't used in mathematical operations, and storing them as integers removes leading zeros and formatting information. Reading them as strings preserves the original data and prevents silent corruption during extraction."

That's exactly the kind of practical reasoning interviewers look for.

---

# 🚀 Before Sprint 15

So far we've standardized:

- Column names
- Gender values
- Date formats
- Identifier data types

Our pipeline is getting stronger, but it still accepts bad data without checking it.

The next major milestone is the **Validation layer**, where we'll start enforcing business rules such as:

- Patient ID must not be missing.
- Date of birth must not be in the future.
- Gender must be either `Male` or `Female`.
- Phone numbers must match Rwanda's expected format.
- Duplicate patient IDs should be detected.

This is where your project starts looking like a production-grade ETL pipeline rather than a data cleaning script. We'll also introduce validation reports and failed-record handling, both of which are common requirements in enterprise data engineering.

</details>

<br/><hr/><br/>

<details>
    <summary><b>Sprint-15</b></summary>

Excellent. We've now reached what I consider the heart of professional ETL.

Many beginners think ETL is:

```text
Read CSV
↓

Clean Data
↓

Insert into Database
```

Professional ETL is:

```text
Extract
↓

Transform
↓

Validate
↓

Load
↓

Report
```

Notice something important.

**Validation is its own stage.**

That distinction comes up frequently in ETL interviews.

---

# Sprint 15: Build the Validation Framework

## Business Requirement

> As a data quality analyst, I want invalid records identified before loading so only trusted data reaches the warehouse.

Notice the wording.

It doesn't say:

> Delete invalid records.

It says:

> Identify them.

That's an important difference.

---

# First Engineering Principle

Validation should answer one question:

> "Is this record acceptable?"

It should never modify the data.

For example:

❌ Wrong

```python
gender = gender.title()
```

That's cleaning.

✅ Correct

```python
gender in {"Male", "Female"}
```

That's validation.

Keep those responsibilities separate.

---

# Designing the Validation Layer

Instead of writing one huge validator:

```python
validate_everything()
```

We'll make each rule independent.

Our structure becomes:

```text
src/
└── validate/
    ├── __init__.py
    ├── validator.py
    ├── rules.py
    └── report.py
```

Notice the separation.

- `rules.py` contains business rules.
- `validator.py` executes them.
- `report.py` summarizes the results.

This makes the framework easy to extend.

---

# Step 1: Define Validation Rules

Create `src/validate/rules.py`

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class ValidationRule:
    name: str
    description: str
```

Now define our first rules.

```python
PATIENT_ID_REQUIRED = ValidationRule(
    name="patient_id_required",
    description="Patient ID must not be missing.",
)

VALID_GENDER = ValidationRule(
    name="valid_gender",
    description="Gender must be Male or Female.",
)

VALID_DATE_OF_BIRTH = ValidationRule(
    name="valid_date_of_birth",
    description="Date of birth must be a valid date.",
)
```

Why use a dataclass?

Because later we'll attach metadata like:

- Severity
- Error code
- Category

without changing the rest of the project.

---

# Step 2: Build the Validator

Create `validator.py`

```python
import pandas as pd


class DataValidator:
    """Runs business validation rules."""

    def validate(self, dataframe: pd.DataFrame) -> dict:
        return {
            "missing_patient_ids": dataframe["patient_id"].isna().sum(),
            "invalid_genders": (
                ~dataframe["gender"].isin(["Male", "Female"])
            ).sum(),
            "invalid_dates": dataframe["date_of_birth"].isna().sum(),
        }
```

Notice something.

We're returning counts.

Not deleting rows.

Not fixing data.

Validation reports problems.

---

# Why Count Instead of Returning Rows?

Because managers usually ask:

> "How bad is today's data?"

They don't need every row immediately.

They want a summary like:

```text
Missing Patient IDs: 3
Invalid Gender Values: 8
Invalid Dates: 2
```

Later we'll also save the failed rows.

For now, the summary is enough.

---

# Step 3: Integrate into the Pipeline

In `ETLPipeline.__init__`:

```python
from src.validate.validator import DataValidator

self.validator = DataValidator()
```

After the cleaning steps:

```python
validation_results = self.validator.validate(dataframe)

print("\nValidation Report")
print(validation_results)
```

Now the pipeline becomes:

```text
Extract
      ↓
Profile
      ↓
Standardize
      ↓
Clean Gender
      ↓
Normalize Dates
      ↓
Validate
      ↓
Return DataFrame
```

---

# Step 4: Test

Let's intentionally introduce bad data.

```text
Patient ID,Gender,DOB
P001,F,1999-01-15
,M,2000-03-01
P003,Unknown,banana
```

After transformation:

```text
Patient ID | Gender | DOB
--------------------------------
P001       | Female | 1999-01-15
           | Male   | 2000-03-01
P003       | NaN    | NaT
```

Validation output:

```text
Validation Report

Missing Patient IDs: 1
Invalid Genders: 1
Invalid Dates: 1
```

Exactly what we want.

The pipeline continues running while clearly reporting the issues.

---

# Why Didn't We Stop the Pipeline?

This is another interview question.

Imagine processing:

- 2 million records
- 3 invalid records

Should the entire ETL job fail?

Usually, no.

Most production systems:

- Process valid records.
- Quarantine invalid records.
- Produce a validation report.
- Notify the operations team.

We'll build that quarantine mechanism in a later sprint.

---

# Improving the Output

Instead of printing a dictionary:

```text
{
    'missing_patient_ids': 1,
    'invalid_genders': 2
}
```

Let's make it more readable.

Create `report.py`

```python
class ValidationReport:
    @staticmethod
    def print(results: dict) -> None:
        print("\nValidation Report")
        print("-" * 30)

        for rule, count in results.items():
            print(f"{rule}: {count}")
```

Then in the pipeline:

```python
ValidationReport.print(validation_results)
```

Expected output:

```text
Validation Report
------------------------------
missing_patient_ids: 1
invalid_genders: 1
invalid_dates: 1
```

Much cleaner.

---

# Interview Corner

Question:

> "Why separate validation from transformation?"

Strong answer:

> "Transformation standardizes and cleans data to match the target schema, while validation checks whether the transformed data satisfies business rules. Separating these concerns makes the pipeline easier to maintain, improves testability, and allows the validation stage to generate data quality reports without modifying the data."

---

# 🚀 One Change I'd Make Before the Next Sprint

This is where I'd stop writing features for a moment and introduce **automated testing**.

Right now we're manually running `main.py` after every change.

That's fine for learning, but not for production.

Before we implement loading into PostgreSQL, I'd like us to add `pytest` and start writing unit tests for every transformation and validation rule. For example:

- `test_standardize_columns.py`
- `test_clean_gender.py`
- `test_clean_date_of_birth.py`
- `test_validate_patient_id.py`

With those tests in place, every future change becomes much safer because we can verify the entire ETL pipeline in seconds. It also demonstrates a software engineering mindset, which is something employers value alongside ETL knowledge.

</details>

<br/><hr/><br/>

<details>
    <summary><b>Sprint-16</b></summary>

I was actually hoping we'd reach this point.

Up to now, we've built a good ETL pipeline, but if you showed it to a senior data engineer, they'd probably ask:

> "Where are your tests?"

In production, ETL without tests is risky.

One change to a transformation rule can silently corrupt millions of records.

So before we write the Load layer, we're going to become software engineers for one sprint.

---

# Sprint 16: Unit Testing the ETL Pipeline

## Business Requirement

> As an engineering team, we want automated tests so changes to transformation and validation rules don't introduce regressions.

Notice something.

This requirement isn't for the business.

It's for the engineering team.

That's common in real projects.

---

# Why Test ETL?

Imagine you change this mapping:

```python
"F": "Female"
```

to

```python
"F": "F"
```

The code still runs.

No exceptions.

No warnings.

But every dashboard now shows:

```text
Female: 0

F: 450,000
```

Testing prevents these silent failures.

---

# Install pytest

```bash
pip install pytest
```

Freeze dependencies:

```bash
pip freeze > requirements.txt
```

---

# Project Structure

Create a `tests` directory.

```text
tests/

    test_standardizer.py

    test_cleaner.py

    test_validator.py
```

Notice something.

The structure mirrors `src`.

That's intentional.

---

# Test 1: Column Standardization

`tests/test_standardizer.py`

```python
import pandas as pd

from src.transform.standardizer import DataStandardizer


def test_standardize_hospital_a_columns():
    dataframe = pd.DataFrame(
        {
            "Patient ID": ["P001"],
            "Name": ["Alice"],
            "Gender": ["F"],
            "DOB": ["1999-01-15"],
            "Phone": ["0788123456"],
            "District": ["Gasabo"],
        }
    )

    standardizer = DataStandardizer()

    result = standardizer.standardize(
        dataframe,
        "hospital_a",
    )

    assert list(result.columns) == [
        "patient_id",
        "full_name",
        "gender",
        "date_of_birth",
        "phone_number",
        "district",
    ]
```

Notice how small the test is.

One responsibility.

One assertion.

---

# Test 2: Gender Cleaning

`tests/test_cleaner.py`

```python
import pandas as pd

from src.transform.cleaners import DataCleaner


def test_gender_standardization():
    dataframe = pd.DataFrame(
        {
            "gender": [
                "F",
                "Female",
                "female",
                "MALE",
                "m",
            ]
        }
    )

    cleaner = DataCleaner()

    result = cleaner.clean_gender(dataframe)

    assert result["gender"].tolist() == [
        "Female",
        "Female",
        "Female",
        "Male",
        "Male",
    ]
```

Simple.

Readable.

---

# Test 3: Date Cleaning

Add another test.

```python
def test_date_conversion():
    dataframe = pd.DataFrame(
        {
            "date_of_birth": [
                "1999-01-15",
                "15/01/1999",
                "invalid",
            ]
        }
    )

    cleaner = DataCleaner()

    result = cleaner.clean_date_of_birth(dataframe)

    assert result["date_of_birth"].isna().sum() == 1
```

We're checking behavior, not implementation.

That's a good testing principle.

---

# Test 4: Validator

`tests/test_validator.py`

```python
import pandas as pd

from src.validate.validator import DataValidator


def test_validation_counts():
    dataframe = pd.DataFrame(
        {
            "patient_id": ["P001", None],
            "gender": ["Male", "Unknown"],
            "date_of_birth": [
                "1999-01-15",
                None,
            ],
        }
    )

    dataframe["date_of_birth"] = pd.to_datetime(
        dataframe["date_of_birth"],
        errors="coerce",
    )

    validator = DataValidator()

    report = validator.validate(dataframe)

    assert report["missing_patient_ids"] == 1
    assert report["invalid_genders"] == 1
    assert report["invalid_dates"] == 1
```

This test verifies all three business rules.

---

# Running Tests

From the project root:

```bash
pytest
```

Expected:

```text
============================

4 passed

============================
```

If one transformation breaks, you'll immediately know.

---

# Why Not Test Private Methods?

Because users don't interact with private methods.

They use public methods like:

```python
clean_gender()

validate()

standardize()
```

Test behavior.

Not implementation details.

---

# Add Testing to GitHub Actions

Create:

```text
.github/

    workflows/

        ci.yml
```

```yaml
name: CI

on:
  push:
    branches:
      - "**"

  pull_request:

jobs:
  test:
    runs-on: ubuntu-latest

    steps:
      - uses: actions/checkout@v4

      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"

      - run: pip install -r requirements.txt

      - run: pytest
```

Now every push automatically runs your tests.

This is exactly what companies do.

---

# Interview Corner

An interviewer asks:

> "Why write unit tests for ETL pipelines?"

A strong answer:

> "ETL pipelines transform large volumes of data, so a small change can silently corrupt thousands of records. Unit tests verify transformation and validation rules in isolation, allowing regressions to be detected automatically before deployment. They also make refactoring safer and improve confidence in the pipeline."

---

# 🚀 Now We Reach the Final Major Component

Everything we've built so far has been preparing for one goal:

```text
Extract
      ↓
Transform
      ↓
Validate
      ↓
Load
```

The next sprint is the **Load layer**, where we'll persist only valid records into PostgreSQL using SQLAlchemy ORM.

Unlike many tutorials that simply call `to_sql()`, we'll build a production-style loader with:

- Database transactions.
- Bulk inserts.
- Rollback on failure.
- Job statistics.
- ETL run tracking.

This is where your project will begin to resemble the responsibilities described in the job posting, especially around building reliable, maintainable data integration pipelines.

</details>

<br/><hr/><br/>

<details>
    <summary><b>Sprint-17</b></summary>

Excellent. This is the sprint we've been building toward since the beginning.

Everything so far has prepared us for this moment.

```text
Extract
    ↓
Transform
    ↓
Validate
    ↓
Load  ← We're here
```

This is where many ETL tutorials take a shortcut and write:

```python
dataframe.to_sql(...)
```

We're not going to do that.

If you use `to_sql()` for everything, you'll learn very little about how production ETL systems interact with databases.

We'll build a proper loading layer using SQLAlchemy ORM.

---

# Sprint 17: Build the Load Layer

## Business Requirement

> As a data engineer, I want validated patient records stored in the data warehouse so analysts have reliable data for reporting.

---

# First Principle

The loader should have exactly one responsibility:

> Persist valid data.

It should not:

- Rename columns
- Fix dates
- Clean gender values
- Detect duplicates

Those jobs are already finished.

The loader trusts the previous stages.

---

# Project Structure

Create a new package:

```text
src/
└── load/
    ├── __init__.py
    ├── loader.py
    └── repository.py
```

Notice we introduced `repository.py`.

Many ETL tutorials skip this layer.

We won't.

Why?

Because loading records and interacting with the database are two different responsibilities.

---

# Step 1: Create the ORM Model

We created the `Base` class earlier.

Now let's create our first real table.

`src/database/models.py`

```python
from datetime import date

from sqlalchemy import Date, Integer, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class Patient(Base):
    __tablename__ = "patients"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True,
    )

    patient_id: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
        unique=True,
    )

    full_name: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    gender: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
    )

    date_of_birth: Mapped[date] = mapped_column(
        Date,
        nullable=False,
    )

    phone_number: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
    )

    district: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )
```

Notice we're using proper SQL types instead of generic strings.

---

# Step 2: The Repository

Create:

`src/load/repository.py`

```python
from sqlalchemy.orm import Session

from src.database.models import Patient


class PatientRepository:
    """Handles database operations for patients."""

    def __init__(self, session: Session):
        self.session = session

    def save_all(self, patients: list[Patient]) -> None:
        self.session.add_all(patients)
```

This class knows how to talk to the database.

It knows nothing about CSV files or transformations.

---

# Step 3: Build the Loader

`src/load/loader.py`

```python
from src.database.models import Patient
from src.load.repository import PatientRepository


class DataLoader:
    """Loads validated data into PostgreSQL."""

    def __init__(self, session):
        self.repository = PatientRepository(session)

    def load(self, dataframe):
        patients = []

        for row in dataframe.itertuples(index=False):
            patients.append(
                Patient(
                    patient_id=row.patient_id,
                    full_name=row.full_name,
                    gender=row.gender,
                    date_of_birth=row.date_of_birth.date(),
                    phone_number=row.phone_number,
                    district=row.district,
                )
            )

        self.repository.save_all(patients)
```

---

# Why `itertuples()`?

Many beginners write:

```python
for _, row in dataframe.iterrows():
```

`iterrows()` is easy to read but slower.

`itertuples()` is faster and preserves data types better.

For ETL workloads, that's the preferred choice.

---

# Step 4: Database Transactions

We never want this:

```text
1000 rows

↓

700 inserted

↓

Crash

↓

300 missing
```

That's inconsistent.

Instead, use transactions.

Update the loader:

```python
def load(self, dataframe):
    try:
        ...
        self.repository.save_all(patients)
        self.repository.session.commit()

    except Exception:
        self.repository.session.rollback()
        raise
```

Now loading is atomic.

Either:

- everything loads

or

- nothing loads

This is one of the most important database concepts.

---

# Step 5: Integrate into the Pipeline

Add:

```python
from sqlalchemy.orm import Session

from src.load.loader import DataLoader
```

In `ETLPipeline.__init__`:

```python
self.loader = DataLoader(session)
```

Then after validation:

```python
self.loader.load(dataframe)
```

Now our pipeline finally becomes:

```text
Extract
      ↓
Profile
      ↓
Standardize
      ↓
Clean
      ↓
Validate
      ↓
Load
```

A complete ETL workflow.

---

# Test

Run:

```bash
python main.py
```

Then connect to PostgreSQL.

```sql
SELECT *
FROM patients;
```

Expected:

| patient_id | full_name   | gender | district |
| ---------- | ----------- | ------ | -------- |
| P001       | Alice Smith | Female | Gasabo   |
| P002       | John Doe    | Male   | Kicukiro |

Success.

The warehouse now contains standardized, validated data.

---

# A Small Refactor

There's one thing I don't like in the current loader:

```python
Patient(
    ...
)
```

is built directly inside the loop.

As the model grows, this becomes harder to maintain.

A cleaner approach is:

```python
class PatientMapper:
    @staticmethod
    def from_dataframe_row(row):
        return Patient(...)
```

Then the loader simply does:

```python
patients = [
    PatientMapper.from_dataframe_row(row)
    for row in dataframe.itertuples(index=False)
]
```

This separates mapping from persistence.

We'll introduce this refactor later when we add more warehouse tables.

---

# Interview Corner

A strong interview question here is:

> "Why use transactions during the load stage?"

A good answer:

> "Transactions guarantee atomicity. If an error occurs while loading records, the entire transaction is rolled back, preventing partial data from entering the warehouse. This keeps analytical datasets consistent and avoids situations where reports are built from incomplete loads."

---

## 🚀 Before Sprint 18

We now have a working ETL pipeline, but it still has one major weakness.

If you run it twice with the same input, PostgreSQL will reject the duplicate `patient_id` values because of the unique constraint.

In real ETL systems, pipelines are expected to be **idempotent**, meaning you can safely rerun the same job without creating duplicates or corrupting data.

Our next sprint will implement incremental loading and upserts using PostgreSQL's conflict handling. That will move the project much closer to the kind of reliable, repeatable pipelines used in production environments.

---

<details>
    <summary><b>session integration in ETLPipeline</b></summary>

Excellent question. This is exactly the point where many tutorials skip important details.

The short answer is:

> `session` comes from SQLAlchemy's `Session` object, which is created from the database `engine`.

Let's build it properly instead of taking shortcuts.

---

# First, understand the relationship

Think of it like this:

```text
PostgreSQL Database
        ▲
        │
      Engine
        ▲
        │
   Session Factory
        ▲
        │
     Session
        ▲
        │
   PatientRepository
        ▲
        │
    DataLoader
        ▲
        │
   ETLPipeline
```

Each layer has one responsibility.

- Engine → Connects to PostgreSQL.
- Session Factory → Creates database sessions.
- Session → Represents one conversation (transaction) with the database.
- Repository → Executes database operations.
- Loader → Uses the repository.
- Pipeline → Uses the loader.

---

# Step 1: Update `connection.py`

You probably already have something similar to this:

```python
from sqlalchemy import create_engine

from src.config.settings import settings

engine = create_engine(settings.database_url)
```

Now improve it.

```python
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from src.config.settings import settings

engine = create_engine(
    settings.database_url,
    echo=False,
)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
)
```

Now we have two things:

- `engine`
- `SessionLocal`

Notice:

`SessionLocal` is **not** a session.

It is a factory that creates sessions.

---

# Step 2: Create a session

Whenever you need to talk to the database:

```python
from src.database.connection import SessionLocal

session = SessionLocal()
```

Now you have:

```text
Session
```

which can:

- insert
- update
- delete
- commit
- rollback

---

# Step 3: Update `ETLPipeline`

Instead of passing a session into the constructor, I recommend letting the pipeline create its own session for now.

```python
from src.database.connection import SessionLocal
from src.load.loader import DataLoader

class ETLPipeline:

    def __init__(self):
        self.session = SessionLocal()

        self.loader = DataLoader(self.session)
```

Now everything works.

---

# Step 4: Close the session

This is something beginners often forget.

Database sessions should always be closed.

Instead of:

```python
def run(...):
    ...
```

do this:

```python
def run(self, source):
    try:
        ...
        self.loader.load(dataframe)

    finally:
        self.session.close()
```

Now the connection is released even if something fails.

---

# Even Better Design (Recommended)

While the above works, there's an even cleaner approach.

The pipeline shouldn't own a database session for its entire lifetime.

It only needs one while it's running.

Instead:

```python
class ETLPipeline:

    def run(self, source):

        session = SessionLocal()

        try:

            loader = DataLoader(session)

            ...

            loader.load(dataframe)

        finally:

            session.close()
```

This is called **short-lived sessions**.

It's the approach most production applications use.

---

# Why not create the session inside `DataLoader`?

Some people write:

```python
class DataLoader:

    def __init__(self):

        self.session = SessionLocal()
```

I don't recommend this.

Why?

Because now `DataLoader` decides how to connect to the database.

That makes testing much harder.

Passing the session into the loader is called **dependency injection**.

It has several benefits:

- Easier to test.
- Easier to mock.
- Easier to reuse.
- Easier to replace the database later.

Interviewers love hearing "dependency injection."

---

# What We'll Do Later

This is still not the final architecture.

Once we introduce Airflow, the workflow becomes:

```text
Airflow DAG
      │
      ▼
ETLPipeline
      │
      ▼
SessionLocal()
      │
      ▼
DataLoader
      │
      ▼
Repository
      │
      ▼
PostgreSQL
```

The session is created at the beginning of the ETL run and closed at the end.

That's exactly how production ETL jobs work.

## One thing I'd change from the previous sprint

I wouldn't inject `session` into `ETLPipeline.__init__()` at all. Instead, I'd create it inside `run()` using a context manager:

```python
from src.database.connection import SessionLocal

def run(self, source: Path):
    with SessionLocal() as session:
        loader = DataLoader(session)

        # extract
        # transform
        # validate
        # load
```

This is cleaner because:

- A session exists only for the duration of one ETL run.
- It closes automatically.
- Every pipeline execution gets a fresh transaction.
- You avoid keeping idle database connections open.

This is the pattern I recommend we adopt before we continue, because it's much closer to how production SQLAlchemy applications are written.

</details>

</details>

<br/><hr/><br/>

<details>
    <summary><b>Sprint-18</b></summary>

Great. Before we implement incremental loading and upserts, we will make the session handling cleaner as discussed. This is a small refactor, but it is important because it prepares the project for production-style execution.

This sprint has two goals:

1. Improve database session lifecycle management.
2. Make the Load stage idempotent using PostgreSQL upserts.

---

# Sprint 18: Transaction Management and Idempotent Loading

## Part 1: Refactor Database Session Management

Currently, we have something like:

```python
self.session = SessionLocal()
self.loader = DataLoader(self.session)
```

inside `ETLPipeline.__init__`.

The problem:

The pipeline object now owns a database connection.

Imagine an Airflow job:

```
00:00 Pipeline starts
00:05 Extraction completes
00:10 Transformation completes
00:15 Loading completes
```

The database connection stays open during the entire process.

That is unnecessary.

A better design:

```
Pipeline starts
      |
      |
Create session
      |
      |
Extract
Transform
Validate
Load
      |
      |
Close session
```

The session only exists when we need the database.

---

# Step 1: Update `connection.py`

Open:

```
src/database/connection.py
```

Make sure it looks like:

```python
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from src.config.settings import settings


engine = create_engine(
    settings.database_url,
    echo=False,
)


SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
)
```

Now `SessionLocal()` creates a fresh session.

---

# Step 2: Update `ETLPipeline`

Open:

```
src/pipeline/etl_pipeline.py
```

Remove:

```python
self.session = SessionLocal()
self.loader = DataLoader(self.session)
```

from `__init__`.

Your constructor becomes:

```python
from src.profiling.profiler import DataProfiler
from src.transform.standardizer import DataStandardizer
from src.transform.cleaners import DataCleaner
from src.validate.validator import DataValidator


class ETLPipeline:

    def __init__(self):
        self.profiler = DataProfiler()
        self.standardizer = DataStandardizer()
        self.cleaner = DataCleaner()
        self.validator = DataValidator()
```

The pipeline now only owns reusable components.

---

# Step 3: Create the Session Inside `run()`

Add:

```python
from src.database.connection import SessionLocal
from src.load.loader import DataLoader
```

Then update your `run()` method.

The structure becomes:

```python
def run(self, source):

    dataframe = self.extract(source)

    dataframe = self.standardize(dataframe)

    dataframe = self.clean(dataframe)

    validation = self.validator.validate(dataframe)

    with SessionLocal() as session:

        loader = DataLoader(session)

        loader.load(dataframe)
```

The important part:

```python
with SessionLocal() as session:
```

Python automatically closes the session after the block finishes.

---

Now our architecture is:

```
ETLPipeline
      |
      |
SessionLocal()
      |
      |
DataLoader
      |
      |
Repository
      |
      |
PostgreSQL
```

Cleaner.

---

# Part 2: Making the Loader Idempotent

Now we solve the bigger issue.

Current behavior:

First run:

```
P001
P002
P003
```

Database:

```
P001
P002
P003
```

Second run:

```
P001
P002
P003
```

Database says:

```
ERROR:
duplicate key violates unique constraint
```

That is bad for scheduled pipelines.

A production pipeline should safely handle reruns.

---

# What is an Upsert?

Upsert means:

```
INSERT
or
UPDATE
```

Meaning:

If the record does not exist:

```
INSERT
```

If the record already exists:

```
UPDATE
```

Example:

Existing database:

| patient_id | name  |
| ---------- | ----- |
| P001       | Alice |

Incoming data:

| patient_id | name        |
| ---------- | ----------- |
| P001       | Alice Smith |

Instead of failing:

The database updates:

| patient_id | name        |
| ---------- | ----------- |
| P001       | Alice Smith |

---

# Step 4: Update Repository

Open:

```
src/load/repository.py
```

Currently:

```python
self.session.add_all(patients)
```

Replace it with PostgreSQL conflict handling.

```python
from sqlalchemy.dialects.postgresql import insert

from src.database.models import Patient


class PatientRepository:

    def __init__(self, session):
        self.session = session


    def save_all(self, patients):

        values = [
            {
                "patient_id": patient.patient_id,
                "full_name": patient.full_name,
                "gender": patient.gender,
                "date_of_birth": patient.date_of_birth,
                "phone_number": patient.phone_number,
                "district": patient.district,
            }
            for patient in patients
        ]

        statement = insert(Patient).values(values)

        statement = statement.on_conflict_do_update(
            index_elements=["patient_id"],
            set_={
                "full_name": statement.excluded.full_name,
                "gender": statement.excluded.gender,
                "date_of_birth": statement.excluded.date_of_birth,
                "phone_number": statement.excluded.phone_number,
                "district": statement.excluded.district,
            },
        )

        self.session.execute(statement)
```

---

# Let's understand this.

This part:

```python
insert(Patient)
```

creates:

```sql
INSERT INTO patients
```

This:

```python
index_elements=["patient_id"]
```

means:

"If patient_id already exists..."

Because our model has:

```python
unique=True
```

on:

```python
patient_id
```

Then:

```python
on_conflict_do_update()
```

means:

"Update instead of failing."

---

# Step 5: Update Loader Transaction Handling

`loader.py`

```python
class DataLoader:

    def __init__(self, session):
        self.repository = PatientRepository(session)


    def load(self, dataframe):

        patients = []

        for row in dataframe.itertuples(index=False):

            patients.append(
                Patient(
                    patient_id=row.patient_id,
                    full_name=row.full_name,
                    gender=row.gender,
                    date_of_birth=row.date_of_birth.date(),
                    phone_number=row.phone_number,
                    district=row.district,
                )
            )

        self.repository.save_all(patients)

        self.repository.session.commit()
```

Now:

- Successful load → commit.
- Failure → exception.

We can add rollback handling afterward.

---

# Testing Idempotency

Run the pipeline:

```bash
python main.py
```

Check:

```sql
SELECT COUNT(*) FROM patients;
```

Example:

```
2
```

Run again:

```bash
python main.py
```

Check again:

```sql
SELECT COUNT(*) FROM patients;
```

Still:

```
2
```

No duplicates.

Now modify:

```
Alice Smith
```

to:

```
Alice Johnson
```

Run again.

Database updates:

```
Alice Johnson
```

without inserting another row.

---

# Interview Corner

Question:

> "How do you make an ETL pipeline safe to rerun?"

Strong answer:

> "I design the pipeline to be idempotent. The load stage uses upsert logic based on business keys, so existing records are updated while new records are inserted. Database transactions ensure partial failures do not leave inconsistent states."

---

## Next Sprint Preview

Now the pipeline has:

✅ Extract
✅ Profile
✅ Transform
✅ Validate
✅ Load
✅ Transactions
✅ Idempotency

The next missing production feature is **observability**.

Right now, if the pipeline runs overnight and fails, nobody knows:

- When it started.
- How many records were processed.
- How many failed.
- Which stage failed.
- How long extraction took.

Next sprint we'll add:

- Structured logging.
- ETL job tracking table.
- Execution metrics.
- Pipeline run history.

This maps directly to the job requirement around:

> "Monitor system health, troubleshoot failures, and assist in diagnosing integration issues."

</details>

<br/><hr/><br/>

<details>
    <summary><b>Sprint-19</b></summary>

Excellent. This is where your project starts looking like something a company would deploy.

Right now, our pipeline either succeeds or fails, but after it finishes we don't know:

- How long it took.
- How many records were processed.
- How many records failed validation.
- Which file was processed.
- Whether the job succeeded or failed.
- Why it failed.

Every production ETL system answers these questions.

This is called **observability**.

---

# Sprint 19: Logging, Monitoring, and ETL Run Tracking

## Business Requirement

> As an operations engineer, I want every ETL execution recorded so failures can be investigated and pipeline performance monitored.

This requirement aligns closely with the job description you shared:

- Monitor system health.
- Troubleshoot failures.
- Maintain operational reliability.
- Produce technical documentation.

---

# First Principle

Don't use `print()`.

Many beginners do:

```python
print("Extracting...")
print("Loading...")
print("Done!")
```

That works while learning.

It doesn't work in production.

Instead we use Python's built-in `logging` module.

---

# What Should We Log?

Every ETL execution should answer:

```text
When did it start?

Which file was processed?

How many rows were extracted?

How many passed validation?

How many failed validation?

Did loading succeed?

How long did it take?

If it failed, why?
```

---

# Step 1: Create a Logger

Project structure:

```text
src/
├── logging/
│   ├── __init__.py
│   └── logger.py
```

`logger.py`

```python
import logging
from pathlib import Path

LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler(LOG_DIR / "etl.log"),
        logging.StreamHandler(),
    ],
)

logger = logging.getLogger("etl")
```

Now instead of:

```python
print("Loading data...")
```

you write:

```python
logger.info("Loading data...")
```

---

# Step 2: Add Logging to the Pipeline

Example:

```python
logger.info("Starting ETL pipeline")

logger.info("Extracting data")

logger.info("Standardizing columns")

logger.info("Cleaning data")

logger.info("Running validation")

logger.info("Loading into PostgreSQL")

logger.info("Pipeline completed successfully")
```

If something fails:

```python
logger.exception("Pipeline failed")
```

Notice the use of `exception()`.

It automatically includes the full traceback.

---

# Step 3: Measure Execution Time

Python provides a high-resolution timer.

```python
from time import perf_counter
```

At the beginning of `run()`:

```python
start_time = perf_counter()
```

At the end:

```python
duration = perf_counter() - start_time

logger.info(
    "Pipeline completed in %.2f seconds",
    duration,
)
```

Output:

```text
Pipeline completed in 1.43 seconds
```

Now we know performance.

---

# Step 4: Create an ETL Job Model

This is one of the features that makes the project stand out.

Create another ORM model.

```python
class ETLJob(Base):
    __tablename__ = "etl_jobs"

    id = mapped_column(Integer, primary_key=True)

    source_system = mapped_column(String(100))

    source_file = mapped_column(String(255))

    started_at = mapped_column(DateTime)

    finished_at = mapped_column(DateTime)

    status = mapped_column(String(20))

    records_processed = mapped_column(Integer)

    records_loaded = mapped_column(Integer)

    records_failed = mapped_column(Integer)

    execution_time_seconds = mapped_column(Float)

    error_message = mapped_column(Text, nullable=True)
```

Notice something.

This table has nothing to do with patients.

It tracks ETL executions.

---

# Step 5: Save Every Pipeline Run

Before extraction:

```python
job = ETLJob(
    source_system=source_system,
    source_file=str(source),
    started_at=datetime.utcnow(),
    status="RUNNING",
)
```

After loading:

```python
job.finished_at = datetime.utcnow()

job.status = "SUCCESS"

job.records_processed = len(dataframe)

job.records_loaded = len(dataframe)

job.records_failed = 0

job.execution_time_seconds = duration
```

If something fails:

```python
job.status = "FAILED"

job.error_message = str(error)
```

Then commit.

---

# Example

Suppose you run the pipeline.

The `etl_jobs` table becomes:

| id  | source     | status  | processed | loaded | failed | duration |
| --- | ---------- | ------- | --------: | -----: | -----: | -------: |
| 1   | hospital_a | SUCCESS |       250 |    250 |      0 |     1.82 |

Second run:

| id  | source     | status  | processed | loaded | failed | duration |
| --- | ---------- | ------- | --------: | -----: | -----: | -------: |
| 2   | hospital_b | SUCCESS |       180 |    179 |      1 |     1.34 |

Third run:

| id  | source     | status | processed | loaded | failed | duration |
| --- | ---------- | ------ | --------: | -----: | -----: | -------: |
| 3   | hospital_c | FAILED |         0 |      0 |      0 |     0.18 |

Now operations has history.

---

# Step 6: Improve Validation

Currently we return:

```python
{
    "missing_patient_ids": 2,
    "invalid_dates": 3,
}
```

Let's make it richer.

Create a dataclass.

```python
from dataclasses import dataclass

@dataclass
class ValidationSummary:
    total_records: int
    valid_records: int
    invalid_records: int
    errors: dict[str, int]
```

Instead of returning a dictionary, the validator returns:

```python
ValidationSummary(
    total_records=250,
    valid_records=247,
    invalid_records=3,
    errors={
        "missing_patient_ids": 1,
        "invalid_dates": 2,
    },
)
```

This is much easier to extend later.

---

# Interview Question

An interviewer asks:

> "Why keep an ETL job history table if log files already exist?"

A strong answer:

> "Logs are useful for debugging individual events, while a job history table provides structured operational metrics such as execution time, processed records, success rate, and failure counts. This enables dashboards, trend analysis, SLA monitoring, and automated alerting without parsing log files."

---

# Where We Are Now

At this point, your project includes:

- ✅ Modular extractors for CSV, Excel, and JSON.
- ✅ Schema standardization.
- ✅ Business value cleaning.
- ✅ Data profiling.
- ✅ Validation framework.
- ✅ PostgreSQL loading with transactions.
- ✅ Idempotent upserts.
- ✅ Unit tests.
- ✅ Structured logging.
- ✅ ETL execution tracking.

This is already a strong portfolio project.

---

## Next Sprint

The next feature is one you'll almost certainly be asked about in an ETL interview:

**Incremental ETL using watermarks.**

Right now, every run reads every record, even if only one record changed. We'll redesign the pipeline to process only new or updated records using a watermark such as `last_modified`. This introduces concepts like full loads versus incremental loads, checkpoint storage, and change detection, which are widely used in production data engineering systems and tools like Airflow, Azure Data Factory, and Informatica.

---

<details>

<summary><b>Full Guidance</b></summary>

I like that suggestion. From this point onward, we'll treat this like we're pair programming. Every sprint will include:

1. What we're building.
2. Why we're building it.
3. Which files to create.
4. Which files to modify.
5. Exactly what code to replace.
6. The complete code after the change when a file changes significantly.
7. How to test.
8. The commit message.
9. Common interview questions.

That will make the project much easier to follow.

---

# Sprint 19: Logging and ETL Job Monitoring

## Business Requirement

Imagine your pipeline is scheduled to run every night at 2:00 AM using Airflow.

At 8:00 AM, someone says:

> "Yesterday's data didn't arrive."

Without logging, all you know is:

```text
python main.py
```

You have no idea:

- Did extraction fail?
- Which file failed?
- How many records were extracted?
- Did loading fail?
- How long did it take?

A production ETL pipeline always answers those questions.

---

# What We'll Build

By the end of this sprint, every pipeline execution will produce logs like:

```text
2026-07-25 10:02:01 INFO  Starting ETL pipeline
2026-07-25 10:02:01 INFO  Reading data/raw/hospital_a/patients.csv
2026-07-25 10:02:01 INFO  Extracted 200 records
2026-07-25 10:02:02 INFO  Standardized columns
2026-07-25 10:02:02 INFO  Cleaned gender values
2026-07-25 10:02:02 INFO  Normalized dates
2026-07-25 10:02:02 INFO  Validation completed
2026-07-25 10:02:03 INFO  Loaded 198 records
2026-07-25 10:02:03 INFO  Pipeline completed successfully
```

If something fails:

```text
2026-07-25 10:02:03 ERROR Database connection lost
```

Exactly what real companies expect.

---

# Step 1: Create a Logging Package

Create a new directory.

```
src/
    logging/
        __init__.py
        logger.py
```

---

# Step 2: Create `logger.py`

File:

```
src/logging/logger.py
```

Add:

```python
import logging
from pathlib import Path

LOG_DIRECTORY = Path("logs")
LOG_DIRECTORY.mkdir(exist_ok=True)

LOG_FILE = LOG_DIRECTORY / "etl.log"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE),
        logging.StreamHandler(),
    ],
)

logger = logging.getLogger("etl_pipeline")
```

This creates:

```
logs/
    etl.log
```

Every run appends to that file.

---

# Step 3: Refactor `etl_pipeline.py`

Open:

```
src/pipeline/etl_pipeline.py
```

At the top, add:

```python
from src.logging.logger import logger
```

---

## Find

Inside `run()` you'll probably have something similar to:

```python
dataframe = extractor.extract(source)
```

Replace it with:

```python
logger.info("Starting extraction")

dataframe = extractor.extract(source)

logger.info(
    "Extracted %s records",
    len(dataframe),
)
```

---

## Find

```python
dataframe = self.standardizer.standardize(
    dataframe,
    source_system,
)
```

Replace with:

```python
logger.info("Standardizing columns")

dataframe = self.standardizer.standardize(
    dataframe,
    source_system,
)
```

---

## Find

```python
dataframe = self.cleaner.clean_gender(dataframe)
```

Replace with:

```python
logger.info("Cleaning gender values")

dataframe = self.cleaner.clean_gender(dataframe)
```

---

## Find

```python
dataframe = self.cleaner.clean_date_of_birth(dataframe)
```

Replace with:

```python
logger.info("Normalizing dates")

dataframe = self.cleaner.clean_date_of_birth(dataframe)
```

---

## Find

```python
validation_results = self.validator.validate(dataframe)
```

Replace with:

```python
logger.info("Running validation")

validation_results = self.validator.validate(dataframe)
```

---

## Find

```python
loader.load(dataframe)
```

Replace with:

```python
logger.info("Loading records")

loader.load(dataframe)

logger.info("Load completed")
```

---

## At the beginning of `run()`

Add:

```python
logger.info("=" * 60)
logger.info("Starting ETL Pipeline")
```

---

## At the end of `run()`

Add:

```python
logger.info("Pipeline completed successfully")
```

---

# Step 4: Handle Exceptions

Find:

```python
with SessionLocal() as session:
```

Replace the entire block with:

```python
try:

    with SessionLocal() as session:

        loader = DataLoader(session)

        logger.info("Loading records")

        loader.load(dataframe)

except Exception:

    logger.exception("Pipeline execution failed")

    raise
```

Why `logger.exception()`?

Because it prints:

- the error
- the traceback
- where it happened

Very useful for debugging.

---

# Step 5: Test

Run:

```bash
python main.py
```

Now look inside:

```
logs/
    etl.log
```

You should see something similar to:

```
2026-07-25 14:05:12 INFO Starting ETL Pipeline
2026-07-25 14:05:12 INFO Starting extraction
2026-07-25 14:05:12 INFO Extracted 2 records
2026-07-25 14:05:12 INFO Standardizing columns
2026-07-25 14:05:12 INFO Cleaning gender values
2026-07-25 14:05:12 INFO Normalizing dates
2026-07-25 14:05:12 INFO Running validation
2026-07-25 14:05:12 INFO Loading records
2026-07-25 14:05:12 INFO Load completed
2026-07-25 14:05:12 INFO Pipeline completed successfully
```

---

# Why Logging Matters

Suppose tomorrow the Ministry of Health sends a corrupted Excel file.

Without logs:

```
Pipeline failed.
```

That's all you know.

With logs:

```
Reading hospital_b/patients.xlsx
Validation started
ERROR:
Missing required worksheet Patients
```

Now you know exactly where to look.

---

# One Improvement

Our logs tell us what happened, but not how long each stage took.

A production ETL engineer usually wants metrics like:

```
Extraction : 0.42 s
Transformation : 1.16 s
Validation : 0.08 s
Loading : 0.65 s

Total : 2.31 s
```

We'll build that next.

---

# Interview Question

An interviewer asks:

> "Why is logging important in ETL pipelines?"

A strong answer:

> "ETL jobs often run unattended through schedulers such as Airflow or cron. Structured logging provides visibility into each stage of the pipeline, making it easier to troubleshoot failures, measure processing progress, and audit pipeline executions without manually reproducing issues."

---

## Sprint 20 Preview

The next sprint will introduce **execution metrics and ETL job history**, which is a feature you'll find in tools like Airflow, Informatica, Talend, and Azure Data Factory.

We'll record:

- Job ID.
- Start time.
- End time.
- Duration.
- Source file.
- Number of extracted records.
- Number of loaded records.
- Number of failed records.
- Job status (SUCCESS or FAILED).

This will make your project look much closer to a production ETL system used in healthcare and enterprise environments.

---

<details>
    <summary><b>Refactoring Logs Report</b></summary>

This is excellent. I'm glad you shared your implementation before moving forward because there are a few things I would change. These aren't just style preferences. They're the kinds of improvements a senior engineer would suggest during a code review.

Overall, I'd rate your current implementation as:

- Architecture: 8.5/10
- Readability: 9/10
- Separation of concerns: 8.5/10
- Production readiness: 7.5/10

Let's review it together.

---

# Issue 1: This is the biggest issue

You currently have this:

```python
class ETLPipeline:
    ...

    logger.info("=" * 60)
    logger.info("Starting ETL Pipeline")
```

and at the bottom:

```python
logger.info("Pipeline completed successfully")
```

These lines are inside the class body, not inside a method.

That means they execute as soon as Python imports the module.

That's exactly why your output begins with:

```text
2026-07-25 11:20:01 | INFO | ============================================================
2026-07-25 11:20:01 | INFO | Starting ETL Pipeline
2026-07-25 11:20:01 | INFO | Pipeline completed successfully
```

before extraction even starts.

The pipeline hasn't run yet.

Python is simply executing the class definition.

This is a common mistake when learning Python.

---

## Fix

Remove these completely from the class body.

```python
logger.info("=" * 60)
logger.info("Starting ETL Pipeline")
```

Remove this too:

```python
logger.info("Pipeline completed successfully")
```

---

Inside `run()` place them here:

```python
def run(self, source: Path, source_system: str):

    logger.info("=" * 60)
    logger.info("Starting ETL Pipeline")

    ...
```

Then at the very end:

```python
logger.info("Pipeline completed successfully")

return dataframe
```

Now they'll execute only when the pipeline runs.

---

# Issue 2: The `try` block is too small

Currently:

```python
try:
    with SessionLocal() as session:
        ...
except Exception:
```

This only catches database errors.

Suppose tomorrow this fails:

```python
extractor.extract(source)
```

The exception won't be logged.

Or:

```python
self.cleaner.clean_gender(...)
```

fails.

Again, no logging.

A production ETL job should log failures from every stage.

---

## Better approach

Wrap the entire pipeline.

```python
def run(...):

    logger.info("=" * 60)
    logger.info("Starting ETL Pipeline")

    try:

        ...

        with SessionLocal() as session:

            loader = DataLoader(session)

            loader.load(dataframe)

        logger.info("Pipeline completed successfully")

        return dataframe

    except Exception:

        logger.exception("Pipeline execution failed")

        raise
```

This way every failure is captured.

---

# Issue 3: Validation Report uses `print()`

Right now:

```python
ValidationReport.print(validation_results)
```

prints directly.

Example:

```text
Validation Report
...
```

But it never goes into your log file.

Imagine the ETL runs on a server.

Nobody is watching the console.

The validation report disappears forever.

---

I'd change `ValidationReport`.

Instead of:

```python
print(...)
```

I'd inject the logger.

Example:

```python
logger.info("Validation Report")

for rule, count in results.items():
    logger.info("%s: %s", rule, count)
```

Now both terminal and log file contain the report.

No duplicated code.

---

# Issue 4: `print(profile)`

Same issue.

Today:

```python
print(profile)
```

Instead:

```python
logger.info("Dataset Profile: %s", profile)
```

Now profiling becomes part of the ETL history.

---

# Issue 5: Preview shouldn't live inside the pipeline

Currently your output ends with

```text
Preview:
...
```

That's okay while learning.

But imagine processing:

5 million records.

Should the ETL pipeline print a preview?

No.

The pipeline's job is:

```text
Extract

Transform

Validate

Load
```

Displaying data is a UI concern.

I'd move this to `main.py`.

For example:

```python
pipeline = ETLPipeline()

dataframe = pipeline.run(...)

print("\nPreview:")

print(dataframe.head())
```

Now the pipeline is reusable.

---

# Issue 6: Logging level

Everything currently uses:

```python
logger.info(...)
```

Eventually we'll introduce:

```python
logger.debug(...)
logger.info(...)
logger.warning(...)
logger.error(...)
```

For example:

Successful extraction:

```python
logger.info(...)
```

Missing values detected:

```python
logger.warning(...)
```

Database disconnected:

```python
logger.error(...)
```

Exception:

```python
logger.exception(...)
```

That gives operations teams much more useful information.

---

# Issue 7: Hardcoded Success

Right now:

```python
logger.info("Pipeline completed successfully")
```

doesn't tell us anything useful.

I'd prefer:

```python
logger.info(
    "Pipeline completed successfully. Loaded %s records.",
    len(dataframe),
)
```

Even better:

```python
logger.info(
    "Pipeline completed successfully. Extracted=%s Loaded=%s",
    extracted_records,
    loaded_records,
)
```

We'll build this in the next sprint.

---

# Overall Architecture

I would aim for something like this:

```text
run()

│
├── logger.info(Start)
│
├── try
│     │
│     ├── extract()
│     ├── profile()
│     ├── standardize()
│     ├── clean()
│     ├── validate()
│     ├── with SessionLocal()
│     │      └── load()
│     │
│     └── logger.info(Success)
│
└── except
      └── logger.exception(...)
```

This keeps the control flow very clear.

---

# One More Suggestion

Before we implement execution timing, I'd like to make one small architectural improvement that will pay off throughout the rest of the project.

Right now, `run()` performs every ETL stage inline:

```python
extract
profile
standardize
clean
validate
load
```

As we add metrics, retry logic, notifications, and scheduling hooks, `run()` will become very long.

I'd refactor it into small private methods:

```python
_extract()
_transform()
_validate()
_load()
```

Then `run()` becomes a high-level orchestration method:

```python
def run(self, source: Path, source_system: str):
    logger.info("=" * 60)
    logger.info("Starting ETL Pipeline")

    try:
        dataframe = self._extract(source)
        dataframe = self._transform(dataframe, source_system)
        self._validate(dataframe)
        self._load(dataframe)

        logger.info("Pipeline completed successfully")

        return dataframe

    except Exception:
        logger.exception("Pipeline execution failed")
        raise
```

This isn't about making the code shorter. It's about making each method responsible for one stage of the pipeline. When we add timing metrics in the next sprint, measuring the duration of each stage becomes straightforward, and each method is much easier to test independently. This is a pattern you'll see in many production ETL frameworks.

---

<details>
    <summary><b>Follow up</b></summary>

This is much better. I'd say you've gone from **7.5/10** to about **9.2/10** in terms of architecture. The responsibilities are becoming much clearer, and it's starting to resemble the structure of a real ETL application.

There are still a few improvements I'd make before we continue.

---

# ✅ 1. `ValidationReport.print()` works, but I'd rename it

Current:

```python
class ValidationReport:
    @staticmethod
    def print(results: dict) -> None:
        logger.info("Validation Report")
        for rule, count in results.items():
            logger.info("%s: %s", rule, count)
```

The implementation is fine.

The method name is what I'd change.

The method no longer prints anything.

It logs.

So instead of:

```python
ValidationReport.print(validation_results)
```

I'd prefer:

```python
ValidationReport.log(validation_results)
```

or even

```python
ValidationReport.write(validation_results)
```

I would choose:

```python
class ValidationReport:

    @staticmethod
    def log(results: dict) -> None:
        ...
```

Then:

```python
ValidationReport.log(validation_results)
```

Method names should describe what they do.

---

# ✅ 2. Excellent improvement

This:

```python
logger.info("Dataset Profile: %s", profile)
```

is much better than

```python
print(profile)
```

Exactly the kind of change I'd expect during a code review.

---

# ⚠️ 3. One thing I would move

Currently:

```python
extractor = ExtractorFactory.create(source)

logger.info("Starting extraction")

dataframe = extractor.extract(source)
```

I'd reverse the first two statements.

```python
logger.info("Starting extraction")

extractor = ExtractorFactory.create(source)

dataframe = extractor.extract(source)
```

Why?

Because the log now truly marks the beginning of the extraction stage.

It's a tiny improvement, but it makes the logs easier to follow.

---

# ⚠️ 4. "Load completed"

Right now you have:

```python
logger.info("Loading records")

loader.load(dataframe)

logger.info("Load completed")
```

I'd make it slightly richer.

```python
logger.info(
    "Loaded %s records into PostgreSQL.",
    len(dataframe),
)
```

Now the logs become

```text
Loaded 250 records into PostgreSQL.
```

instead of

```text
Load completed.
```

Much more informative.

---

# ⚠️ 5. This message

```python
logger.info(
    "Pipeline completed successfully. Loaded %s records.",
    len(dataframe),
)
```

I like it.

Later we'll replace it with

```text
Pipeline completed successfully.

Extracted: 250

Loaded: 248

Rejected: 2

Duration: 2.17 s
```

but for now this is perfectly fine.

---

# ⚠️ 6. `main.py`

Current:

```python
print("\nPreview:")
print(dataframe.head())
```

This is okay while learning.

I'd make one tiny improvement.

```python
if dataframe is not None:
    print("\nPreview:")
    print(dataframe.head())
```

Why?

Imagine later we decide:

```python
except Exception:

    logger.exception(...)

    return None
```

`main.py` won't crash trying to call

```python
None.head()
```

It's a defensive programming habit.

---

# ⭐ 7. The biggest improvement I'd make

This one is more architectural.

Currently:

```python
ValidationReport.log(validation_results)

with SessionLocal() as session:

    loader.load(dataframe)
```

Think about this.

Suppose validation finds

```text
invalid_dates: 25
```

Should we still load those records?

Right now...

Yes.

That's not what production ETL normally does.

A production pipeline usually decides

```text
Validation

↓

Valid rows

↓

Load
```

and

```text
Validation

↓

Invalid rows

↓

Rejected records
```

Notice something.

Our validator currently returns only counts.

It doesn't identify which rows are invalid.

So even if we wanted to reject bad records...

we can't.

That's why I think our next architectural improvement shouldn't be timing.

It should be improving the validation layer.

Instead of

```python
{
    "invalid_dates": 2,
    ...
}
```

I'd like it eventually to return something like

```python
ValidationResult(

    valid_data=dataframe1,

    invalid_data=dataframe2,

    report={...}

)
```

Then

```python
loader.load(result.valid_data)
```

This is exactly how enterprise ETL tools work.

---

# ⭐ My Only Requested Change Before We Continue

There is only one thing I'd ask you to change before the next sprint.

Rename this:

```python
ValidationReport.print(...)
```

to

```python
ValidationReport.log(...)
```

It better reflects what the method does, and it's the kind of naming improvement that keeps a codebase consistent as it grows.

---

## My Assessment

At this point, if you showed me this repository during an interview, I'd say:

> "This candidate understands ETL architecture. The project is modular, responsibilities are separated, the code uses SQLAlchemy correctly, logging is integrated, validation is isolated, and the pipeline is becoming production-oriented."

That's already well above the level of most beginner ETL portfolio projects, which often consist of a single Python script with a few Pandas operations. The remaining work is less about fixing the architecture and more about adding production features like metrics, rejected-record handling, scheduling, configuration management, and observability. Those are the features that will make this repository stand out on your résumé.

</details>

</details>

</details>

</details>

<br/><hr/><br/>

<details>
    <summary><b>Sprint-20</b></summary>

Perfect. At this point, I'd like us to shift our mindset.

Until now, we've been building an ETL pipeline.

From this sprint onward, we're going to start building a **production ETL platform**.

The difference is significant.

A beginner ETL project answers:

> "Can I move data?"

A production ETL project answers:

> "Can I operate this pipeline every day for the next five years?"

Those are very different problems.

---

# Roadmap From Here

Here's the order I'd follow from now on.

| Sprint | Feature                                  | Importance               |
| ------ | ---------------------------------------- | ------------------------ |
| ✅ 20  | Refactor ETLPipeline into private stages | High                     |
| ✅ 21  | Execution timing and metrics             | High                     |
| ✅ 22  | ETL Run History table                    | High                     |
| ✅ 23  | Reject invalid records (Quarantine)      | Very High                |
| ✅ 24  | Configuration-driven pipelines           | Very High                |
| ✅ 25  | Airflow DAG                              | Essential                |
| ✅ 26  | REST API extraction                      | Essential                |
| ✅ 27  | Incremental API synchronization          | Essential                |
| ✅ 28  | Docker Compose                           | Essential                |
| ✅ 29  | Health checks and monitoring             | Excellent resume feature |

Notice something.

We're no longer adding random features.

Every sprint corresponds directly to something from the job description you shared.

---

# Sprint 20: Refactor ETLPipeline

This sprint won't add any new functionality.

Instead, we're going to improve the architecture.

Right now your `run()` method is doing everything:

```python
extract

profile

standardize

clean

validate

load
```

Today it's around 40 lines.

By Sprint 29 it would be well over 150 lines.

That becomes difficult to maintain.

A senior engineer would probably request a refactor before adding more features.

---

# Target Architecture

Instead of this:

```text
run()

↓

Everything
```

We'll have:

```text
run()

│

├── _extract()

├── _profile()

├── _transform()

├── _validate()

└── _load()
```

Each stage has one responsibility.

---

# Step 1: Refactor Extraction

## File to modify

```
src/pipeline/etl_pipeline.py
```

---

### Create this new private method

Place it **below `__init__()`** and **above `run()`**.

```python
def _extract(self, source: Path):
    """Extract data from the provided source."""

    logger.info("Starting extraction")

    extractor = ExtractorFactory.create(source)

    dataframe = extractor.extract(source)

    logger.info(
        "Extracted %s records",
        len(dataframe),
    )

    return dataframe
```

---

## Update `run()`

Find:

```python
extractor = ExtractorFactory.create(source)

logger.info("Starting extraction")

dataframe = extractor.extract(source)

logger.info(
    "Extracted %s records",
    len(dataframe),
)
```

Replace the whole block with:

```python
dataframe = self._extract(source)
```

---

# Step 2: Refactor Profiling

Create another private method immediately below `_extract()`.

```python
def _profile(self, dataframe):
    """Generate dataset profile."""

    profile = self.profiler.profile(dataframe)

    logger.info(
        "Dataset Profile: %s",
        profile,
    )

    return profile
```

---

Update `run()`.

Replace:

```python
profile = self.profiler.profile(dataframe)

logger.info(
    "Dataset Profile: %s",
    profile,
)
```

with

```python
self._profile(dataframe)
```

Notice something.

We don't need the profile afterwards.

There's no reason to store it.

---

# Step 3: Refactor Transformation

Create another private method.

```python
def _transform(
    self,
    dataframe,
    source_system: str,
):
    """Apply transformation rules."""

    logger.info("Standardizing columns")

    dataframe = self.standardizer.standardize(
        dataframe,
        source_system=source_system,
    )

    logger.info("Cleaning gender values")

    dataframe = self.cleaner.clean_gender(
        dataframe,
    )

    logger.info("Normalizing dates")

    dataframe = self.cleaner.clean_date_of_birth(
        dataframe,
    )

    return dataframe
```

---

Update `run()`.

Replace all transformation code with:

```python
dataframe = self._transform(
    dataframe,
    source_system,
)
```

---

# Step 4: Refactor Validation

Create:

```python
def _validate(self, dataframe):
    """Validate transformed data."""

    logger.info("Running validation")

    results = self.validator.validate(dataframe)

    ValidationReport.log(results)

    return results
```

---

Update `run()`.

Replace:

```python
logger.info("Running validation")

validation_results = self.validator.validate(
    dataframe,
)

ValidationReport.log(validation_results)
```

with

```python
self._validate(dataframe)
```

---

# Step 5: Refactor Loading

Create:

```python
def _load(self, dataframe):
    """Load validated data into PostgreSQL."""

    with SessionLocal() as session:

        loader = DataLoader(session)

        logger.info("Loading records")

        loader.load(dataframe)

        logger.info(
            "Loaded %s records into PostgreSQL.",
            len(dataframe),
        )
```

---

Update `run()`.

Replace

```python
with SessionLocal() as session:
    ...
```

with

```python
self._load(dataframe)
```

---

# Your `run()` Method

After the refactor, `run()` should be reduced to roughly this:

```python
def run(
    self,
    source: Path,
    source_system: str,
):
    logger.info("=" * 60)
    logger.info("Starting ETL Pipeline")

    try:
        dataframe = self._extract(source)

        self._profile(dataframe)

        dataframe = self._transform(
            dataframe,
            source_system,
        )

        self._validate(dataframe)

        self._load(dataframe)

        logger.info(
            "Pipeline completed successfully. Loaded %s records.",
            len(dataframe),
        )

        return dataframe

    except Exception:
        logger.exception("Pipeline execution failed")
        raise
```

Look how easy it is to read.

Even without knowing the implementation details, you understand the workflow immediately.

That's one of the goals of clean architecture.

---

# Test

Run:

```bash
python main.py
```

You should get the exact same output as before.

A good refactor changes the structure of the code, not its behavior.

---

# Interview Corner

An interviewer asks:

> "Why did you split the ETL pipeline into private methods instead of keeping everything in `run()`?"

A strong answer would be:

> "Each ETL stage has a single responsibility. Splitting the workflow into private methods improves readability, makes each stage easier to test in isolation, and simplifies future enhancements such as timing metrics, retries, and monitoring without making the orchestration method difficult to maintain."

---

## 🚀 Preview of Sprint 21

Now comes one of my favorite improvements.

We'll build a lightweight execution timer that measures every stage of the pipeline:

```text
============================================================
ETL Execution Summary

Extraction      : 0.023 s
Profiling       : 0.005 s
Transformation  : 0.014 s
Validation      : 0.003 s
Loading         : 0.041 s
------------------------------------------------------------
Total           : 0.086 s
============================================================
```

We won't sprinkle `time.time()` calls throughout the code. Instead, we'll design a reusable timing utility that can be applied to any ETL stage. It's a cleaner approach, easier to extend, and much closer to how production engineering teams instrument their pipelines.

</details>

<br/><hr/><br/>

<details>
    <summary><b>Sprint-21</b></summary>

Excellent. This is one of the sprints I'm most excited about because it introduces something you'll find in almost every mature ETL platform.

So far, our logs tell us:

```text
Starting extraction...
Extracted 2 records...
Loading records...
Loaded 2 records...
```

That's useful.

But if someone asks:

> "Why did yesterday's ETL job take 12 minutes instead of the usual 3?"

We can't answer.

Today we're fixing that.

---

# Sprint 21: Execution Metrics & Stage Timing

## Business Requirement

As a data engineer, I need to measure how long every ETL stage takes so I can identify performance bottlenecks and monitor pipeline health over time.

---

# What We'll Build

Instead of this:

```text
Starting extraction...
```

We'll have:

```text
Extraction completed in 0.018 s
```

At the end of the run:

```text
============================================================
ETL EXECUTION SUMMARY
============================================================

Extraction      : 0.018 s
Profiling       : 0.004 s
Transformation  : 0.013 s
Validation      : 0.002 s
Loading         : 0.031 s

------------------------------------------------------------

Total           : 0.068 s

============================================================
```

This is much closer to Airflow task metrics.

---

# First Question

Most tutorials would do this:

```python
start = time.time()

...

elapsed = time.time() - start
```

Then repeat it five times.

I don't like that.

We'll build something reusable.

---

# New Project Structure

Create a new package.

```text
src/
    monitoring/
        __init__.py
        timer.py
```

Why `monitoring`?

Because later it will contain:

- timers
- metrics
- health checks
- execution summaries

---

# Step 1: Create `timer.py`

Create:

```text
src/monitoring/timer.py
```

Add:

```python
from time import perf_counter


class StageTimer:
    """Measures execution time for ETL stages."""

    def __init__(self):
        self._timings: dict[str, float] = {}

    def measure(self, stage_name: str, operation):
        """
        Execute an operation and record its execution time.

        Args:
            stage_name: Name of the ETL stage.
            operation: Callable representing the stage.

        Returns:
            Whatever the callable returns.
        """

        start = perf_counter()

        result = operation()

        elapsed = perf_counter() - start

        self._timings[stage_name] = elapsed

        return result

    @property
    def timings(self):
        return self._timings
```

---

# Why `perf_counter()`?

Python offers several clocks.

Many beginners use:

```python
time.time()
```

We don't.

`perf_counter()` is designed specifically for measuring elapsed time.

It has higher precision and isn't affected by system clock adjustments.

If an interviewer asks:

> "Why not `time.time()`?"

You now have the answer.

---

# Step 2: Register the Timer

Open:

```text
src/pipeline/etl_pipeline.py
```

---

### Add the import

```python
from src.monitoring.timer import StageTimer
```

---

### Update `__init__`

Find:

```python
def __init__(self):
    ...
```

Replace it with:

```python
def __init__(self):
    self.profiler = DataProfiler()
    self.standardizer = DataStandardizer()
    self.cleaner = DataCleaner()
    self.validator = DataValidator()

    self.timer = StageTimer()
```

Now every pipeline owns a timer.

---

# Step 3: Time the Extraction Stage

Find:

```python
dataframe = self._extract(source)
```

Replace with:

```python
dataframe = self.timer.measure(
    "Extraction",
    lambda: self._extract(source),
)
```

Let's understand this.

We're not passing the result of `_extract()`.

We're passing the function itself.

The timer executes it and measures how long it takes.

---

# Step 4: Time Profiling

Replace:

```python
self._profile(dataframe)
```

with:

```python
self.timer.measure(
    "Profiling",
    lambda: self._profile(dataframe),
)
```

---

# Step 5: Time Transformation

Replace:

```python
dataframe = self._transform(
    dataframe,
    source_system,
)
```

with:

```python
dataframe = self.timer.measure(
    "Transformation",
    lambda: self._transform(
        dataframe,
        source_system,
    ),
)
```

---

# Step 6: Time Validation

Replace:

```python
self._validate(dataframe)
```

with:

```python
self.timer.measure(
    "Validation",
    lambda: self._validate(dataframe),
)
```

---

# Step 7: Time Loading

Replace:

```python
self._load(dataframe)
```

with:

```python
self.timer.measure(
    "Loading",
    lambda: self._load(dataframe),
)
```

At this point, every stage is timed automatically.

---

# Step 8: Create an Execution Summary

Back in:

```text
src/monitoring/timer.py
```

Add this method.

```python
def summary(self) -> str:
    """Return a formatted execution summary."""

    total = sum(self._timings.values())

    lines = [
        "=" * 60,
        "ETL EXECUTION SUMMARY",
        "=" * 60,
        "",
    ]

    for stage, duration in self._timings.items():
        lines.append(
            f"{stage:<18}: {duration:.3f} s"
        )

    lines.extend(
        [
            "",
            "-" * 60,
            f"{'Total':<18}: {total:.3f} s",
            "=" * 60,
        ]
    )

    return "\n".join(lines)
```

Notice the formatting.

The columns line up nicely regardless of stage name length.

---

# Step 9: Log the Summary

Back in `etl_pipeline.py`.

Find:

```python
logger.info(
    "Pipeline completed successfully. Loaded %s records.",
    len(dataframe),
)
```

Immediately after it, add:

```python
logger.info("\n%s", self.timer.summary())
```

Now every execution ends with a performance report.

---

# Step 10: Test

Run:

```bash
python main.py
```

Expected output:

```text
============================================================
ETL EXECUTION SUMMARY
============================================================

Extraction       : 0.020 s
Profiling        : 0.003 s
Transformation   : 0.009 s
Validation       : 0.002 s
Loading          : 0.027 s

------------------------------------------------------------
Total            : 0.061 s
============================================================
```

Your numbers will differ.

That's expected.

---

# Why This Design?

Many beginners would write:

```python
start = perf_counter()

self._extract(...)

logger.info(...)
```

inside every stage.

That spreads timing logic throughout the codebase.

Instead, we centralized it.

The timer knows how to measure.

The pipeline knows what to execute.

Each class has one responsibility.

That's clean architecture.

---

# One Improvement I'd Make

Right now, we're using `lambda` repeatedly:

```python
lambda: self._extract(source)
```

Five times.

It's clean enough for now.

Later, we'll replace this with a context manager so the code becomes even more readable:

```python
with self.timer.track("Extraction"):
    dataframe = self._extract(source)
```

This is the style you'll often see in production Python code.

We'll introduce that refactor after we've built ETL job history, because it will integrate naturally with our monitoring features.

---

# Interview Corner

Question:

> "Why did you create a reusable timer instead of measuring each stage individually?"

A strong answer:

> "I wanted timing to be a reusable concern rather than embedding measurement logic inside every ETL stage. Encapsulating it in a dedicated monitoring component keeps the pipeline focused on orchestration, makes the timing logic consistent across stages, and allows future extensions such as exporting metrics or integrating with monitoring tools without changing the pipeline itself."

---

## 🚀 What Comes Next

The execution summary is useful while you're watching the terminal.

But what happens after the process exits?

The information is gone.

The next sprint will solve that by creating an **ETL run history** in PostgreSQL. Every execution will persist metadata such as:

- Run ID.
- Start time.
- End time.
- Duration.
- Status.
- Source system.
- Source file.
- Extracted record count.
- Loaded record count.
- Error message, if any.

That feature closely matches what enterprise schedulers and data integration platforms maintain for auditing, troubleshooting, and operational reporting.

</details>

<br/><hr/><br/>

<details>
    <summary><b>Sprint-22</b></summary>

Excellent. We're now entering what I consider the point where this project starts looking like something a professional data engineering team would build.

Up until now, our pipeline processes data correctly. The problem is that once it finishes, we lose almost all operational information.

Think about a real Ministry of Health environment.

Every night at 2:00 AM, an ETL pipeline runs.

One morning someone asks:

> "Did last night's ETL succeed?"

Or:

> "Which hospital file failed?"

Or:

> "How many patient records were loaded yesterday?"

Right now, we can't answer any of those questions.

Production ETL systems don't just move data.

They record every execution.

Today we're going to build exactly that.

---

# Sprint 22: ETL Run History

## Business Requirement

> Every ETL execution should create a permanent execution record so engineers can audit, monitor, and troubleshoot pipeline runs.

---

# What We'll Build

Every pipeline execution inserts one row into PostgreSQL.

Example:

| id  | status  | source_system | extracted | loaded | duration_seconds |
| --- | ------- | ------------- | --------- | ------ | ---------------- |
| 1   | SUCCESS | hospital_a    | 2         | 2      | 0.083            |
| 2   | SUCCESS | hospital_b    | 325       | 325    | 1.462            |
| 3   | FAILED  | hospital_c    | 280       | 0      | 0.593            |

Later we'll expose this through an API and even visualize it.

---

# New Architecture

We'll create a dedicated model for ETL runs.

```text
src/
│
├── database/
│      models.py
│
├── monitoring/
│      timer.py
│      run_tracker.py
│
└── pipeline/
       etl_pipeline.py
```

Notice something.

The pipeline still doesn't know how the database stores ETL runs.

That's intentional.

---

# Step 1: Add the ETLRun Model

## File to modify

```
src/database/models.py
```

---

## Add these imports

Find:

```python
from datetime import date
```

Replace with:

```python
from datetime import date, datetime
```

---

Find:

```python
from sqlalchemy import Date, Integer, String
```

Replace with:

```python
from sqlalchemy import Date, DateTime, Float, Integer, String
```

---

## Add this class

Place it **below the `Patient` model**.

```python
class ETLRun(Base):
    __tablename__ = "etl_runs"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True,
    )

    source_system: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    source_file: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    status: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
    )

    extracted_records: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    loaded_records: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    duration_seconds: Mapped[float] = mapped_column(
        Float,
        nullable=False,
    )

    started_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
    )

    completed_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
    )

    error_message: Mapped[str | None] = mapped_column(
        String,
        nullable=True,
    )
```

---

Run:

```bash
python main.py
```

Your `create_database()` should automatically create:

```
etl_runs
```

Verify:

```sql
SELECT * FROM etl_runs;
```

It should be empty.

---

# Step 2: Create Run Tracker

Create:

```
src/monitoring/run_tracker.py
```

Add:

```python
from datetime import datetime

from src.database.models import ETLRun


class ETLRunTracker:
    """Builds ETL execution records."""

    def __init__(self):
        self.started_at = datetime.utcnow()

    def build(
        self,
        source_system: str,
        source_file: str,
        extracted: int,
        loaded: int,
        duration: float,
        status: str,
        error_message: str | None = None,
    ) -> ETLRun:
        return ETLRun(
            source_system=source_system,
            source_file=source_file,
            status=status,
            extracted_records=extracted,
            loaded_records=loaded,
            duration_seconds=duration,
            started_at=self.started_at,
            completed_at=datetime.utcnow(),
            error_message=error_message,
        )
```

Notice that this class doesn't save anything.

It only builds the model.

That's another application of the Single Responsibility Principle.

---

# Step 3: Create Repository

Create:

```
src/load/run_repository.py
```

Add:

```python
from sqlalchemy.orm import Session

from src.database.models import ETLRun


class ETLRunRepository:
    """Persists ETL execution history."""

    def __init__(self, session: Session):
        self.session = session

    def save(self, run: ETLRun) -> None:
        self.session.add(run)
        self.session.commit()
```

---

# Step 4: Update StageTimer

Open:

```
src/monitoring/timer.py
```

Add:

```python
@property
def total_time(self) -> float:
    return sum(self._timings.values())
```

We'll reuse this everywhere.

---

# Step 5: Register the Tracker

Modify `ETLPipeline.__init__()`.

Find:

```python
self.timer = StageTimer()
```

Immediately below it add:

```python
from src.monitoring.run_tracker import ETLRunTracker
```

at the top of the file, then:

```python
self.run_tracker = ETLRunTracker()
```

---

# Step 6: Save Successful Runs

In `etl_pipeline.py`, inside the `try` block, after:

```python
self._load(dataframe)
```

add:

```python
with SessionLocal() as session:

    from src.load.run_repository import ETLRunRepository

    repository = ETLRunRepository(session)

    run = self.run_tracker.build(
        source_system=source_system,
        source_file=str(source),
        extracted=len(dataframe),
        loaded=len(dataframe),
        duration=self.timer.total_time,
        status="SUCCESS",
    )

    repository.save(run)
```

---

# Step 7: Save Failed Runs

Inside:

```python
except Exception as error:
```

replace the current block with:

```python
except Exception as error:

    logger.exception("Pipeline execution failed")

    with SessionLocal() as session:

        from src.load.run_repository import ETLRunRepository

        repository = ETLRunRepository(session)

        run = self.run_tracker.build(
            source_system=source_system,
            source_file=str(source),
            extracted=0,
            loaded=0,
            duration=self.timer.total_time,
            status="FAILED",
            error_message=str(error),
        )

        repository.save(run)

    raise
```

Now every execution leaves a trace.

---

# Test

Run:

```bash
python main.py
```

Then:

```sql
SELECT
    id,
    status,
    source_system,
    extracted_records,
    loaded_records,
    duration_seconds
FROM etl_runs
ORDER BY id DESC;
```

Example:

| id  | status  | source_system | extracted_records | loaded_records | duration_seconds |
| --- | ------- | ------------- | ----------------- | -------------- | ---------------- |
| 1   | SUCCESS | hospital_a    | 2                 | 2              | 0.081            |

Now intentionally break a CSV file and run again.

You should see:

| status | error_message     |
| ------ | ----------------- |
| FAILED | File not found... |

That's incredibly valuable in production.

---

# One Refactor I'd Make

You've probably noticed something awkward.

We're opening a **second database session** just to save the ETL run.

```python
with SessionLocal() as session:
```

appears twice.

I don't like that.

In the next sprint, we'll refactor this by introducing a `PipelineContext` object that owns:

- One database session.
- One timer.
- One run tracker.

Every stage will share that context.

This eliminates duplicated session management and more closely resembles how enterprise ETL frameworks manage execution state.

---

# Interview Corner

A strong interview question is:

> "Why store ETL execution history in the database instead of relying only on log files?"

A solid answer:

> "Logs are useful for diagnosing technical issues, but they're not structured for querying or reporting. Storing ETL execution metadata in a database allows engineers to analyze historical pipeline performance, identify trends, audit data loads, build dashboards, and monitor reliability over time."

</details>

<br/><hr/><br/>

<details>
    <summary><b>Sprint-23</b></summary>

Excellent. Before adding another feature, I want to make one change to the architecture.

This is exactly what would happen on a real engineering team.

A senior engineer would probably stop us here and say:

> "The features are good, but we're starting to duplicate infrastructure code. Let's clean that up before continuing."

I completely agree.

So this sprint is a **refactor sprint**.

No new functionality.

Much better architecture.

---

# Sprint 23: Introduce PipelineContext

## Why?

Right now our pipeline has several shared objects:

```text
StageTimer

ETLRunTracker

SessionLocal

Logger
```

And we're creating some of them in multiple places.

For example:

```python
with SessionLocal() as session:
```

appears more than once.

If we later add:

- retry support
- rejected-record repository
- audit tables
- notifications
- metrics exporter

our `run()` method will start growing again.

Instead, let's group everything that belongs to a single ETL execution into one object.

This pattern is common in production systems.

---

# Target Architecture

Instead of this:

```text
ETLPipeline

├── StageTimer
├── SessionLocal()
├── ETLRunTracker
├── DataLoader
└── Repository
```

We'll have:

```text
ETLPipeline

        │

        ▼

 PipelineContext

        │

 ├── session

 ├── timer

 ├── tracker

 ├── run statistics

 └── future shared resources
```

Notice how much cleaner this is.

---

# Step 1: Create the Context

Create a new file:

```text
src/pipeline/context.py
```

Add:

```python
from dataclasses import dataclass, field

from sqlalchemy.orm import Session

from src.monitoring.run_tracker import ETLRunTracker
from src.monitoring.timer import StageTimer


@dataclass
class PipelineContext:
    """Shared resources for one ETL execution."""

    session: Session

    timer: StageTimer = field(default_factory=StageTimer)

    tracker: ETLRunTracker = field(default_factory=ETLRunTracker)

    extracted_records: int = 0

    loaded_records: int = 0
```

Notice something.

This object represents one ETL execution.

Not the pipeline itself.

Every run gets a fresh context.

---

# Step 2: Update `ETLPipeline`

## Remove from `__init__()`

Find:

```python
self.timer = StageTimer()

self.run_tracker = ETLRunTracker()
```

Delete both.

Your constructor becomes:

```python
def __init__(self):
    self.profiler = DataProfiler()
    self.standardizer = DataStandardizer()
    self.cleaner = DataCleaner()
    self.validator = DataValidator()
```

---

# Step 3: Create Context in `run()`

Add this import:

```python
from src.pipeline.context import PipelineContext
```

Now, inside `run()`.

Immediately after:

```python
logger.info("Starting ETL Pipeline")
```

replace your current workflow with:

```python
with SessionLocal() as session:

    context = PipelineContext(session=session)

    ...
```

Everything inside the pipeline will now use `context`.

---

# Step 4: Update Timer Usage

Currently you probably have:

```python
self.timer.measure(...)
```

Replace every occurrence with:

```python
context.timer.measure(...)
```

Example.

Replace

```python
dataframe = self.timer.measure(
    "Extraction",
    lambda: self._extract(source),
)
```

with

```python
dataframe = context.timer.measure(
    "Extraction",
    lambda: self._extract(source),
)
```

Do this for:

- Extraction
- Profiling
- Transformation
- Validation
- Loading

---

# Step 5: Store Statistics

Immediately after extraction.

Find:

```python
dataframe = context.timer.measure(...)
```

Below it add:

```python
context.extracted_records = len(dataframe)
```

---

After loading.

Add:

```python
context.loaded_records = len(dataframe)
```

Notice something.

We no longer calculate these values repeatedly.

The context owns them.

---

# Step 6: Refactor `_load()`

Current signature:

```python
def _load(self, dataframe):
```

Replace with:

```python
def _load(
    self,
    dataframe,
    context: PipelineContext,
):
```

Replace:

```python
with SessionLocal() as session:

    loader = DataLoader(session)
```

with:

```python
loader = DataLoader(context.session)
```

The loader now uses the session already owned by the pipeline.

No second session.

---

Update the call.

Replace

```python
lambda: self._load(dataframe)
```

with

```python
lambda: self._load(
    dataframe,
    context,
)
```

---

# Step 7: Refactor Run Repository

Previously we created another session.

Delete this entire block:

```python
with SessionLocal() as session:

    repository = ETLRunRepository(session)
```

Replace with:

```python
repository = ETLRunRepository(
    context.session,
)
```

Now the ETL run history and patient loading happen inside the same session.

That's much cleaner.

---

# Step 8: Update Tracker Usage

Replace

```python
self.run_tracker.build(...)
```

with

```python
context.tracker.build(
    ...
    extracted=context.extracted_records,
    loaded=context.loaded_records,
    duration=context.timer.total_time,
)
```

Everything now comes from the execution context.

---

# Result

Your `run()` method becomes much easier to follow:

```text
run()

│

├── create context

├── Extraction

├── Profiling

├── Transformation

├── Validation

├── Loading

├── Save execution history

└── Commit
```

All shared state lives in one place.

---

# Why This Is Better

Suppose six months from now we add:

```text
Correlation ID

Current filename

Retry count

Pipeline version

Notification service

Metrics exporter

Execution UUID
```

Without `PipelineContext`:

Every method signature grows.

```python
_load(
    dataframe,
    session,
    timer,
    tracker,
    logger,
    ...
)
```

With `PipelineContext`:

```python
_load(
    dataframe,
    context,
)
```

Much cleaner.

---

# One Small Improvement

There's one thing I intentionally did not address yet.

Right now, `_validate()` returns validation results, but we ignore them.

Soon we'll change the validator to return:

```python
ValidationResult
```

containing:

```text
Valid rows

Invalid rows

Validation report

Rejected records
```

That will let us implement one of the most valuable production ETL features:

```text
Bad records

↓

Reject table

↓

Continue loading good records
```

Instead of failing the whole pipeline because two rows had invalid dates.

This is exactly how enterprise healthcare integrations behave.

---

## 🚀 Sprint 24 Preview

This is where your project will become noticeably different from most ETL tutorials.

Instead of rejecting an entire file because of a few bad rows, we'll implement a **quarantine mechanism**.

Imagine a CSV with 100,000 patient records.

Three rows contain invalid dates.

A beginner pipeline:

```text
Validation fails

↓

Nothing loads
```

A production pipeline:

```text
100,000 rows

↓

99,997 valid

↓

Load into warehouse

↓

3 invalid

↓

Store in rejected_records table

↓

Generate validation report
```

That feature alone demonstrates a strong understanding of production data engineering because it prioritizes keeping reliable data flowing while preserving bad records for later investigation.

</details>

<br/><hr/><br/>

<details>
    <summary><b>Sprint-24</b></summary>

This is my favorite sprint of the entire project.

If you finish this sprint well, your ETL project immediately stands out from 95% of beginner ETL projects.

Why?

Because almost every tutorial does this:

```text
Extract
↓

Validate

↓

❌ Invalid row found

↓

Abort pipeline
```

That is terrible in production.

Imagine Rwanda's Ministry of Health sends today's patient data.

There are 1,200,000 patient records.

Only one patient has an invalid birth date.

Should we reject all 1.2 million records?

Absolutely not.

A production pipeline isolates the bad records while allowing the good ones to continue through the pipeline.

That's exactly what we're going to build.

---

# Sprint 24: Reject Invalid Records (Quarantine Pattern)

## Business Requirement

> Invalid records should be separated from valid records instead of causing the entire ETL job to fail.

This pattern is called a **quarantine** or **reject table**.

You'll find it in:

- Informatica
- Talend
- Azure Data Factory
- AWS Glue
- IBM DataStage
- Enterprise healthcare integrations

---

# What We'll Build

Current pipeline:

```text
CSV

↓

Validation

↓

Load Everything
```

New pipeline:

```text
CSV

↓

Validation

↓

Valid Records
      │
      ▼
 Warehouse

Invalid Records
      │
      ▼
 rejected_records
```

Now the pipeline becomes resilient.

---

# First Refactor

Our validator currently returns something like:

```python
{
    "missing_patient_ids": 2,
    "invalid_genders": 1,
    "invalid_dates": 3,
}
```

That's useful for reporting.

But there's one major problem.

We don't know which rows are invalid.

We only know how many.

That isn't enough.

---

# New Architecture

Instead of returning a dictionary,

we'll return a dedicated object.

```text
ValidationResult

├── valid_dataframe

├── invalid_dataframe

└── report
```

This is much more expressive.

---

# Step 1: Create ValidationResult

Create a new file.

```text
src/
    validate/
        result.py
```

---

## Add

```python
from dataclasses import dataclass

import pandas as pd


@dataclass
class ValidationResult:
    """Represents the outcome of data validation."""

    valid_data: pd.DataFrame

    invalid_data: pd.DataFrame

    report: dict[str, int]
```

Notice how much cleaner this is than returning a tuple.

---

# Step 2: Refactor Validator

## File

```text
src/validate/validator.py
```

We're going to replace the return value.

---

## Current

Something similar to:

```python
return {
    ...
}
```

Delete that.

---

## Replace with

```python
from src.validate.result import ValidationResult
```

Now, inside `validate()`.

Create a validation mask.

```python
valid_mask = (
    dataframe["patient_id"].notna()
    & dataframe["gender"].isin(["Male", "Female"])
    & dataframe["date_of_birth"].notna()
)
```

Split the DataFrame.

```python
valid_data = dataframe[valid_mask].copy()

invalid_data = dataframe[~valid_mask].copy()
```

Build the report.

```python
report = {
    "missing_patient_ids": dataframe["patient_id"].isna().sum(),
    "invalid_genders": (~dataframe["gender"].isin(["Male", "Female"])).sum(),
    "invalid_dates": dataframe["date_of_birth"].isna().sum(),
}
```

Return

```python
return ValidationResult(
    valid_data=valid_data,
    invalid_data=invalid_data,
    report=report,
)
```

Much better.

---

# Step 3: Update ValidationReport

## File

```text
src/validate/report.py
```

Current:

```python
ValidationReport.log(results)
```

Replace with

```python
ValidationReport.log(result.report)
```

because we're now receiving a `ValidationResult`.

---

# Step 4: Update ETLPipeline

Current

```python
self._validate(dataframe)
```

Replace with

```python
validation = self._validate(dataframe)
```

Update `_validate()`.

Instead of

```python
results = self.validator.validate(dataframe)

ValidationReport.log(results)

return results
```

replace with

```python
result = self.validator.validate(dataframe)

ValidationReport.log(result.report)

return result
```

---

# Step 5: Load Only Valid Records

Current

```python
self._load(
    dataframe,
    context,
)
```

Replace with

```python
self._load(
    validation.valid_data,
    context,
)
```

This is the biggest behavior change.

We no longer load invalid rows.

---

# Step 6: Track Counts

After validation

replace

```python
context.loaded_records = len(dataframe)
```

with

```python
context.loaded_records = len(validation.valid_data)
```

Now your ETL statistics become accurate.

---

# Step 7: Create Reject Model

## Modify

```text
src/database/models.py
```

Add below `ETLRun`.

```python
from sqlalchemy import JSON
```

Then create:

```python
class RejectedRecord(Base):
    __tablename__ = "rejected_records"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True,
    )

    source_system: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    reason: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    payload: Mapped[dict] = mapped_column(
        JSON,
        nullable=False,
    )
```

Why JSON?

Because tomorrow another source might have 30 columns instead of 6.

We don't want to redesign the database every time.

---

# Step 8: Create Reject Repository

Create

```text
src/load/rejected_repository.py
```

```python
from sqlalchemy.orm import Session

from src.database.models import RejectedRecord


class RejectedRecordRepository:

    def __init__(self, session: Session):
        self.session = session

    def save_many(self, records: list[RejectedRecord]):

        self.session.add_all(records)
```

Notice.

No commit.

The pipeline transaction controls commits.

---

# Step 9: Save Rejected Records

Inside `_validate()` or immediately after it in `run()`.

Build:

```python
rejected = []

for _, row in validation.invalid_data.iterrows():

    rejected.append(
        RejectedRecord(
            source_system=source_system,
            reason="Validation failed",
            payload=row.to_dict(),
        )
    )
```

Then

```python
repository = RejectedRecordRepository(
    context.session,
)

repository.save_many(rejected)
```

Now every rejected record is preserved.

Nothing is lost.

---

# Test

Create a CSV.

```csv
Patient ID,Name,Gender,DOB,Phone,District
P001,Alice,Female,1999-01-15,0788,Gasabo
P002,John,Unknown,1999-02-20,0788,Kicukiro
P003,David,Male,,0788,Huye
```

Run.

Warehouse

```text
patients

↓

Alice
```

Reject table

```text
John

↓

Unknown gender

David

↓

Missing DOB
```

Exactly what we want.

---

<details>
    <summary><b>Addressing some bugs</b></summary>

These are excellent findings. They show you're testing the project like an engineer instead of simply implementing features. Both issues are expected after the `ValidationResult` refactor, and one of them exposes a design flaw we should fix before moving forward.

Let's address them one by one.

---

# Issue 1: Failing Unit Test

This one is straightforward.

## Why it fails

Previously, your validator returned a dictionary:

```python
report = validator.validate(dataframe)

assert report["missing_patient_ids"] == 1
```

Now it returns:

```python
ValidationResult(
    valid_data=...,
    invalid_data=...,
    report={...},
)
```

So this line:

```python
assert report["missing_patient_ids"] == 1
```

tries to index a class, which causes:

```
TypeError:
ValidationResult object is not subscriptable
```

---

## Fix

Open:

```
tests/test_validator.py
```

Replace:

```python
report = validator.validate(dataframe)

assert report["missing_patient_ids"] == 1
assert report["invalid_genders"] == 1
assert report["invalid_dates"] == 1
```

with:

```python
result = validator.validate(dataframe)

assert result.report["missing_patient_ids"] == 1
assert result.report["invalid_genders"] == 1
assert result.report["invalid_dates"] == 1
```

Now add a few more assertions.

This is one advantage of returning a richer object.

```python
assert len(result.valid_data) == 1
assert len(result.invalid_data) == 1
```

Your validator test becomes much stronger.

---

# Issue 2: Timestamp is not JSON serializable

This is the interesting one.

This isn't a PostgreSQL problem.

It isn't a SQLAlchemy problem.

It isn't even a JSON problem.

It's a Pandas problem.

---

## What happened?

Inside your quarantine code you're doing something similar to:

```python
payload=row.to_dict()
```

Looks harmless.

But let's inspect the row.

```python
print(row.to_dict())
```

You'll get something like

```python
{
    "patient_id": "P003",
    "full_name": "David",
    "gender": "Male",
    "date_of_birth": Timestamp("NaT"),
    "district": "Huye"
}
```

or

```python
Timestamp("1999-01-15 00:00:00")
```

A Pandas `Timestamp` is **not** JSON serializable.

When SQLAlchemy tries to insert the JSON column it internally calls

```python
json.dumps(payload)
```

Python immediately throws

```
TypeError

Timestamp is not JSON serializable
```

Exactly the error you saw.

---

# Don't Hack Around It

A beginner solution is:

```python
payload=str(row.to_dict())
```

Never do that.

Now your JSON becomes one giant string.

You lose all structure.

---

# Correct Solution

We need a serializer.

Create a helper.

---

## New file

```
src/utils/json.py
```

Add

```python
from datetime import date, datetime

import pandas as pd


def to_json_serializable(value):
    """Convert objects into JSON-safe values."""

    if pd.isna(value):
        return None

    if isinstance(value, (pd.Timestamp, datetime, date)):
        return value.isoformat()

    return value
```

---

Now add

```python
def row_to_json(row):
    """Convert a Pandas row into JSON."""

    return {
        column: to_json_serializable(value)
        for column, value in row.items()
    }
```

Notice something.

This helper doesn't know anything about ETL.

It simply converts Python objects into JSON-safe objects.

Exactly one responsibility.

---

# Update the Quarantine Code

Instead of

```python
payload=row.to_dict()
```

use

```python
from src.utils.json import row_to_json
```

Then

```python
payload=row_to_json(row)
```

Now

```
Timestamp
```

becomes

```
1999-01-15T00:00:00
```

which PostgreSQL accepts immediately.

---

# There's Another Bug Hidden Here

While reading your traceback I noticed something much more important.

Look carefully.

```
Loading records

↓

commit()

↓

ERROR
```

The commit failed.

Why?

Because rejected records are being inserted before the valid patient records are committed, and both operations are sharing the same SQLAlchemy session.

This exposes a design issue.

---

## Who should commit?

Right now you have commits scattered around.

For example, your `DataLoader` probably contains something like:

```python
self.repository.session.commit()
```

I would remove that completely.

Repositories and loaders should never decide when a transaction finishes.

The pipeline orchestrates the work.

A cleaner design is:

```text
Extract

↓

Transform

↓

Validate

↓

Save valid patients

↓

Save rejected rows

↓

Save ETL run

↓

Commit once
```

One transaction.

One commit.

If anything fails, everything rolls back.

That's how enterprise ETL systems maintain consistency.

---

# I Recommend One Small Refactor Before We Continue

Instead of continuing with more features, I'd like to refactor transaction management.

The goal would be:

```
ETLPipeline

↓

begin transaction

↓

load patients

↓

save rejected rows

↓

save ETL run

↓

commit

↓

done
```

No `commit()` inside:

- `DataLoader`
- `PatientRepository`
- `RejectedRepository`
- `ETLRunRepository`

Each of those classes should only stage changes with:

```python
session.add(...)
```

or

```python
session.add_all(...)
```

The pipeline should perform the single `session.commit()` once everything succeeds, and `session.rollback()` if anything fails.

This gives you atomic ETL runs. Either all related data is persisted together, or none of it is. That's the behavior you'd want in a production healthcare integration pipeline.

</details>

---

# What About the Reason?

Right now

```python
reason="Validation failed"
```

is too generic.

In the next sprint we'll generate reasons like

```text
Invalid gender

Missing patient ID

Invalid date format

Duplicate patient ID

Phone number too short
```

That makes debugging much easier for data stewards.

---

# Why This Sprint Matters

If I were interviewing two candidates:

Candidate A:

> "My ETL pipeline validates records."

Candidate B:

> "My ETL pipeline separates valid and invalid records, stores rejected rows in a quarantine table as JSON for later remediation, and continues loading valid data to maintain data availability."

Candidate B demonstrates a much stronger understanding of production data engineering.

---

## One Final Suggestion

This sprint exposes one weakness in our current validator.

We're validating everything in one large method.

As validation rules grow, that method will become harder to maintain.

In the next refactor, I'd like us to move toward a rule-based validation engine, where each rule is its own class, such as:

```text
src/validate/rules/
├── patient_id_rule.py
├── gender_rule.py
├── date_of_birth_rule.py
├── phone_number_rule.py
└── duplicate_patient_rule.py
```

The validator would simply execute all registered rules and combine their results.

This follows the Open/Closed Principle: adding a new validation rule won't require modifying the validator itself. That's a common design in enterprise ETL frameworks and will make your project significantly more extensible.

---

<details>
    <summary><b>More Clarity on Step-3: Update ValidationReport</b></summary>

Good catch. This is exactly the kind of thing you should question instead of assuming the instructions are always correct.

The confusion comes from the fact that I was referring to the **call site**, not the implementation of `ValidationReport`.

Your `report.py` is already correct:

```python
from src.logging.logger import logger


class ValidationReport:
    @staticmethod
    def log(results: dict) -> None:
        logger.info("Validation Report")
        for rule, count in results.items():
            logger.info("%s: %s", rule, count)
```

There is nothing to change in this file.

---

## What actually changes

The change happens in **`etl_pipeline.py`**, because your validator will no longer return a `dict`.

### Before

Your validator returned:

```python
{
    "missing_patient_ids": 0,
    "invalid_genders": 1,
    "invalid_dates": 2,
}
```

So you had:

```python
validation_results = self.validator.validate(dataframe)

ValidationReport.log(validation_results)
```

Here, `validation_results` was a dictionary.

---

### After introducing `ValidationResult`

Your validator returns something like:

```python
ValidationResult(
    valid_data=...,
    invalid_data=...,
    report={
        "missing_patient_ids": 0,
        "invalid_genders": 1,
        "invalid_dates": 2,
    },
)
```

Now you receive an object, not a dictionary.

So instead of passing the whole object:

```python
ValidationReport.log(result)      # ❌ Wrong
```

you pass only its `report` field:

```python
ValidationReport.log(result.report)   # ✅ Correct
```

---

## Therefore, `_validate()` changes

### Before

```python
def _validate(self, dataframe):
    logger.info("Running validation")

    results = self.validator.validate(dataframe)

    ValidationReport.log(results)

    return results
```

---

### After

```python
def _validate(self, dataframe):
    logger.info("Running validation")

    result = self.validator.validate(dataframe)

    ValidationReport.log(result.report)

    return result
```

Notice that **`ValidationReport` itself did not change**.

Only the type of object returned by `DataValidator.validate()` changed.

---

## My recommendation

I also want to pause the current roadmap for a moment.

We've reached a point where several consecutive sprints introduce significant architectural changes. Before continuing with the quarantine feature, I'd like us to first stabilize the validation layer.

Here's the order I'd recommend:

1. Refactor `ValidationResult` and make sure everything compiles.
2. Verify the pipeline still loads valid records correctly.
3. Refactor validation into reusable rule classes.
4. Then implement the quarantine table.

That progression is smaller, easier to test, and closer to how a production team would evolve the codebase. It also reduces the chances of introducing multiple bugs at once.

<details>
    <summary><b>Step-3 Enhancement...</b></summary>

You're very close, but **no**. There are a couple of inconsistencies because we've mixed two different refactoring stages. This is exactly why I suggested slowing down a bit. Let's review it as if I were reviewing your pull request.

Overall, I'd rate it **9.5/10**. The remaining issues are small but important.

---

# ✅ 1. Biggest Issue: Validation result is ignored

Right now you have:

```python
context.timer.measure(
    "Validation",
    lambda: self._validate(dataframe),
)
```

But `_validate()` now returns a `ValidationResult`.

You're throwing it away.

Later, you do:

```python
self._load(
    dataframe,
    context,
)
```

which loads **all** rows, including invalid ones.

Instead, capture the result:

```python
validation = context.timer.measure(
    "Validation",
    lambda: self._validate(dataframe),
)
```

Then load only the valid records:

```python
context.timer.measure(
    "Loading",
    lambda: self._load(
        validation.valid_data,
        context,
    ),
)
```

This is the biggest issue in the current implementation.

---

# ✅ 2. Loaded record count

Currently:

```python
context.loaded_records = len(dataframe)
```

That was correct before introducing `ValidationResult`.

Now it should be:

```python
context.loaded_records = len(validation.valid_data)
```

Otherwise, your ETL run history will incorrectly report that all records were loaded.

---

# ✅ 3. Return value

Currently:

```python
return dataframe
```

Ask yourself:

What should `run()` return?

Originally it returned the transformed DataFrame because that's all we had.

Now we have:

- `validation.valid_data`
- `validation.invalid_data`

I would return the valid data:

```python
return validation.valid_data
```

Later we might even return the entire `ValidationResult`, but for now, returning the valid records is the better choice.

---

# ✅ 4. `_profile()`

You currently have:

```python
def _profile(self, dataframe):
    profile = self.profiler.profile(dataframe)

    logger.info(
        "Dataset Profile: %s",
        profile,
    )

    return profile
```

Notice that you never use the returned profile.

You're doing:

```python
context.timer.measure(
    "Profiling",
    lambda: self._profile(dataframe),
)
```

No one uses the return value.

I'd simplify `_profile()`:

```python
def _profile(self, dataframe):
    """Generate dataset profile."""

    profile = self.profiler.profile(dataframe)

    logger.info(
        "Dataset Profile: %s",
        profile,
    )
```

No return statement.

Cleaner.

---

# ✅ 5. Loading log

This:

```python
logger.info(
    "Loaded %s records into PostgreSQL.",
    len(dataframe),
)
```

is fine because `_load()` now receives:

```python
validation.valid_data
```

So `len(dataframe)` already represents the valid records.

No changes needed.

---

# ⚠️ 6. Repository import

Currently:

```python
from src.load.run_repository import ETLRunRepository
```

This works.

Personally, I'd move it to:

```text
src/repositories/
```

instead of

```text
src/load/
```

Why?

`ETLRunRepository` doesn't load data.

It persists metadata.

The current location isn't wrong, but after a few more repositories you'll probably want something like:

```text
src/
    repositories/
        patient_repository.py
        rejected_record_repository.py
        etl_run_repository.py
```

For now, you can leave it where it is.

---

# ⚠️ 7. Exception block

This is good:

```python
except Exception as error:
```

Much better than:

```python
except Exception:
```

because you preserve the error message.

---

# ⭐ 8. One thing I would improve

Instead of:

```python
validation = context.timer.measure(
    "Validation",
    lambda: self._validate(dataframe),
)
```

I'd eventually like `_validate()` to update the context itself:

```python
validation = context.validation
```

or

```python
context.validation_result
```

Why?

As the project grows, more parts of the pipeline will need validation details.

Keeping them in the context avoids passing another object around.

That's a future enhancement, not something to change now.

---

# ✅ What `run()` should look like

The key flow should now be:

```python
dataframe = extract()

profile()

dataframe = transform()

validation = validate()

load(validation.valid_data)

context.loaded_records = len(validation.valid_data)

save_run()

return validation.valid_data
```

That's the important change.

---

# My Recommendation Before Moving On

I'd like us to stop adding new features after this change and verify everything still works.

Specifically:

1. Create a CSV with one invalid gender.
2. Run the pipeline.
3. Confirm:
   - `patients` contains only valid rows.
   - `rejected_records` contains the invalid row.
   - `etl_runs.loaded_records` equals only the number of valid rows.
   - The execution summary still prints correctly.

Once those four checks pass, we'll have a solid foundation for the next phase, which will introduce a rule-based validation engine and API ingestion. That sequence will keep the project stable while continuing to add features that align closely with the ETL role you're targeting.

</details>
</details>
</details>

<br/><hr/><br/>

<details>
    <summary><b>Sprint-22 Recap...</b></summary>

Perfect. I think this is the right time to slow down and improve the architecture before adding more ETL features. This is exactly what senior engineers do. They pause feature development periodically to reduce technical debt.

Our goal for the next sprint is simple:

> The pipeline becomes the only class responsible for database transactions.

That means:

- ✅ Repositories only save objects.
- ✅ `DataLoader` only stages inserts.
- ✅ `ETLPipeline` decides when to `commit()` or `rollback()`.

This is called the **Unit of Work** pattern, and you'll see it in many production systems.

---

# Sprint 22: Centralize Transaction Management

## Goal

Current flow:

```text
ETLPipeline
    │
    ├── DataLoader
    │      └── commit()
    │
    ├── RejectedRepository
    │
    └── ETLRunRepository
```

Target flow:

```text
ETLPipeline
    │
    ├── DataLoader
    ├── RejectedRepository
    ├── ETLRunRepository
    │
    ├── session.commit()
    └── session.rollback()
```

Only one commit.

---

# Step 1. Refactor DataLoader

Open:

```text
src/load/loader.py
```

You probably have something similar to this:

```python
class DataLoader:
    ...

    def load(self, dataframe):
        self.repository.save_many(records)

        self.repository.session.commit()
```

or

```python
self.session.commit()
```

### Remove the commit

It should become:

```python
class DataLoader:
    ...

    def load(self, dataframe):
        self.repository.save_many(records)
```

Nothing else.

The loader should never commit.

---

## Why?

Imagine loading one million records.

The loader doesn't know whether another repository still needs to save metadata.

Only the pipeline knows when the ETL job is complete.

---

# Step 2. Check Repositories

Open:

```text
src/load/patient_repository.py
```

Look for:

```python
session.commit()
```

If you find one,

delete it.

The repository should only do:

```python
session.add(...)
```

or

```python
session.add_all(...)
```

---

Do the same for:

```text
src/load/rejected_repository.py
```

and

```text
src/load/run_repository.py
```

None of them should call:

```python
session.commit()
```

or

```python
session.rollback()
```

Repositories only stage database changes.

---

# Step 3. Commit Inside ETLPipeline

Now open:

```text
src/pipeline/etl_pipeline.py
```

Find this section:

```python
repository.save(run)

logger.info(
    "Pipeline completed successfully...",
)
```

Immediately after:

```python
repository.save(run)
```

add:

```python
context.session.commit()
```

Now the flow becomes:

```text
Load valid patients

↓

Save rejected rows

↓

Save ETL run

↓

Commit
```

Exactly what we want.

---

# Step 4. Rollback

Now go to the exception block.

Replace:

```python
except Exception as error:
    logger.exception(...)
```

with:

```python
except Exception as error:
    context.session.rollback()

    logger.exception(
        "Pipeline execution failed"
    )
```

Rollback should happen before anything else.

---

# Why?

Imagine:

```text
Insert patients

↓

Insert rejected rows

↓

Network interruption

↓

Crash
```

Rollback returns the database to its previous state.

Without rollback, SQLAlchemy leaves the session unusable until you explicitly roll it back.

---

# Step 5. Verify

Run the pipeline.

Expected behavior:

```text
Loading records

Loaded 1 records

Saving ETL run

Pipeline completed successfully
```

Check PostgreSQL.

All three tables should still contain data.

Now intentionally create an error.

For example:

```python
raise RuntimeError("Testing rollback")
```

Place it immediately before:

```python
context.session.commit()
```

Run again.

Now verify:

```sql
SELECT COUNT(*) FROM patients;

SELECT COUNT(*) FROM rejected_records;

SELECT COUNT(*) FROM etl_runs;
```

The counts should remain exactly as they were before the run.

That proves the transaction rolled back successfully.

After testing, remove the temporary `raise RuntimeError(...)`.

---

## What comes next

After this sprint, we'll start making the validation engine much more realistic.

Instead of:

```text
reason = "Validation failed"
```

we'll generate row-specific reasons like:

- `Invalid gender`
- `Missing patient ID`
- `Invalid date of birth`
- `Phone number must contain 10 digits`
- `Duplicate patient ID`

That improvement will make the `rejected_records` table useful for data stewards and analysts, which is exactly how quarantine tables are used in real healthcare ETL pipelines.

</details>

<br/><hr/><br/>

<details>
    <summary><b>Next Sprints Planning</b></summary>

Yes. I think this is the right time to move on.

You've reached an important milestone. Instead of continuing to polish transaction management indefinitely, we should start adding features that make the project look like a real healthcare ETL platform. We can always come back for a final refactoring pass later.

## Where we stand

Here's how I'd assess the project so far:

| Component              | Status                 |
| ---------------------- | ---------------------- |
| Project architecture   | ✅ Stable              |
| Modular extractors     | ✅ Complete            |
| Data profiling         | ✅ Complete            |
| Data standardization   | ✅ Complete            |
| Data cleaning          | ✅ Complete            |
| Validation             | ✅ Good foundation     |
| PostgreSQL loading     | ✅ Complete            |
| Upserts                | ✅ Complete            |
| Execution logging      | ✅ Complete            |
| Execution timing       | ✅ Complete            |
| ETL execution history  | ✅ Complete            |
| Rejected records table | ✅ Good foundation     |
| Transaction management | ✅ Good enough for now |

This is already much stronger than the typical ETL portfolio project you'll find online.

---

# Phase 2: Production Data Quality Engine

This is where the project starts resembling the responsibilities in the job description you shared.

Instead of having one validator containing several checks, we'll build a validation engine.

Current architecture:

```text
DataValidator
    ├── validate patient id
    ├── validate gender
    ├── validate date
    └── validate phone
```

Target architecture:

```text
ValidationEngine
        │
        ├── PatientIdRule
        ├── GenderRule
        ├── DateOfBirthRule
        ├── PhoneNumberRule
        ├── DistrictRule
        └── DuplicatePatientRule
```

This is much easier to extend.

---

# Sprint 23: Rule-Based Validation

## Goal

Replace one large validator with independent validation rules.

We'll create a structure like this:

```text
src/
    validate/
        rules/
            base.py
            patient_id.py
            gender.py
            dob.py
            phone.py
```

Later we'll add:

```text
district.py
duplicate_patient.py
national_id.py
```

without changing the validator itself.

This is a classic application of the Open/Closed Principle.

---

## Sprint 24: Specific Rejection Reasons

Instead of storing:

```text
Validation failed
```

we'll generate:

```text
Invalid gender
```

or

```text
Missing patient ID
```

or

```text
Invalid date format
```

or

```text
Phone number must contain 10 digits
```

or

```text
Duplicate patient ID
```

This is how data stewards identify and fix bad records.

---

## Sprint 25: Phone Number Validation

We'll implement checks such as:

- Missing phone number
- Too short
- Too long
- Contains letters
- Invalid Rwanda format

For example:

```text
0788123456      ✅

250788123456    ✅

12345           ❌

07ABC12345      ❌

NULL            ❌
```

---

## Sprint 26: Duplicate Detection

We'll detect:

- Duplicate patient IDs within the incoming file.
- Duplicate patient IDs already in PostgreSQL.
- Duplicate records based on business rules.

This introduces an important ETL concept: data quality versus data integrity.

---

## Sprint 27: Data Quality Metrics

At the end of every run, we'll produce a summary like:

```text
Records extracted : 1000

Valid             : 972

Rejected          : 28

Success rate      : 97.2%

Top rejection reasons

• Invalid phone : 12
• Invalid gender : 8
• Missing DOB : 5
• Missing ID : 3
```

This is the kind of operational insight ETL engineers and analysts use to monitor data quality.

---

## Sprint 28: REST API Extraction

So far we've extracted from:

- CSV
- Excel
- JSON

Next we'll add:

```text
Hospital API

↓

ExtractorFactory

↓

Pipeline
```

We'll use the `requests` library to fetch patient data from a simulated API.

This aligns directly with the job requirement around APIs and data exchange.

---

## Sprint 29: Scheduling

We'll automate the pipeline using:

- Cron (Linux)
- Windows Task Scheduler
- Airflow

We'll begin with Airflow because it's widely used in data engineering.

---

## Sprint 30: Docker

We'll containerize the project with:

- PostgreSQL
- ETL application

using Docker Compose.

That will make the project much easier to run and deploy.

---

## Sprint 31: Documentation

We'll finish with:

- Architecture diagram
- Data flow diagram
- Sequence diagram
- Comprehensive `README.md`
- API documentation
- Interview talking points

By the end, this repository won't just demonstrate Python and SQL. It will tell the story of how you designed a maintainable ETL system, handled data quality, built reusable components, tracked execution history, and prepared the project for API integrations and orchestration. Those are exactly the kinds of decisions interviewers often ask candidates to explain.

I think Sprint 23, the rule-based validation engine, is the right next step. It's one of the biggest architectural improvements remaining, and every validation feature we add afterward will build cleanly on top of it.

</details>

<br/><hr/><br/>

<details>
    <summary><b>Sprint-23</b></summary>

Excellent. This is one of the biggest improvements we'll make to the project. After this sprint, adding new validation rules will become much easier, and your project will look much closer to production ETL software.

# Sprint 23: Rule-Based Validation Engine

## Goal

Instead of one validator containing all validation logic:

```text
DataValidator
    ├── validate patient ids
    ├── validate gender
    ├── validate dates
    └── validate phones
```

we want:

```text
ValidationEngine
        │
        ├── PatientIdRule
        ├── GenderRule
        ├── DateOfBirthRule
        ├── PhoneNumberRule
        └── ...
```

Notice something important.

The validator no longer knows _how_ to validate.

It only coordinates the rules.

This follows the **Open/Closed Principle**.

Later we add:

```
NationalIdRule
```

without modifying `DataValidator`.

---

# Step 1. Create the rules package

Create this directory:

```text
src/
└── validate/
    └── rules/
```

Inside it create:

```text
src/
└── validate/
    └── rules/
        __init__.py
        base.py
        gender.py
        patient_id.py
        date_of_birth.py
```

We won't create `phone.py` yet because we'll dedicate the next sprint to it.

---

# Step 2. Create the base rule

Create

```text
src/validate/rules/base.py
```

Add:

```python
from abc import ABC, abstractmethod

import pandas as pd


class ValidationRule(ABC):
    """Base class for all validation rules."""

    @property
    @abstractmethod
    def name(self) -> str:
        """Human-readable rule name."""

    @abstractmethod
    def check(self, dataframe: pd.DataFrame) -> pd.Series:
        """
        Return a boolean mask.

        True means the row violates this rule.
        """
```

---

## Why return a boolean mask?

Suppose we have

| patient | gender  |
| ------- | ------- |
| Alice   | Female  |
| John    | Unknown |
| David   | Male    |

The rule returns

```python
False
True
False
```

meaning

```
Only row 2 failed.
```

This is much faster than looping row by row.

Pandas is optimized for vectorized operations like this.

---

# Step 3. Create the first rule

Create

```text
src/validate/rules/gender.py
```

Add:

```python
import pandas as pd

from src.validate.rules.base import ValidationRule


class GenderRule(ValidationRule):

    @property
    def name(self):
        return "Invalid gender"

    def check(self, dataframe: pd.DataFrame):

        return ~dataframe["gender"].isin(
            [
                "Male",
                "Female",
            ]
        )
```

Notice how tiny this class is.

One responsibility.

One validation.

Nothing more.

---

# Step 4. Patient ID rule

Create

```text
src/validate/rules/patient_id.py
```

```python
import pandas as pd

from src.validate.rules.base import ValidationRule


class PatientIdRule(ValidationRule):

    @property
    def name(self):
        return "Missing patient ID"

    def check(self, dataframe):

        return dataframe["patient_id"].isna()
```

---

# Step 5. Date rule

Create

```text
src/validate/rules/date_of_birth.py
```

```python
import pandas as pd

from src.validate.rules.base import ValidationRule


class DateOfBirthRule(ValidationRule):

    @property
    def name(self):
        return "Invalid date of birth"

    def check(self, dataframe):

        return dataframe["date_of_birth"].isna()
```

---

# Step 6. Refactor DataValidator

Now open

```text
src/validate/validator.py
```

Don't rewrite everything at once.

First, add a constructor.

Replace your current class definition with:

```python
from src.validate.rules.gender import GenderRule
from src.validate.rules.patient_id import PatientIdRule
from src.validate.rules.date_of_birth import DateOfBirthRule


class DataValidator:

    def __init__(self):

        self.rules = [
            PatientIdRule(),
            GenderRule(),
            DateOfBirthRule(),
        ]
```

Leave the rest of the file untouched for the moment.

Run the project.

It should still import correctly.

If there are import errors, fix those before continuing.

---

# Step 7. Commit

Once you've confirmed the project still starts successfully:

```bash
git add .

git commit -m "refactor(validation): introduce rule-based validation architecture"
```

Notice that we haven't changed the validation behavior yet.

We've only introduced the architecture.

That's intentional.

Small, safe refactors are much easier to test than changing the architecture and business logic in the same commit.

---

## What we'll do in the next sprint

The next sprint will make `DataValidator` execute those rules dynamically instead of containing hardcoded checks.

After that, adding a new rule becomes as simple as:

```python
class PhoneNumberRule(ValidationRule):
    ...
```

and registering it in the validator.

No changes to the validation algorithm itself. That's one of the main benefits of this design.

</details>

<br/><hr/><br/>

<details>
    <summary><b>Sprint-24</b></summary>

Perfect. This sprint is where the architecture starts paying off. We already created the rule classes. Now we're going to make the validator execute them automatically.

After this sprint, adding a new validation rule will take about 20 lines of code instead of modifying a large validator.

---

# Sprint 24: Make `DataValidator` Execute Rules

## Goal

Instead of:

```text
validate patient ids

↓

validate genders

↓

validate dates
```

hardcoded inside `DataValidator`, we'll loop through the registered rules.

---

# Step 1. Open `src/validate/validator.py`

You'll probably have something similar to:

```python
missing_patient_ids = ...

invalid_genders = ...

invalid_dates = ...
```

We're going to replace almost all of that.

---

# Step 2. Import `ValidationResult`

At the top, keep or add:

```python
from src.validate.result import ValidationResult
```

---

# Step 3. Replace `validate()`

Replace your current `validate()` implementation with this:

```python
def validate(self, dataframe):
    """
    Execute every validation rule.
    """

    report = {}

    invalid_mask = None

    for rule in self.rules:

        mask = rule.check(dataframe)

        report[rule.name] = int(mask.sum())

        if invalid_mask is None:
            invalid_mask = mask
        else:
            invalid_mask |= mask

    valid_data = dataframe.loc[~invalid_mask].copy()

    invalid_data = dataframe.loc[invalid_mask].copy()

    return ValidationResult(
        valid_data=valid_data,
        invalid_data=invalid_data,
        report=report,
    )
```

Don't worry if it looks unfamiliar. Let's break it down.

---

# Step 4. Understand `invalid_mask`

Suppose your data is:

| Patient | Gender  | DOB |
| ------- | ------- | --- |
| Alice   | Female  | ✔   |
| John    | Unknown | ✔   |
| David   | Male    | ❌  |

### `GenderRule`

returns

```python
False
True
False
```

---

### `DateOfBirthRule`

returns

```python
False
False
True
```

---

Now this line:

```python
invalid_mask |= mask
```

produces

```python
False
True
True
```

Meaning:

- Alice is valid.
- John is invalid.
- David is invalid.

No loops over rows are needed.

This is one reason Pandas performs well for ETL.

---

# Step 5. Update the report

Notice we changed this:

Previously:

```python
report["invalid_dates"] = ...
```

Now:

```python
report[rule.name] = int(mask.sum())
```

The report automatically becomes:

```python
{
    "Missing patient ID": 0,
    "Invalid gender": 1,
    "Invalid date of birth": 2,
}
```

Now every new rule appears automatically.

---

# Step 6. Run the pipeline

Run:

```bash
py main.py
```

Your validation report should now look like:

```text
Validation Report

Missing patient ID : 0

Invalid gender : 1

Invalid date of birth : 1
```

Notice we didn't modify `ValidationReport`.

It simply prints whatever dictionary it receives.

---

# Step 7. Update the validator test

Open:

```text
tests/test_validator.py
```

Replace:

```python
assert result.report["missing_patient_ids"] == 1
```

with:

```python
assert result.report["Missing patient ID"] == 1
```

Likewise:

Replace

```python
assert result.report["invalid_genders"] == 1
```

with

```python
assert result.report["Invalid gender"] == 1
```

Replace

```python
assert result.report["invalid_dates"] == 1
```

with

```python
assert result.report["Invalid date of birth"] == 1
```

Also keep:

```python
assert len(result.valid_data) == 1
assert len(result.invalid_data) == 1
```

These assertions verify that the validator is correctly splitting the dataset.

---

# Step 8. Run the tests

Run:

```bash
pytest
```

Everything should pass.

---

# Why this is a significant improvement

At the beginning of the project, adding a validation rule required editing the validator itself.

Now adding a rule only requires:

1. Creating a new class.
2. Registering it in `self.rules`.

The validation algorithm never changes.

That's a common pattern in production ETL systems because validation requirements evolve over time.

---

## Next Sprint

The next sprint is one of my favorites because it makes the quarantine table much more useful.

Instead of every rejected row having:

```text
Validation failed
```

each row will include its specific reason, such as:

```text
Invalid gender
Missing patient ID
Invalid date of birth
Phone number must contain 10 digits
```

That will turn `rejected_records` into a practical data quality report rather than just a storage table for invalid rows.

</details>

<br/><hr/><br/>

<details>
    <summary><b>Sprint-25</b></summary>

Excellent. This sprint is one of the most important in the entire project because it moves us from **record-level validation** to **rule-level diagnostics**.

Right now, every rejected row is stored like this:

| payload | reason            |
| ------- | ----------------- |
| {...}   | Validation failed |

That isn't very useful.

A data steward wants to know exactly **why** a record failed.

After this sprint, your table will look like this:

| patient_id | reason                |
| ---------- | --------------------- |
| P002       | Invalid gender        |
| P003       | Invalid date of birth |
| P004       | Missing patient ID    |
| P005       | Invalid phone number  |

This is much closer to what production ETL systems do.

---

# Sprint 25: Store the Exact Validation Reason

## Step 1. Improve the `ValidationRule` contract

Open:

```text
src/validate/rules/base.py
```

Replace the abstract class with this:

```python
from abc import ABC, abstractmethod

import pandas as pd


class ValidationRule(ABC):
    """Base class for every validation rule."""

    @property
    @abstractmethod
    def name(self) -> str:
        """Human-readable validation message."""

    @abstractmethod
    def check(self, dataframe: pd.DataFrame) -> pd.Series:
        """
        Return a boolean mask.

        True means the row violates this rule.
        """
```

Nothing major changes here. We simply make it clear that `name` is the message that will eventually be stored in the database.

---

# Step 2. Extend `ValidationResult`

Open:

```text
src/validate/result.py
```

Currently it probably looks similar to:

```python
from dataclasses import dataclass
import pandas as pd


@dataclass
class ValidationResult:
    valid_data: pd.DataFrame
    invalid_data: pd.DataFrame
    report: dict
```

Replace it with:

```python
from dataclasses import dataclass

import pandas as pd


@dataclass
class ValidationResult:
    valid_data: pd.DataFrame
    invalid_data: pd.DataFrame
    report: dict

    invalid_reasons: dict[int, list[str]]
```

Notice the new field.

---

## What is `invalid_reasons`?

Suppose your dataframe is

| Index | Patient | Gender  | DOB |
| ----: | ------- | ------- | --- |
|     0 | Alice   | Female  | ✔   |
|     1 | John    | Unknown | ✔   |
|     2 | David   | Male    | ❌  |

We want to produce

```python
{
    1: ["Invalid gender"],
    2: ["Invalid date of birth"],
}
```

Later:

```python
{
    5: [
        "Invalid gender",
        "Phone number too short",
    ]
}
```

A row may violate several rules.

---

# Step 3. Update `DataValidator.validate()`

Open:

```text
src/validate/validator.py
```

Inside `validate()`, after

```python
report = {}
```

add

```python
invalid_reasons = {}
```

---

Now find the loop:

```python
for rule in self.rules:
```

Immediately after

```python
mask = rule.check(dataframe)
```

add:

```python
failed_indexes = dataframe.index[mask]

for index in failed_indexes:
    invalid_reasons.setdefault(index, []).append(rule.name)
```

This builds the dictionary of reasons.

---

At the bottom of the function, update the return statement.

Replace

```python
return ValidationResult(
    valid_data=valid_data,
    invalid_data=invalid_data,
    report=report,
)
```

with

```python
return ValidationResult(
    valid_data=valid_data,
    invalid_data=invalid_data,
    report=report,
    invalid_reasons=invalid_reasons,
)
```

---

# Step 4. Update `etl_pipeline.py`

Open:

```text
src/pipeline/etl_pipeline.py
```

Find this block:

```python
for _, row in validation.invalid_data.iterrows():
    rejected.append(
        RejectedRecord(
            source_system=source_system,
            reason="Validation failed",
            payload=row_to_json(row),
        )
    )
```

Replace it with:

```python
for index, row in validation.invalid_data.iterrows():

    reasons = validation.invalid_reasons.get(index, [])

    rejected.append(
        RejectedRecord(
            source_system=source_system,
            reason=", ".join(reasons),
            payload=row_to_json(row),
        )
    )
```

Now every rejected record receives its actual reason.

<details>
    <summary><b>Full guidance</b></summary>

You're very close. The good news is that your refactor into `_save_rejected_records()` was the right move. The only thing left is to update it so it uses the new `invalid_reasons` produced by the validation engine instead of the hardcoded `"Validation failed"` string.

## Replace the entire `_save_rejected_records()` method

Replace this:

```python
def _save_rejected_records(
    self,
    validation,
    source_system: str,
    context: PipelineContext,
) -> None:
    """Persist invalid records produced during validation."""
    rejected = [
        RejectedRecord(
            source_system=source_system,
            reason="Validation failed",
            payload=row_to_json(row),
        )
        for _, row in validation.invalid_data.iterrows()
    ]

    if rejected:
        repository = RejectedRecordRepository(context.session)
        repository.save_many(rejected)
```

with this:

```python
def _save_rejected_records(
    self,
    validation,
    source_system: str,
    context: PipelineContext,
) -> None:
    """Persist invalid records produced during validation."""
    rejected = []

    for index, row in validation.invalid_data.iterrows():

        reasons = validation.invalid_reasons.get(index, [])

        rejected.append(
            RejectedRecord(
                source_system=source_system,
                reason=", ".join(reasons),
                payload=row_to_json(row),
            )
        )

    if rejected:
        repository = RejectedRecordRepository(context.session)
        repository.save_many(rejected)
```

Nothing else in `run()` changes.

---

## An even better refactor

Since we're trying to make this look like production code, I would take it one step further.

The `append()` inside the loop is a bit verbose. A list comprehension is cleaner and more Pythonic.

Replace the method above with:

```python
def _save_rejected_records(
    self,
    validation,
    source_system: str,
    context: PipelineContext,
) -> None:
    """Persist invalid records produced during validation."""

    rejected = [
        RejectedRecord(
            source_system=source_system,
            reason=", ".join(
                validation.invalid_reasons.get(index, [])
            ),
            payload=row_to_json(row),
        )
        for index, row in validation.invalid_data.iterrows()
    ]

    if rejected:
        repository = RejectedRecordRepository(context.session)
        repository.save_many(rejected)
```

I prefer this version because:

- It has fewer lines.
- It avoids manually calling `append()`.
- It expresses "transform every invalid row into a `RejectedRecord`" very clearly.

---

## I also noticed one more improvement

Your `run()` method currently has:

```python
repository = ETLRunRepository(context.session)

run = context.tracker.build(
    ...
)

repository.save(run)
```

The same pattern appears again in the `except` block.

That duplication is a good candidate for another private method.

For example:

```python
def _save_pipeline_run(
    self,
    context: PipelineContext,
    source: Path,
    source_system: str,
    status: str,
    error_message: str | None = None,
):
    repository = ETLRunRepository(context.session)

    run = context.tracker.build(
        source_system=source_system,
        source_file=str(source),
        extracted=context.extracted_records,
        loaded=context.loaded_records,
        duration=context.timer.total_time,
        status=status,
        error_message=error_message,
    )

    repository.save(run)
```

Then your `run()` method becomes much shorter.

Success case:

```python
self._save_pipeline_run(
    context=context,
    source=source,
    source_system=source_system,
    status="SUCCESS",
)
```

Failure case:

```python
self._save_pipeline_run(
    context=context,
    source=source,
    source_system=source_system,
    status="FAILED",
    error_message=str(error),
)
```

This keeps `run()` focused on orchestrating the ETL workflow rather than handling persistence details.

At this point, your `ETLPipeline` is starting to look like a real orchestration service, with each helper method responsible for one stage of the pipeline. That's exactly the direction you want before moving on to the `PhoneNumberRule` and additional validation rules.

</details>

---

# Step 5. Test

Use your existing CSV:

```csv
Patient ID,Name,Gender,DOB,Phone,District
P001,Alice,Female,1999-01-15,0788,Gasabo
P002,John,Unknown,1999-02-20,0788,Kicukiro
P003,David,Male,,0788,Huye
```

Expected `rejected_records`:

| patient_id | reason                |
| ---------- | --------------------- |
| P002       | Invalid gender        |
| P003       | Invalid date of birth |

Later, when we add phone validation, you should see:

| patient_id | reason                                                     |
| ---------- | ---------------------------------------------------------- |
| P002       | Invalid gender, Phone number must contain 10 digits        |
| P003       | Invalid date of birth, Phone number must contain 10 digits |

No changes to the pipeline will be needed. The rule engine handles it automatically.

---

# Step 6. Add a Test

Open:

```text
tests/test_validator.py
```

After your existing assertions, add:

```python
assert result.invalid_reasons[1] == ["Invalid gender"]
assert result.invalid_reasons[2] == ["Invalid date of birth"]
```

This verifies that the validator reports the exact reason for each rejected row.

Run:

```bash
pytest
```

Everything should still pass.

<details>
    <summary><b>More clarity</b></summary>

This is actually a good sign. Your validation engine is working correctly. The problem is with the test expectations, not the validator.

Let's walk through it.

## Why the test is failing

Your test data is:

```python
dataframe = pd.DataFrame(
    {
        "patient_id": ["P001", None],
        "gender": ["Male", "Unknown"],
        "date_of_birth": [
            "1999-01-15",
            None,
        ],
    }
)
```

This becomes:

| Index | patient_id | gender  | date_of_birth |
| ----: | ---------- | ------- | ------------- |
|     0 | P001       | Male    | 1999-01-15    |
|     1 | None       | Unknown | NaT           |

Now let's evaluate every rule.

### PatientIdRule

```python
return dataframe["patient_id"].isna()
```

Result:

```text
False
True
```

---

### GenderRule

```python
return ~dataframe["gender"].isin(["Male", "Female"])
```

Result:

```text
False
True
```

---

### DateOfBirthRule

```python
return dataframe["date_of_birth"].isna()
```

Result:

```text
False
True
```

---

All three rules fail on the same row.

So your validator correctly builds:

```python
result.invalid_reasons
```

as

```python
{
    1: [
        "Missing patient ID",
        "Invalid gender",
        "Invalid date of birth",
    ]
}
```

That is exactly what we designed it to do.

---

## Why your assertion fails

You wrote:

```python
assert result.invalid_reasons[1] == ["Invalid gender"]
```

But the actual value is

```python
[
    "Missing patient ID",
    "Invalid gender",
    "Invalid date of birth",
]
```

Those aren't equal, so pytest fails.

---

# Option 1 (Recommended)

Check the complete list.

Replace:

```python
assert result.invalid_reasons[1] == ["Invalid gender"]
assert result.invalid_reasons[2] == ["Invalid date of birth"]
```

with:

```python
assert result.invalid_reasons[1] == [
    "Missing patient ID",
    "Invalid gender",
    "Invalid date of birth",
]
```

Also notice something else:

There is **no index 2**.

Your DataFrame only has rows:

```text
0
1
```

So this assertion is incorrect:

```python
assert result.invalid_reasons[2] == ...
```

There is no row with index `2`.

---

# Option 2 (Even Better)

Instead of checking the entire list, check that each expected reason is present.

```python
reasons = result.invalid_reasons[1]

assert "Missing patient ID" in reasons
assert "Invalid gender" in reasons
assert "Invalid date of birth" in reasons
```

I actually prefer this approach because it makes the test less brittle. If you later add another validation rule, such as `PhoneNumberRule`, the test will still pass as long as those three reasons are present.

---

# Even Better Test Data

Right now, one row violates every rule.

That's not ideal because you're testing several things at once.

I'd rewrite the test data like this:

```python
dataframe = pd.DataFrame(
    {
        "patient_id": [
            "P001",
            None,
            "P003",
            "P004",
        ],
        "gender": [
            "Male",
            "Male",
            "Unknown",
            "Female",
        ],
        "date_of_birth": [
            "1999-01-15",
            "2000-01-01",
            "1998-05-10",
            None,
        ],
    }
)
```

Now each row has exactly one problem:

| Index | Problem               |
| ----: | --------------------- |
|     0 | Valid                 |
|     1 | Missing patient ID    |
|     2 | Invalid gender        |
|     3 | Invalid date of birth |

Then your assertions become much clearer:

```python
assert result.invalid_reasons[1] == ["Missing patient ID"]
assert result.invalid_reasons[2] == ["Invalid gender"]
assert result.invalid_reasons[3] == ["Invalid date of birth"]
```

I recommend this second dataset because each test case isolates a single validation rule. That's a common testing practice and makes failures much easier to diagnose.

---

<details>
    <summary><b>Refined one</b></summary>

Almost. There's one assertion that also needs to change.

Your new dataset has **4 rows**:

| Index | Status                |
| ----: | --------------------- |
|     0 | Valid                 |
|     1 | Missing patient ID    |
|     2 | Invalid gender        |
|     3 | Invalid date of birth |

That means:

- Valid rows = **1** ✅
- Invalid rows = **3**, not **1**.

So this assertion:

```python
assert len(result.invalid_data) == 1
```

will fail.

## I would write the test like this

```python
import pandas as pd

from src.validate.validator import DataValidator


def test_validation_counts():
    dataframe = pd.DataFrame(
        {
            "patient_id": [
                "P001",
                None,
                "P003",
                "P004",
            ],
            "gender": [
                "Male",
                "Male",
                "Unknown",
                "Female",
            ],
            "date_of_birth": [
                "1999-01-15",
                "2000-01-01",
                "1998-05-10",
                None,
            ],
        }
    )

    dataframe["date_of_birth"] = pd.to_datetime(
        dataframe["date_of_birth"],
        errors="coerce",
    )

    validator = DataValidator()

    result = validator.validate(dataframe)

    assert result.report["Missing patient ID"] == 1
    assert result.report["Invalid gender"] == 1
    assert result.report["Invalid date of birth"] == 1

    assert len(result.valid_data) == 1
    assert len(result.invalid_data) == 3

    assert result.invalid_reasons[1] == [
        "Missing patient ID",
    ]

    assert result.invalid_reasons[2] == [
        "Invalid gender",
    ]

    assert result.invalid_reasons[3] == [
        "Invalid date of birth",
    ]
```

## Why I prefer this test

This is a much stronger unit test because each invalid row tests exactly one rule.

Previously, one row violated three rules at once:

| Row | Missing ID | Invalid Gender | Invalid DOB |
| --- | ---------- | -------------- | ----------- |
| 1   | ✅         | ✅             | ✅          |

If the test failed, you had to investigate which rule caused it.

Now each row has a single responsibility:

| Row | What it tests         |
| --- | --------------------- |
| 0   | Valid record          |
| 1   | Missing patient ID    |
| 2   | Invalid gender        |
| 3   | Invalid date of birth |

This makes failures much easier to understand and maintain.

### One small improvement

I would also add these assertions to verify that the validator splits the data correctly:

```python
assert result.valid_data.iloc[0]["patient_id"] == "P001"

assert set(result.invalid_data["patient_id"].fillna("MISSING")) == {
    "MISSING",
    "P003",
    "P004",
}
```

These assertions confirm not only the counts but also that the correct records ended up in the valid and invalid datasets. That's the sort of detail that makes unit tests more robust and helps catch regressions if the validation logic changes later.

</details>

</details>

---

## Why this matters

At this point, you've built a validation engine that separates concerns cleanly:

- Rules decide **whether** a row is valid.
- The validator aggregates results.
- The pipeline stores rejected rows.
- The database records exactly **why** each row failed.

That's a solid design and one you'd be comfortable explaining in an interview.

### Next Sprint

We'll implement `PhoneNumberRule`, including normalization and Rwanda-specific validation. That will demonstrate how easily new validation rules plug into the engine without changing the validator's core logic.

</details>

<br/><hr/><br/>

<details>
    <summary><b>Sprint-26</b></summary>

Perfect. I think this is the best next sprint because it completes one of the biggest missing pieces in our data quality engine.

After this sprint, your validator will start looking much more like what you'd find in a real health information system.

---

# Sprint 26: Phone Number Validation

## Goal

Introduce a dedicated `PhoneNumberRule`.

After this sprint, we'll validate:

- Missing phone number
- Too short
- Too long
- Invalid characters
- Rwanda phone number format

We'll also produce meaningful rejection reasons like:

```text
Invalid phone number
```

Later we'll make the message even more specific ("Phone number too short", etc.).

---

# Step 1. Create the rule

Create:

```text
src/validate/rules/phone.py
```

Add:

```python
import pandas as pd

from src.validate.rules.base import ValidationRule


class PhoneNumberRule(ValidationRule):
    """Validates Rwanda phone numbers."""

    @property
    def name(self) -> str:
        return "Invalid phone number"

    def check(
        self,
        dataframe: pd.DataFrame,
    ) -> pd.Series:

        phone = dataframe["phone_number"].fillna("")

        return ~phone.str.fullmatch(
            r"(07\d{8}|2507\d{8})"
        )
```

---

## Why this regex?

We want to accept both formats.

Local format

```text
0788123456
```

International format

```text
250788123456
```

The regex

```text
07\d{8}
```

means

```text
07

+

8 digits
```

Example

```text
0788123456
```

Exactly 10 digits.

---

Second format

```text
2507\d{8}
```

means

```text
2507

+

8 digits
```

Example

```text
250788123456
```

Exactly 12 digits.

---

# Step 2. Register the rule

Open

```text
src/validate/validator.py
```

Import

```python
from src.validate.rules.phone import PhoneNumberRule
```

Then update

```python
self.rules = [
```

to

```python
self.rules = [
    PatientIdRule(),
    GenderRule(),
    DateOfBirthRule(),
    PhoneNumberRule(),
]
```

Done.

No other code changes.

That's exactly why we built the rule engine.

---

# Step 3. Update the validator test

Open

```text
tests/test_validator.py
```

We'll improve the test data.

Replace the dataframe with:

```python
dataframe = pd.DataFrame(
    {
        "patient_id": [
            "P001",
            None,
            "P003",
            "P004",
            "P005",
        ],
        "gender": [
            "Male",
            "Male",
            "Unknown",
            "Female",
            "Female",
        ],
        "date_of_birth": [
            "1999-01-15",
            "2000-01-01",
            "1998-05-10",
            None,
            "1995-06-01",
        ],
        "phone_number": [
            "0788123456",
            "0788123456",
            "0788123456",
            "0788123456",
            "12345",
        ],
    }
)
```

Now every rule has exactly one failing row.

---

# Step 4. Update assertions

Add

```python
assert result.report["Invalid phone number"] == 1
```

Update

```python
assert len(result.invalid_data) == 4
```

because now four records are invalid.

Then add

```python
assert result.invalid_reasons[4] == [
    "Invalid phone number",
]
```

---

# Step 5. Test the pipeline

Create a CSV like this:

```csv
Patient ID,Name,Gender,DOB,Phone,District
P001,Alice,Female,1999-01-15,0788123456,Gasabo
P002,John,Male,1999-02-20,250788123456,Kicukiro
P003,David,Male,2000-03-15,12345,Huye
P004,Eric,Female,1998-01-01,07ABC12345,Musanze
P005,Jane,Female,1997-06-12,,Rubavu
```

Expected results:

| Patient | Result   |
| ------- | -------- |
| P001    | Valid    |
| P002    | Valid    |
| P003    | Rejected |
| P004    | Rejected |
| P005    | Rejected |

The rejected records table should contain:

| Patient | Reason               |
| ------- | -------------------- |
| P003    | Invalid phone number |
| P004    | Invalid phone number |
| P005    | Invalid phone number |

---

# What we've achieved

Notice how little we changed:

- One new class.
- One import.
- One line in `self.rules`.

Everything else worked automatically.

That's exactly what we wanted when we refactored to a rule engine.

---

# Sprint 27 Preview

The next sprint will make the validator even smarter.

Instead of:

```text
Invalid phone number
```

we'll identify the exact cause:

```text
Phone number is missing
```

```text
Phone number contains letters
```

```text
Phone number too short
```

```text
Phone number too long
```

```text
Invalid Rwanda prefix
```

This is the kind of feedback data stewards rely on to correct records efficiently. It also demonstrates a more advanced validation design because each rejected record carries precise, actionable information instead of a generic error.

</details>

<br/><hr/><br/>

<details>
    <summary><b>Sprint-27</b></summary>

Excellent. From this point onward, we're entering what I'd call the "Senior ETL Engineer" part of the project. The basic pipeline is complete. The remaining sprints focus on robustness, maintainability, observability, and production readiness.

The next thing I'd improve isn't adding more validation rules. It's improving how those rules work.

---

# Sprint 27: Rich Validation Results

## Current situation

Right now every rule only returns a boolean mask.

For example:

```python
return dataframe["phone_number"].isna()
```

or

```python
return ~phone.str.fullmatch(...)
```

The problem is that a boolean only tells us **whether** the row failed.

It doesn't tell us **why**.

---

## Our goal

Instead of this:

```text
PhoneNumberRule

↓

False
True
False
True
```

we want something closer to:

| Row | Error                         |
| --- | ----------------------------- |
| 0   | None                          |
| 1   | Phone number too short        |
| 2   | None                          |
| 3   | Phone number contains letters |

Notice how much richer this information is.

---

# Step 1. Create a ValidationIssue model

Create a new file:

```text
src/validate/issue.py
```

Add:

```python
from dataclasses import dataclass


@dataclass(slots=True)
class ValidationIssue:
    """Represents a single validation failure."""

    row_index: int
    rule: str
    message: str
```

---

## Why this class?

Currently we store:

```python
{
    3: [
        "Invalid gender",
        "Invalid phone number",
    ]
}
```

Instead we'll store objects:

```python
ValidationIssue(
    row_index=3,
    rule="PhoneNumberRule",
    message="Phone number too short",
)
```

This gives us much more flexibility.

---

# Step 2. Create a richer result model

Open:

```text
src/validate/result.py
```

Currently:

```python
@dataclass
class ValidationResult:
    valid_data: pd.DataFrame
    invalid_data: pd.DataFrame
    report: dict
    invalid_reasons: dict
```

Replace with:

```python
from dataclasses import dataclass

import pandas as pd

from src.validate.issue import ValidationIssue


@dataclass(slots=True)
class ValidationResult:
    valid_data: pd.DataFrame
    invalid_data: pd.DataFrame
    report: dict[str, int]
    issues: list[ValidationIssue]
```

Notice:

We no longer need

```python
invalid_reasons
```

Everything will come from

```python
issues
```

---

# Step 3. Update ValidationRule

Open

```text
src/validate/rules/base.py
```

Add a new method:

```python
def build_issue(
    self,
    row_index: int,
):
    from src.validate.issue import ValidationIssue

    return ValidationIssue(
        row_index=row_index,
        rule=self.__class__.__name__,
        message=self.name,
    )
```

Every rule now knows how to create its own issue.

---

# Step 4. Refactor DataValidator

Currently:

```python
invalid_reasons = {}
```

Replace it with:

```python
issues = []
```

---

Inside your rule loop replace:

```python
failed_indexes = dataframe.index[mask]

for index in failed_indexes:
    invalid_reasons.setdefault(index, []).append(rule.name)
```

with

```python
failed_indexes = dataframe.index[mask]

for index in failed_indexes:
    issues.append(
        rule.build_issue(index)
    )
```

---

Return

```python
ValidationResult(
    valid_data=valid_data,
    invalid_data=invalid_data,
    report=report,
    issues=issues,
)
```

---

# Step 5. Update ETLPipeline

Replace

```python
validation.invalid_reasons
```

with

```python
validation.issues
```

Build a lookup:

```python
issues_by_row = {}

for issue in validation.issues:
    issues_by_row.setdefault(
        issue.row_index,
        [],
    ).append(issue.message)
```

Then continue creating `RejectedRecord` objects exactly as before:

```python
reason=", ".join(...)
```

Nothing changes in the database schema.

<details>
    <summary><b>More Clarity...</b></summary>

You're very close. The only reason this no longer works is because `validation.issues` is **not a dictionary anymore**.

Previously, you had something like:

```python
validation.invalid_reasons = {
    1: ["Invalid gender"],
    3: ["Invalid phone number"],
}
```

So this worked:

```python
validation.invalid_reasons.get(index, [])
```

Now you've refactored to:

```python
validation.issues
```

which is a list of `ValidationIssue` objects:

```python
[
    ValidationIssue(
        row_index=1,
        rule="GenderRule",
        message="Invalid gender",
    ),
    ValidationIssue(
        row_index=3,
        rule="PhoneNumberRule",
        message="Invalid phone number",
    ),
]
```

A list doesn't have a `.get()` method, so we first need to convert it into a lookup dictionary.

---

# Step 1. Open `_save_rejected_records()`

Currently you have:

```python
def _save_rejected_records(
    self,
    validation,
    source_system: str,
    context: PipelineContext,
) -> None:
```

Leave the method signature exactly as it is.

---

# Step 2. Build the lookup

Immediately after the docstring, before creating `rejected`, add:

```python
issues_by_row = {}

for issue in validation.issues:
    issues_by_row.setdefault(
        issue.row_index,
        [],
    ).append(issue.message)
```

Your method now starts like this:

```python
def _save_rejected_records(
    self,
    validation,
    source_system: str,
    context: PipelineContext,
) -> None:
    """Persist invalid records produced during validation."""

    issues_by_row = {}

    for issue in validation.issues:
        issues_by_row.setdefault(
            issue.row_index,
            [],
        ).append(issue.message)
```

---

# Step 3. Update the list comprehension

Right now you have:

```python
reason=", ".join(
    validation.issues.get(index, [])
),
```

Replace only that line with:

```python
reason=", ".join(
    issues_by_row.get(index, [])
),
```

Nothing else changes.

So the entire list comprehension becomes:

```python
rejected = [
    RejectedRecord(
        source_system=source_system,
        reason=", ".join(
            issues_by_row.get(index, [])
        ),
        payload=row_to_json(row),
    )
    for index, row in validation.invalid_data.iterrows()
]
```

---

# Step 4. What happens now?

Suppose your validator produced these issues:

```python
[
    ValidationIssue(
        row_index=2,
        message="Invalid gender",
        rule="GenderRule",
    ),
    ValidationIssue(
        row_index=2,
        message="Invalid phone number",
        rule="PhoneNumberRule",
    ),
    ValidationIssue(
        row_index=4,
        message="Missing patient ID",
        rule="PatientIdRule",
    ),
]
```

The lookup becomes:

```python
issues_by_row = {
    2: [
        "Invalid gender",
        "Invalid phone number",
    ],
    4: [
        "Missing patient ID",
    ],
}
```

Then when the comprehension reaches:

```python
index = 2
```

it generates:

```python
RejectedRecord(
    reason="Invalid gender, Invalid phone number",
)
```

When it reaches:

```python
index = 4
```

it generates:

```python
RejectedRecord(
    reason="Missing patient ID",
)
```

Exactly what we want.

---

# Why not search the list every time?

You might wonder why we don't do something like:

```python
[
    issue.message
    for issue in validation.issues
    if issue.row_index == index
]
```

inside the loop.

That would work, but it would repeatedly scan the entire `validation.issues` list for every invalid row.

If there are:

- 10,000 invalid rows
- 20,000 validation issues

you'd end up scanning those 20,000 issues thousands of times.

By building `issues_by_row` once, the pipeline does a single pass through the issues and then performs fast dictionary lookups. This approach scales much better for large ETL jobs.

I would keep the lookup exactly as shown because it's the pattern you'll commonly see in production data engineering codebases.

</details>

---

## Why is this better?

Suppose next month we want to save:

- severity
- validation rule
- category
- field name
- remediation

We simply expand `ValidationIssue`.

We don't touch the validator.

---

Example:

```python
ValidationIssue(
    row_index=15,
    rule="PhoneNumberRule",
    message="Phone number too short",
)
```

Later:

```python
ValidationIssue(
    row_index=15,
    rule="PhoneNumberRule",
    field="phone_number",
    severity="WARNING",
    message="Phone number too short",
    suggestion="Expected 10 digits.",
)
```

The architecture already supports it.

---

# Why I'm choosing this sprint before more rules

Many tutorials keep adding validation rules until the validator becomes difficult to maintain.

We're doing the opposite.

We're strengthening the architecture first so that adding the next 10 or 20 rules is straightforward and keeps the codebase clean.

After this sprint, the remaining work becomes much easier.

## Sprint 28

We'll implement a reusable **DuplicatePatientIdRule**, which detects duplicate IDs within the incoming dataset before loading. That's a common requirement in production ETL pipelines and a valuable topic to discuss in interviews because it distinguishes file-level validation from database-level conflict handling.

</details>

<br/><hr/><br/>

<details>
    <summary><b>Sprint-28</b></summary>

Excellent. This is one of the most important validation rules you'll build. In fact, if I were interviewing someone for a Python ETL role and they mentioned this project, I'd almost certainly ask how they handled duplicate records.

There are two different kinds of duplicates that ETL engineers deal with:

1. **Duplicates inside the incoming file** (our next sprint)
2. **Duplicates already in the database** (which we've already handled using PostgreSQL upserts)

Many junior developers confuse these two. By implementing both, you'll have a strong interview answer.

---

# Sprint 28: DuplicatePatientIdRule

## Goal

Reject duplicate patient IDs that appear in the same source file before loading.

For example:

| patient_id | name  |
| ---------- | ----- |
| P001       | Alice |
| P002       | John  |
| P001       | David |

Even though PostgreSQL upsert would overwrite the first `P001`, we don't want that.

We want both rows rejected because the source file itself is inconsistent.

---

# Step 1. Create the rule

Create:

```text
src/validate/rules/duplicate_patient.py
```

Add:

```python
import pandas as pd

from src.validate.rules.base import ValidationRule


class DuplicatePatientIdRule(ValidationRule):
    """Detect duplicate patient IDs within the incoming dataset."""

    @property
    def name(self) -> str:
        return "Duplicate patient ID"

    def check(
        self,
        dataframe: pd.DataFrame,
    ) -> pd.Series:
        return dataframe["patient_id"].duplicated(
            keep=False,
        )
```

---

## Why `keep=False`?

Pandas gives us three options.

### Example

| Row | Patient ID |
| --: | ---------- |
|   0 | P001       |
|   1 | P002       |
|   2 | P001       |

### `keep="first"`

```python
duplicated()
```

Result:

```text
False
False
True
```

Only the second occurrence is marked.

---

### `keep="last"`

```python
duplicated(keep="last")
```

Result:

```text
True
False
False
```

Only the first occurrence is marked.

---

### `keep=False`

```python
duplicated(keep=False)
```

Result:

```text
True
False
True
```

Both records are marked as invalid.

This is exactly what we want in ETL.

---

# Step 2. Register the rule

Open:

```text
src/validate/validator.py
```

Import:

```python
from src.validate.rules.duplicate_patient import DuplicatePatientIdRule
```

Then update your rules list:

```python
self.rules = [
    PatientIdRule(),
    DuplicatePatientIdRule(),
    GenderRule(),
    DateOfBirthRule(),
    PhoneNumberRule(),
]
```

I recommend putting it immediately after `PatientIdRule` because duplicate checking only makes sense if a patient ID exists.

---

# Step 3. Update the report test

Open:

```text
tests/test_validator.py
```

Modify the dataframe:

```python
"patient_id": [
    "P001",
    None,
    "P003",
    "P004",
    "P001",
],
```

Notice what happened:

Row 0

```text
P001
```

Row 4

```text
P001
```

Now the validator should reject both.

---

# Step 4. Update expectations

Since we introduced one duplicate pair:

```python
assert result.report["Duplicate patient ID"] == 2
```

Notice:

Not 1.

There are **two invalid rows**.

---

# Step 5. Update valid/invalid counts

Previously:

```python
assert len(result.valid_data) == 1
```

Now:

Row 0 is invalid.

Row 4 is invalid.

Only rows 1, 2 and 3 were already invalid.

That means:

```python
assert len(result.valid_data) == 0
assert len(result.invalid_data) == 5
```

Every row now violates at least one rule.

---

# Step 6. Update issue assertions

Because row 0 now has a duplicate:

```python
assert issues_by_row[0] == [
    "Duplicate patient ID",
]
```

Row 4 now has two problems:

- Duplicate patient ID
- Invalid phone number

So write:

```python
assert issues_by_row[4] == [
    "Duplicate patient ID",
    "Invalid phone number",
]
```

Notice something interesting.

Our validator naturally accumulates multiple issues for the same row without any changes to its core logic. That's the advantage of the `ValidationIssue` model we introduced earlier.

---

# Step 7. Test with a CSV

Use this sample:

```csv
Patient ID,Name,Gender,DOB,Phone,District
P001,Alice,Female,1999-01-15,0788123456,Gasabo
P002,John,Male,1999-02-20,250788123456,Kicukiro
P001,David,Male,1998-03-12,0788555666,Huye
P004,Eric,Female,1998-01-01,12345,Musanze
```

Expected outcome:

| Patient ID   | Status   | Reason               |
| ------------ | -------- | -------------------- |
| P001 (Alice) | Rejected | Duplicate patient ID |
| P002         | Loaded   | Valid                |
| P001 (David) | Rejected | Duplicate patient ID |
| P004         | Rejected | Invalid phone number |

Only one record reaches PostgreSQL.

---

# Step 8. Why this matters in production

Imagine a hospital exports today's patients:

```text
P1001
P1002
P1001
```

If you rely only on PostgreSQL upserts:

- The first `P1001` is inserted.
- The second `P1001` updates it.

You've silently lost one version of the data.

By rejecting duplicate IDs before loading, you force the source system owner to correct the file instead of masking a data quality issue.

---

## What comes next

After this sprint, the validation engine will cover many of the most common production checks:

- ✅ Missing patient ID
- ✅ Duplicate patient ID
- ✅ Invalid gender
- ✅ Invalid date of birth
- ✅ Invalid phone number
- ✅ Multiple validation issues per record
- ✅ Valid and rejected record separation
- ✅ Rejected record persistence
- ✅ Execution history tracking

The next major milestone will shift from **data validation** to **pipeline orchestration**, where we'll introduce configuration-driven pipelines, multiple source systems, scheduling with Airflow, and production monitoring. Those are the topics that align closely with the ETL responsibilities described in the job you're targeting.

</details>

<br/><hr/><br/>

<details>
    <summary><b>Sprint-29</b></summary>

Yes. We should continue with Sprint 29.

At this point, your validation layer is strong enough to stop adding individual validation rules for a moment. The next step should move the project toward orchestration and operational flexibility.

Sprint 29: Configuration-Driven Pipeline Orchestration

The goal is to stop hard-coding source-specific behavior inside `main.py` and make the pipeline driven by configuration.

Right now, you have this:

```python
pipeline.run(
    source=Path("data/raw/hospital_a/patients.csv"),
    source_system="hospital_a",
)
```

That works, but a production integration platform should support something closer to:

```text
Configuration
     ↓
Pipeline
     ↓
Source system
     ↓
Extractor
     ↓
Transformation
     ↓
Validation
     ↓
Loading
     ↓
Monitoring
```

This prepares us for the next stages:

```text
Sprint 29 → Configuration-driven orchestration
Sprint 30 → Multiple source systems
Sprint 31 → Airflow scheduling
Sprint 32 → Docker / production environment
Sprint 33 → Monitoring and operational improvements
Sprint 34 → Final documentation / portfolio polish
```

We will keep the commits small so you understand why every change exists.

## Sprint 29, Step 1: Create configuration structure

First, we need a central configuration describing each source system.

Create:

```text
config/
└── sources.yaml
```

Your project should now look roughly like:

```text
healthcare-data-integration-etl/
│
├── config/
│   └── sources.yaml
│
├── data/
│   └── raw/
│       ├── hospital_a/
│       └── hospital_b/
│
├── src/
│   ├── database/
│   ├── extract/
│   ├── load/
│   ├── logging/
│   ├── monitoring/
│   ├── pipeline/
│   ├── profiling/
│   ├── transform/
│   ├── utils/
│   └── validate/
│
├── tests/
├── main.py
├── requirements.txt
└── README.md
```

## Step 1.1: Install PyYAML

From your activated virtual environment:

```powershell
pip install PyYAML
```

Then update your dependency file:

```powershell
pip freeze > requirements.txt
```

Do not worry about the exact version manually. Your environment will record the installed version.

## Step 1.2: Create `config/sources.yaml`

Add:

```yaml
sources:
  hospital_a:
    type: csv
    path: data/raw/hospital_a/patients.csv

  hospital_b:
    type: xlsx
    path: data/raw/hospital_b/patients.xlsx
```

This is our first important architectural change.

Previously:

```python
source=Path("data/raw/hospital_a/patients.csv")
source_system="hospital_a"
```

The source details were inside application code.

Now:

```yaml
hospital_a:
  type: csv
  path: data/raw/hospital_a/patients.csv
```

The source details live in configuration.

This gives you a clean separation:

```text
Application code
        ↓
Configuration
        ↓
Source systems
```

That matters in an ETL environment because adding another source should require little or no modification to the pipeline itself.

## Step 1.3: Create a configuration loader

Create:

```text
src/config/
└── loader.py
```

Add:

```python
from pathlib import Path

import yaml


class SourceConfigLoader:
    """Loads ETL source configuration from YAML."""

    def __init__(self, config_path: Path):
        self.config_path = config_path

    def load(self) -> dict:
        with self.config_path.open("r", encoding="utf-8") as file:
            return yaml.safe_load(file)

    def get_source(self, source_system: str) -> dict:
        config = self.load()

        sources = config.get("sources", {})

        if source_system not in sources:
            raise ValueError(
                f"Unknown source system: {source_system}"
            )

        return sources[source_system]
```

Also create:

```text
src/config/__init__.py
```

It can remain empty.

## What this class does

When you write:

```python
loader = SourceConfigLoader(
    Path("config/sources.yaml")
)
```

and:

```python
source = loader.get_source("hospital_a")
```

you should receive:

```python
{
    "type": "csv",
    "path": "data/raw/hospital_a/patients.csv"
}
```

The important concept here is configuration-driven behavior.

Your pipeline no longer needs to know:

```text
Hospital A uses CSV
Hospital B uses Excel
Hospital C uses JSON
```

The configuration knows.

The pipeline only knows:

```text
Give me the configuration for this source system.
```

## Step 1.4: Test the configuration loader

Before touching `ETLPipeline`, create:

```text
tests/test_config_loader.py
```

Add:

```python
from pathlib import Path

from src.config.loader import SourceConfigLoader


def test_load_hospital_source():
    loader = SourceConfigLoader(
        Path("config/sources.yaml")
    )

    source = loader.get_source("hospital_a")

    assert source["type"] == "csv"
    assert source["path"] == "data/raw/hospital_a/patients.csv"
```

Run:

```powershell
pytest
```

You should now have:

```text
tests\test_cleaner.py
tests\test_standardizer.py
tests\test_validator.py
tests\test_config_loader.py
```

with all tests passing.

---

## What you should understand before we continue

You should be able to explain these concepts in an interview:

Question:

"Why did you introduce YAML configuration?"

Good answer:

> I wanted to separate source-specific configuration from the ETL application logic. The pipeline should not require code changes whenever a new source system or input location is introduced. Source systems are defined in YAML and loaded through a reusable configuration component.

Question:

"Why is this useful for ETL?"

Answer:

> ETL environments often integrate multiple systems with different file formats, paths, and configurations. Centralizing those settings makes the pipeline easier to maintain and extend.

Question:

"What problem existed before?"

Answer:

> The source path and source system were hard-coded in `main.py`. Configuration-driven execution removes that coupling.

Question:

"Why YAML?"

Answer:

> YAML provides a human-readable configuration format suitable for source definitions and pipeline settings. Python loads it into dictionaries, which the application can validate and consume.

One important point: we are deliberately not jumping straight into Airflow.

Airflow should orchestrate a pipeline that already has a clean configuration boundary. Building orchestration first would hide architectural problems instead of teaching you how to solve them.

So our progression is:

```text
Hard-coded source
       ↓
Configuration-driven source
       ↓
Multiple source systems
       ↓
Reusable pipeline execution
       ↓
Airflow DAG
       ↓
Scheduled ETL
       ↓
Monitoring
```

Complete Step 1 first and commit it. Then we will refactor `main.py` so it consumes `sources.yaml` instead of hard-coding `hospital_a`.

</details>

<br/><hr/><br/>

<details>
<summary><b>Progress</b></summary>

Yes. After reviewing the development history, I think we've built a solid foundation. However, I also see several important engineering areas we should address before declaring this project portfolio-ready.

My recommendation is that we pause adding new features for a moment and conduct a proper engineering review.

I want us to approach this from two perspectives:

1. **Senior Data Engineer:** Is the architecture reliable, maintainable, scalable, and suitable for real-world ETL workloads?
2. **Technical Recruiter:** Does the project demonstrate the practical skills expected from someone applying for a Python ETL / Data Integration Engineer position?

There is one important distinction: having a working ETL pipeline is different from having a production-oriented data integration platform.

Our next objective should be to bridge that gap.

# **1. What we've already accomplished**

Based on our previous development sessions, here's my assessment of the functionality we've implemented.

Strong foundation

| Component                              | Progress                                  |
| -------------------------------------- | ----------------------------------------- |
| CSV, Excel and JSON extraction         | Implemented                               |
| Modular extraction architecture        | Implemented                               |
| Source-specific column standardization | Implemented                               |
| Data cleaning and normalization        | Implemented                               |
| Dataset profiling                      | Implemented                               |
| Reusable validation engine             | Implemented                               |
| Missing patient ID validation          | Implemented                               |
| Duplicate patient ID validation        | Implemented                               |
| Gender validation                      | Implemented                               |
| Date of birth validation               | Implemented                               |
| Phone number validation                | Implemented                               |
| Multiple validation errors per record  | Implemented                               |
| Valid and rejected record separation   | Implemented                               |
| Rejected record persistence            | Implemented                               |
| PostgreSQL integration                 | Implemented                               |
| SQLAlchemy repositories                | Implemented                               |
| Idempotent loading using upserts       | Implemented                               |
| ETL execution history                  | Implemented                               |
| Pipeline execution timing              | Implemented                               |
| Logging and error handling             | Implemented                               |
| Automated unit tests                   | Started                                   |
| Database transaction management        | Implemented                               |
| Configuration-driven orchestration     | Planned, initial implementation discussed |

These are meaningful accomplishments.

In particular, separating extraction, transformation, validation, loading, and persistence into independent components demonstrates good software engineering practices.

You have also worked with concepts such as repository patterns, configuration management, idempotency, database transactions, and reusable validation rules.

Those are valuable interview topics.

# **2. Important engineering areas I think we've missed**

This is where I want us to pay particular attention.

Your target role involves integrating national health information systems into a centralized data warehouse, supporting interoperability, APIs, infrastructure reliability, and analytics.

Our current project demonstrates the ETL fundamentals, but several areas of the actual job description are not yet represented strongly enough.

Here are the gaps I would prioritize.

## **Gap 1: Incremental extraction and watermark management**

High priority

We've implemented database upserts, which address duplicate records during loading.

But there is another important concept: incremental extraction.

Consider a hospital system containing 500,000 patient records.

Every night, your pipeline extracts all 500,000 records, transforms them, validates them, and loads them again.

This wastes processing time and database resources.

A better approach is to extract only records modified since the previous successful execution.

For example:

```
Previous successful execution:
2026-12-03 23:00:00

Next execution:
2026-12-04 23:00:00

Extract records where:
updated_at > last_successful_extraction
```

We should introduce:

- Watermark management.
- Last successful extraction timestamps.
- Incremental extraction.
- Safe recovery after failed executions.
- Full-refresh extraction when necessary.

**Why recruiters will appreciate this:**

You will demonstrate an understanding of incremental data processing, not simply reading files and inserting records.

## **Gap 2: API-based data extraction**

High priority

Our current extraction architecture focuses primarily on files.

But the job description explicitly mentions integrating national health information systems and developing APIs and interfaces.

We should introduce a reusable REST API extractor.

For example:

```
Hospital A API ─────┐
Hospital B API ─────┤
CSV files ──────────┼──> ETL Pipeline
Excel files ────────┤
JSON files ─────────┘
```

The API extractor should support:

- HTTP requests using Python Requests.
- Authentication through API tokens.
- Pagination.
- Request timeouts.
- Retry mechanisms.
- Rate limiting.
- HTTP error handling.
- Incremental API extraction.

I would also introduce a mock hospital API using FastAPI.

This gives us an environment where we control both the API and the ETL consumer.

You will be able to demonstrate how one system exposes health records while another consumes and integrates them.

## **Gap 3: Data schema evolution and schema validation**

High priority

Consider this situation.

Hospital A initially sends:

```
{
  "patient_id": "P001",
  "full_name": "Alice Smith",
  "gender": "Female"
}
```

Three months later, the hospital changes its structure:

```
{
  "patient_identifier": "P001",
  "patient_name": "Alice Smith",
  "sex": "Female",
  "facility_code": "HOSP001"
}
```

Your pipeline might suddenly fail because the expected columns no longer exist.

Production integration systems must handle schema changes carefully.

We should introduce:

- Expected schema definitions.
- Required and optional columns.
- Data type validation.
- Unexpected column detection.
- Schema versioning.
- Schema compatibility checks.
- Clear failure reports when incoming structures change.

I would consider using Pandera for dataframe validation.

This complements our existing custom validation engine rather than replacing the business-specific rules we've implemented.

## **Gap 4: HL7 FHIR interoperability**

High priority for your target role

This is one of the most important missing components.

The job description explicitly mentions HL7 FHIR and ADX.

FHIR stands for Fast Healthcare Interoperability Resources.

It provides standardized structures for exchanging healthcare information between different systems.

For example, instead of every hospital having its own patient representation, we introduce a standardized FHIR Patient resource.

[C-CDA vs FHIR HL7 Data Standards - Tenasol](https://images.openai.com/static-rsc-4/ELR-EzUkkGy3YcOwxAnRHid5OJC_sEc9UXgCS3RE9eAwty0a-d2uElWlQ72Vx9OHH3O0GVaGx9HFwyHTWsAuU6d-uZB9GT41Zu-glDMxIpUtuRwactgXBZSsu8eKRP6TTwCxn9sLCiUQOO0DpwOWs1839DitIAuqcUSes61g9vE?purpose=inline)

[FHIR Facade Architecture for Legacy Systems](https://images.openai.com/static-rsc-4/mvr0XxN3fY5ZZAAFTdoAXiQIgnoQbLoSM5BPXLcid38ycYD45VqKB51EOkicNw19iiYX_xNfe3tG9KbSsx9yT344F0ili5WIuBGheE59Ub9pM9Bq984ND1sTbSBB0PyqLH9IdBDjnG4jSOrx7q6MPGx42-lC4AZYjFhbDIoWCDA?purpose=inline)

[What is FHIR? A Beginner's Guide - Medblocks Blog](https://images.openai.com/static-rsc-4/ZpJL3khDRYl1lD42HiMefGQnduSy0HXHmf4HuCFoWXpd0iMZRzfQDYFsKphe-bU-d8aJFGWmTU_TVjL-9g2PsLhkdtw5oIYhOBZwziFXk6U5viewkIbKR26OpeQYO9Bl-LA4ao4Gz9tdbemJfAqF-Pr-RgcnsNEI9w9cW1eePAM?purpose=inline)

10

We should introduce a dedicated interoperability module:

```
src/
└── interoperability/
    ├── fhir/
    │   ├── patient.py
    │   ├── observation.py
    │   └── encounter.py
    │
    ├── mappers/
    │   ├── patient_mapper.py
    │   └── observation_mapper.py
    │
    └── validators/
        └── fhir_validator.py
```

Our first implementation should convert standardized internal patient records into FHIR Patient resources.

For example:

```
Hospital CSV
     |
     v
Extraction
     |
     v
Standardization
     |
     v
Validation
     |
     v
FHIR Mapping
     |
     v
FHIR Patient Resource
     |
     v
FHIR API
```

We should also explore ADX (Aggregate Data Exchange), especially when we reach reporting and aggregate health statistics.

Important: we should implement the standards correctly rather than simply creating JSON objects that resemble FHIR.

Useful reference: [HL7 FHIR Documentation](https://hl7.org/fhir/?utm_source=chatgpt.com).

## **Gap 5: Database warehouse design**

Our current PostgreSQL implementation provides a centralized destination for integrated patient records.

But a data warehouse has additional design considerations.

We should distinguish between:

- Raw data: Original records received from source systems.
- Staging data: Extracted and standardized records.
- Core data: Validated and harmonized records.
- Analytics data: Reporting-oriented datasets.

I recommend introducing a layered architecture:

**Source systems**

Hospital APIs, CSV, Excel, JSON

**Raw layer**

Original source records

**Staging layer**

Standardization and harmonization

**Core warehouse**

Validated and deduplicated records

**Analytics layer**

Reporting, aggregated datasets and dashboards

We should also introduce basic dimensional modelling.

For example:

- Patient dimension.
- Facility dimension.
- Date dimension.
- Encounter fact table.

This would demonstrate that you understand the difference between an operational database and an analytical warehouse.

## **Gap 6: Pipeline observability and monitoring**

We've implemented execution timing and logging.

That's a good beginning.

But production pipelines need more visibility.

I would introduce:

| Metric              | Purpose                        |
| ------------------- | ------------------------------ |
| Records extracted   | Measures incoming volume       |
| Records transformed | Measures processing volume     |
| Records accepted    | Tracks valid records           |
| Records rejected    | Tracks data quality            |
| Records inserted    | Tracks new database records    |
| Records updated     | Tracks existing records        |
| Processing duration | Measures performance           |
| Failure count       | Tracks operational reliability |
| Last successful run | Tracks pipeline health         |

We should eventually expose these metrics through a monitoring endpoint.

For example:

```
GET /api/v1/etl/health

GET /api/v1/etl/runs

GET /api/v1/etl/metrics
```

We can introduce Prometheus and Grafana later.

[Apache Airflow monitoring made easy | Grafana Labs](https://images.openai.com/static-rsc-4/FrEqddjcc5kUnKW8YMwfjl1JIvBgZZZUnsEMr2r_bVI9THl4upsEd_C2mofgxe3fZYfo23YPQ7791jFmaoxi187YWoJJ5kgUs5sNOZ0ueirq5cBla6cxdXURByeCcIS4AGlIF-S9YrjVNn1GHNw3qU5BOSe_WAXOsRsw-c_Yirw?purpose=inline)

[Платформа управления качеством данных на Open Source / Хабр](https://images.openai.com/static-rsc-4/oVjWgyWoOv0Ni1tu-UuLHa2eJI25JiUnZHhox-5QZXc4y4FHFLQlEqC_VmVrgXycsiGcZl7QUDjqhRl0O6Ezfi5YCLPaDFZ2Z7ORV_qBa-d9-kGW9g3EYqZV3KyEX0K3xLhHin9NT8_mmImCFsqMz94o34J1bVQEQNCjO3p88aI?purpose=inline)

[View ETL Flow Statistics - WSO2 API Manager Documentation 4.3.0](https://images.openai.com/static-rsc-4/lF8mbfNZJ2x2C9SSZK_C1TXWO7GBlOjPyZyY60HCm3oT9WeuOFUfOmXRQKNKU7-0rX_u_nSBizKsNWzcJxsbudHqxr82tpTsaH6k7NDNxhUMwbDqzOBPIZ4lA9dDbcS_0DGAHwJ8Pgao40ppIBQoQbKRJqchR0GQo2UCDguAHXI?purpose=inline)

11

This will give you something tangible to demonstrate during technical interviews.

## **Gap 7: Automated integration testing and CI/CD**

Our existing pytest tests are a good starting point.

But we should expand beyond individual unit tests.

I recommend three testing levels:

1. Unit tests: Test individual extractors, transformers, validators, and repositories.
2. Integration tests: Test actual interactions with PostgreSQL and API endpoints.
3. End-to-end tests: Execute the complete ETL workflow using realistic sample datasets.

We should also introduce GitHub Actions.

Every push should automatically:

- Install dependencies.
- Run automated tests.
- Check code quality.
- Report failures.

Useful additions:

- `pytest`
- `pytest-cov`
- `ruff`
- GitHub Actions
- Docker-based PostgreSQL test environment

A recruiter looking at your GitHub repository should see evidence that your code is tested, not simply that the application runs on your laptop.

## **Gap 8: Security and healthcare data governance**

This deserves special attention because our project handles simulated patient information.

We should demonstrate:

- Environment-based configuration.
- Secure database credentials.
- API authentication.
- Role-based access control where appropriate.
- Audit logging.
- Sensitive-data masking.
- Avoiding patient information in application logs.
- Database backup and recovery procedures.

For example, instead of logging:

```
Patient Alice Smith, phone 0788123456 failed validation.
```

We should log:

```
Record P001 failed validation:
Invalid phone number.
```

For a production healthcare environment, even patient identifiers require careful handling.

We should use synthetic data throughout the portfolio project.

# **3. Infrastructure and deployment improvements**

There are three additional areas I don't want us to overlook.

| Area    | What we should implement                                 |
| ------- | -------------------------------------------------------- |
| Docker  | Containerize the ETL application and PostgreSQL          |
| Linux   | Run and troubleshoot the pipeline in a Linux environment |
| Airflow | Schedule, monitor, retry, and backfill ETL executions    |

Airflow deserves its own sprint.

[Apache Airflow® Quickstart | Astronomer Documentation](https://images.openai.com/static-rsc-4/hm9R1hglsh6czTEnl3um2mmbRBC3DD-uT1WW8K8mEImvI1_okmCyTMz7BnqAOFcUELXXFsKENrImCoZ0ZG72RV3nbbLpH20skgb9IUH5hoJaeIeKDxtLmfvzt017EnHVJhzE-tCdxdf33fknhPiZsBaM28oN0DiaMiau_a4iCd0?purpose=inline)

[astronomer.io](https://www.astronomer.io/docs/learn/2.x/airflow-quickstart/?utm_source=chatgpt.com)

I want you to understand:

- DAGs and tasks.
- Task dependencies.
- Scheduling.
- Retries.
- Backfilling.
- Failure handling.
- Connections and secrets.
- Monitoring task execution.

This directly supports the infrastructure and operational reliability responsibilities in the job description.

# **4. One issue in our existing implementation worth revisiting**

Before introducing additional functionality, I want us to revisit a few architectural details.

These are potential weaknesses identified from the code you previously shared, not claims that your current repository still has these problems.

| Area                      | What I want us to verify                                                                       |
| ------------------------- | ---------------------------------------------------------------------------------------------- |
| Failed execution tracking | Does the failed ETL run get committed after transaction rollback?                              |
| Transaction boundaries    | Do patient loading, rejected records and execution history behave consistently?                |
| Rejected records          | Are individual rejection reasons and original source values preserved?                         |
| Idempotency               | Do repeated executions produce correct inserted, updated and rejected counts?                  |
| Duplicate detection       | Does duplicate detection distinguish duplicates within a batch from existing database records? |
| Validation                | Do tests cover multiple errors on the same record and missing columns?                         |
| Performance               | Does the pipeline handle larger datasets without excessive memory consumption?                 |
| Configuration             | Are missing, malformed and unsupported source configurations handled clearly?                  |

One particularly important issue is your previous exception-handling implementation.

You had:

```
except Exception as error:    context.session.rollback()    self._save_pipeline_run(        context=context,        source=source,        source_system=source_system,        status="FAILED",        error_message=str(error),    )    raise
```

I want us to verify that the failed execution record gets committed separately after rollback. Otherwise, you risk losing the very execution history intended to document the failure.

This is an excellent example of a small implementation detail with significant production implications.

# **5. My recommended development roadmap**

I wouldn't implement everything simultaneously. We should build on the architecture we've already developed.

Here is the roadmap I recommend.

## **Healthcare Data Integration Platform**

Recommended remaining development roadmap

1. **Sprint 29: Configuration-driven orchestration**

   Complete YAML configuration, configuration validation and dynamic pipeline execution.

2. **Sprint 30: Multiple source systems**

   Integrate Hospital A, Hospital B and Hospital C using different schemas and formats.

3. **Sprint 31: REST API integration**

   Build reusable API extraction, pagination, authentication and retries using Requests and FastAPI.

4. **Sprint 32: Incremental ETL**

   Implement watermarks, change detection and recovery after failed executions.

5. **Sprint 33: Schema management**

   Introduce schema validation, schema evolution and compatibility checks.

6. **Sprint 34: Healthcare interoperability**

   Implement HL7 FHIR Patient resources, mapping and validation. Introduce ADX concepts.

7. **Sprint 35: Warehouse architecture**

   Introduce raw, staging, core and analytics layers, plus dimensional modelling.

8. **Sprint 36: Airflow orchestration**

   Implement DAGs, scheduling, retries, backfills and execution monitoring.

9. **Sprint 37: Observability**

   Introduce pipeline metrics, monitoring endpoints, Prometheus and Grafana.

10. **Sprint 38: Docker and Linux deployment**

    Containerize the application, configure environments and introduce operational procedures.

11. **Sprint 39: Security and governance**

    Improve authentication, secret management, auditability and data protection.

12. **Sprint 40: Automated testing and CI/CD**

    Integration tests, end-to-end tests, coverage and GitHub Actions.

13. **Sprint 41: Performance optimization**

    Batch processing, database indexing, query optimization and larger dataset benchmarks.

14. **Sprint 42: Final engineering review**

    Documentation, architecture diagrams, deployment instructions, demonstration and portfolio presentation.

# **6. What would make this project stand out to recruiters?**

I want you to finish with tangible evidence of your engineering capabilities.

Here are five deliverables I would prioritize.

[A Complete CI/CD Solution for Software Development | GitHub · GitHub](https://images.openai.com/static-rsc-4/KGIojn3D0fGGZRC-_aMa7BDpY9K084iS9pN8T1amvg5RewkNsqvh5y4v4oJmzZMhce4k2ro6VB_D7RSdNB5OLDrn-_hxA-0qsj044XmdV6Pno-PJ8xv9go8ybZ5eMYG3LysFlaFkb9jBAsqhIEjTPbFnBjtJ3M3mVeMjUEek0vc?purpose=inline)

**1. Professional GitHub repository**

- Comprehensive README.
- Architecture diagrams.
- Meaningful commit history.
- Automated tests and CI badges.

[Group API requests with Postman Collections | Postman Docs](https://images.openai.com/static-rsc-4/nmO3H89EnbC_Lyd2bKl35EDkg_LU94FdWaScLg9LOSR6FMJ4DoahcDN9KfPtItrSztHtx1_FDA-fXr8qntLEGRe4yG6mCmaKNKAgi-wPWsrKHDrIue0DMdp1K9Aq9wsj8sA46-lf3c3B7bvgVCcHa-H5d_IhfewTyu5wu9DLgMo?purpose=inline)

**2. Working API demonstration**

Show a mock hospital API exchanging data with your integration platform.

[Understand Apache Airflow Like Never Before | by Darshil Parmar | DataVidhya | Medium](https://images.openai.com/static-rsc-4/qWGV_h3OtnzVIQ9Y7ZjMcitv7PAlsVqXe2AxHjvKhaXcKAmaP7NjjUupTK4TZj0V8jSecUpcwc7Fa8wQpUjrpqHC5555zyKLwfpsZVArXmZfTcw9dUM2hl8PzY3z7tu-P1iQUQNcGsEaQc02gJZ94QKTBHmd9WcCIUqP_ccu0mE?purpose=inline)

**3. Orchestration demonstration**

Show scheduled workflows, successful runs, failed tasks and retries.

[Observing HighByte Intelligence Hub with OpenTelemetry](https://images.openai.com/static-rsc-4/i0q30AFjxOb3F1r6iukHKP2JJ_EIRlKIoWDM9SDafLVdJjpPplYi9o0cOg2AP-PAcUYI0IdccvcOSm6bGyTCKpYcE3FrCBAoubxid1dY3ACmRmWSC9cWWl_Pyi4tcFhuaik6ymBjM5urWnhSqh0Mmf35ALGPDxCqiOqnrIp0abg?purpose=inline)

**4. Monitoring dashboard**

Display extraction volumes, rejected records, execution duration and pipeline health.

[HealFHIR](https://images.openai.com/static-rsc-4/OEtaaimgUwJjHZQ5w8mBxQO4rV0VhfXBfPPEHRh-aC6tC5ryuFlfzqnD12rYaQK4_ltMnInlBD1-iQ-6Eg2nIdOzVh-0ucLZ5ZT85FFzkaJHnsTC1zfp_xzVNqlU_0cDK7nF3JEWAvG7OgE5h4hYIlEX_xZBIK-etUo__gAbfWI?purpose=inline)

**5. Healthcare interoperability demonstration**

Demonstrate how records from different hospital systems map into standardized FHIR resources.

# **7. My final recommendation**

I want to emphasize something.

Don't turn this into a project where we keep adding technologies simply to make the README look impressive.

Every technology we introduce should solve a real engineering problem.

For example:

- Airflow should solve workflow orchestration.
- FHIR should solve healthcare interoperability.
- PostgreSQL should provide reliable structured storage.
- FastAPI should expose integration interfaces.
- Docker should provide reproducible deployment.
- Prometheus should provide operational visibility.

You should be able to explain the design decisions, demonstrate the implementation and discuss the trade-offs during an interview.

That is what will distinguish your project.

# **8. Before restarting development**

Since we've been away from the project for a while, I suggest we first establish the exact state of your repository.

I don't want to give you new instructions based on outdated code or accidentally ask you to recreate something we've already implemented.

Please run these commands from your project root:

**1. Display your project structure**

```
tree /F /A
```

**2. Check your Git status**

```
git status
```

**3. Check your recent commit history**

```
git log -10 --oneline
```

**4. Run your existing tests**

```
pytest -v
```

**5. Check your installed dependencies**

```
pip list
```

Share the outputs with me. You don't need to share your `.env` file or any credentials.

With these details, we'll conduct a proper codebase audit.

My proposed immediate priorities are:

1. Verify and fix any existing architectural weaknesses.
2. Complete Sprint 29, configuration-driven orchestration.
3. Continue with API integration and incremental extraction.
4. Introduce healthcare interoperability and FHIR.
5. Build the orchestration, monitoring and deployment components.

I also want to preserve our original learning approach: every sprint will include the architectural reasoning, exact file paths, complete code changes, testing instructions, interview questions and a meaningful Git commit.

**The goal is to finish with a project you can confidently walk a senior data engineer through, from source extraction to warehouse loading, interoperability, orchestration and production monitoring.**

---

<details>
<summary><b>Next<b/></summary>

Your project has reached a solid foundation. The latest commit also confirms an important milestone: configuration-driven source loading.

I reviewed the structure, Git history, test results and dependencies. Here is my assessment.

## 1. Current project assessment

(Good foundation) Your repository has a clean working tree, five passing tests and a modular structure.

| Area                        | Current evidence                          | Assessment        |
| --------------------------- | ----------------------------------------- | ----------------- |
| Extraction                  | CSV, Excel and JSON extractors            | Implemented       |
| Transformation              | Standardizer and cleaners                 | Implemented       |
| Data validation             | Rule-based validation and detailed issues | Implemented       |
| Source configuration        | YAML configuration and config loader      | Started           |
| Database                    | Database, models and repository modules   | Present           |
| Pipeline                    | Separate pipeline and context modules     | Present           |
| Monitoring                  | Logging, timing and run tracking modules  | Present           |
| Testing                     | Five passing tests                        | Needs expansion   |
| Documentation               | Comprehensive README                      | Present           |
| Deployment                  | No Docker files visible                   | Not yet evidenced |
| Orchestration               | No Airflow files visible                  | Not yet evidenced |
| API integration             | No API integration modules visible        | Not yet evidenced |
| Healthcare interoperability | No FHIR or ADX modules visible            | Not yet evidenced |

One important distinction: a file or folder proves that a component exists, but not that the feature works end to end. We should inspect the implementation before marking every area complete.

## 2. What deserves attention next

I would prioritize these areas:

1. Complete configuration-driven orchestration. Your YAML configuration should control which sources run, their formats, file paths and source-specific mappings.
2. Add integration tests. Five passing tests are a good start, but we need tests for the complete pipeline, database operations, rejected records, upserts and rollback behaviour.
3. Improve operational reliability. Verify failed-run persistence, transaction boundaries, retry handling and recovery after interrupted runs.
4. Support API-based data extraction. Real healthcare integration often involves external systems rather than files alone.
5. Add incremental processing. Avoid reprocessing every record during each run.
6. Introduce healthcare interoperability. Work towards mapping patient records to HL7 FHIR resources and understanding DHIS2 aggregate data exchange concepts.
7. Add deployment and orchestration. Docker, Linux operations and eventually Airflow will make the project more representative of production environments.
8. Strengthen security. Protect patient information, manage secrets safely and prevent sensitive data from appearing in logs.

I would not add all these technologies immediately. We should build and test each capability in sequence.

## 3. Recommended feature branch

Since your `main` branch is clean and synchronized with `origin/main`, create a new branch for the next development phase.

My recommendation:

Recommended branch (Recommended)

`feat/config-driven-pipeline-orchestration`

[Copy branch name]

This follows your existing Git naming convention and builds on your latest commit, `feat(config): add configuration-driven source loading`.

Run these commands from your project root:

```
git switch main
git pull origin main
git switch -c feat/config-driven-pipeline-orchestration
git branch
```

Your next changes will stay isolated from `main`.

As you complete each feature, commit your changes with meaningful messages. Once we test the branch and confirm everything works, we will merge it into `main`.

## 4. One thing I noticed in your project structure

You have two configuration directories:

```
config/
    sources.yaml

src/
    config/
        loader.py
        settings.py
```

This separation might be intentional. The root `config/` directory stores configuration files, while `src/config/` contains Python code for loading and managing those configurations.

I want to verify how these components interact before we extend the architecture.

Also, your `.env` file exists. Ensure `.env` is included in `.gitignore`, and never commit database credentials or other secrets.

## 5. Our next development step

Before writing new code, I want to inspect your existing configuration implementation.

Please share these six files:

```
main.py
config/sources.yaml
src/config/loader.py
src/config/settings.py
src/pipeline/etl_pipeline.py
tests/test_config_loader.py
```

You can paste them here, or upload them together.

I will review them and establish:

- What configuration-driven functionality already works.
- Whether the pipeline dynamically processes multiple hospital sources.
- Whether source-specific mappings and extraction formats work correctly.
- What architectural improvements are necessary.
- What we should implement next, without duplicating existing work.

Our immediate goal is to turn your current configuration-driven source loading into a reliable, fully tested orchestration system.

---

<details>
<summary>Next</summary>

I have reviewed all six files. Your latest implementation gives us a clear picture of the next step.

Your configuration loader currently reads source settings, but your ETL pipeline does not use those settings yet. The entry point still selects `hospital_a` manually and passes a hard-coded CSV path.

This is the main gap we should address in the next sprint.

## **1. Code review findings**

### **What is already working**

- YAML configuration defines hospital sources.
- `SourceConfigLoader` reads configuration and checks whether a source exists.
- `ExtractorFactory` selects an extractor based on the file path.
- Your pipeline separates extraction, profiling, transformation, validation and loading.
- Rejected records retain their validation reasons.
- Database operations share one SQLAlchemy session.
- Your settings module centralizes database environment variables.

### **What needs attention**

| Finding                                         | Why it matters                                                                                              |
| ----------------------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| Pipeline ignores `sources.yaml`                 | Configuration does not control execution yet                                                                |
| `main.py` hard-codes hospital A                 | You cannot run all configured sources dynamically                                                           |
| `SourceConfigLoader` lacks schema validation    | Invalid YAML configuration might fail later during execution                                                |
| `hospital_c` is absent from YAML                | Your JSON extractor exists, but this source is not configured                                               |
| Failed ETL runs are not explicitly committed    | The rollback removes the failed transaction, including its audit record unless you commit a new transaction |
| Pipeline logs loaded rows but not rejected rows | Operational reporting is incomplete                                                                         |
| Only five tests exist                           | Database and end-to-end behaviour need stronger coverage                                                    |

There is also a subtle issue with the failed-run logic.

Your exception handler calls `rollback()`, then saves a failed run. The `with SessionLocal()` context closes the session, but your code does not explicitly commit the new failed-run record. We should fix and test this before relying on the audit history.

## **2. Proposed Sprint 29 scope**

Branch: `feat/config-driven-pipeline-orchestration`

I recommend we finish this feature before introducing Airflow or API integrations.

Our target architecture:

**config/sources.yaml**

Defines configured hospital sources

**SourceConfigLoader**

Loads and validates source configuration

**ETL Orchestrator**

Selects and processes configured sources

**Hospital A**

CSV

**Hospital B**

Excel

**Hospital C**

JSON

**Existing ETL Pipeline**

Extract → Profile → Transform → Validate → Load

### **Sprint 29 deliverables**

1. Validate YAML configuration before execution.
2. Add all three hospital sources to the configuration.
3. Process configured sources without hard-coded paths in `main.py`.
4. Allow one source failure without automatically stopping the remaining sources.
5. Record execution status and counts for each source.
6. Add automated tests for configuration and orchestration.
7. Fix failed-run audit persistence.

## **3. Before changing code, inspect three more files**

There is one architectural dependency I want to verify first.

Your `DataStandardizer` needs to know how each hospital names its columns. Otherwise, the orchestrator might successfully read all three files but fail during transformation.

Please share:

```
src/transform/mappings.py
src/transform/standardizer.py
src/extract/factory.py
```

These will help me determine:

- Whether hospital A and B already have column mappings.
- Whether hospital C needs a new mapping.
- Whether extractor selection uses file extensions or configured types.
- How to pass source-specific configuration through the pipeline cleanly.

## **4. Git workflow**

If you have not created the feature branch yet, run:

```
git switch main
git pull origin main
git switch -c feat/config-driven-pipeline-orchestration
```

We will make small commits as we complete each part of Sprint 29.

Our first implementation will strengthen `SourceConfigLoader`, followed by its tests. Then we will connect the configuration to the pipeline.

This sequence avoids introducing orchestration code before we understand the source-specific transformation requirements.

</details>

</details>

</details>

<br/><hr/><br/>

<details>
<summary><b>Sprint-29...</b></summary>

These three files confirm that your project already supports source-specific column mappings for all three hospitals. You do not need to redesign the standardization layer.

There is one important architectural improvement to make before orchestration: your YAML configuration should become the single source of truth for each hospital's extraction settings and file location.

Currently, the extractor factory selects formats from file extensions, while the YAML contains a `type` field. We should use that configured type and verify it matches the file extension. This prevents configuration errors from silently selecting the wrong extractor.

## **1. Updated architecture assessment**

| Component            | Current state                | Next improvement                 |
| -------------------- | ---------------------------- | -------------------------------- |
| Hospital A mapping   | Implemented                  | Retain                           |
| Hospital B mapping   | Implemented                  | Retain                           |
| Hospital C mapping   | Implemented                  | Retain                           |
| CSV extraction       | Implemented                  | Connect to configuration         |
| Excel extraction     | Implemented                  | Connect to configuration         |
| JSON extraction      | Implemented                  | Add Hospital C configuration     |
| Source configuration | Partially implemented        | Add validation and orchestration |
| Standardizer         | Uses source-specific mapping | Handle unknown sources clearly   |

One more issue: `DataStandardizer` currently accesses `COLUMN_MAPPINGS[source_system]` directly. An unknown source raises a `KeyError`. We should eventually return a clear, descriptive error instead.

## **2. Sprint 29 implementation plan**

We will work in this order:

1. Add Hospital C to `sources.yaml`.
2. Strengthen `SourceConfigLoader` with configuration validation.
3. Add tests for valid and invalid configurations.
4. Update `ETLPipeline` to accept a configured source type.
5. Create an orchestrator to process one or all configured sources.
6. Update `main.py` to use the orchestrator.
7. Test the full workflow and fix failed-run audit persistence.

We will keep each change small and test it before moving on.

## **Step 1. Complete and validate the source configuration**

We will first make the YAML configuration complete and strengthen its loader.

### **1.1 Update&#x20;**`config/sources.yaml`

Replace the current contents with:

```
sources:
  hospital_a:
    type: csv
    path: data/raw/hospital_a/patients.csv

  hospital_b:
    type: xlsx
    path: data/raw/hospital_b/patients.xlsx

  hospital_c:
    type: json
    path: data/raw/hospital_c/patients.json
```

Now all three hospitals have configured extraction formats and file paths.

### **1.2 Improve&#x20;**`src/config/loader.py`

Your existing loader checks whether a source exists. It does not validate the overall configuration or check whether the configured format matches the file extension.

Replace the entire file with:

```
from pathlib import Pathimport yamlclass SourceConfigLoader:    """Loads and validates ETL source configuration from YAML."""    SUPPORTED_FORMATS = {        "csv": {".csv"},        "xlsx": {".xlsx", ".xls"},        "json": {".json"},    }    def __init__(self, config_path: Path):        self.config_path = Path(config_path)    def load(self) -> dict:        """Load and validate all configured sources."""        try:            with self.config_path.open(                "r",                encoding="utf-8",            ) as file:                config = yaml.safe_load(file)        except yaml.YAMLError as error:            raise ValueError(                f"Invalid YAML configuration: {error}"            ) from error        if not isinstance(config, dict):            raise ValueError(                "Configuration must contain a YAML mapping."
```

### **1.3 Understand what changed**

We introduced a few important checks.

| Check                   | Example                                    |
| ----------------------- | ------------------------------------------ |
| Configuration structure | `sources` must be a mapping                |
| Empty configuration     | At least one source must exist             |
| Source definition       | Every source must have a mapping           |
| Source type             | Only CSV, XLSX and JSON are supported      |
| File path               | Every source needs a non-empty path        |
| Format consistency      | A JSON source must point to a `.json` file |

Notice that we do not check whether the physical file exists yet. That check belongs in the extraction stage, where we can report a source-specific extraction error.

### **1.4 Expand&#x20;**`tests/test_config_loader.py`

Replace the existing test file with:

```
from pathlib import Pathimport pytestfrom src.config.loader import SourceConfigLoaderdef test_load_hospital_source():    loader = SourceConfigLoader(        Path("config/sources.yaml")    )    source = loader.get_source("hospital_a")    assert source["type"] == "csv"    assert source["path"] == "data/raw/hospital_a/patients.csv"def test_load_all_configured_sources():    loader = SourceConfigLoader(        Path("config/sources.yaml")    )    config = loader.load()    assert set(config["sources"]) == {        "hospital_a",        "hospital_b",        "hospital_c",    }def test_reject_unknown_source():    loader = SourceConfigLoader(        Path("config/sources.yaml")
```

## **2. Run the tests**

From your project root:

```
pytest -v tests/test_config_loader.py
```

Expected result:

6 tests expected to pass

Then run the entire test suite:

```
pytest -v
```

The complete suite should now contain 10 tests, assuming your original five tests still pass.

## **3. Commit the changes**

After the tests pass:

```
git status
git add config/sources.yaml src/config/loader.py tests/test_config_loader.py
git commit -m "feat(config): validate configured ETL sources"
```

Verify your commit:

```
git log -3 --oneline
```

## **4. What comes next?**

Our next task is to connect the configuration to `ETLPipeline`.

Currently, `_extract()` uses the file extension to select an extractor. We will change the pipeline to accept the configured source type and path, then introduce an orchestrator that processes all configured hospitals.

For now, complete Step 1 and share the output of:

```
pytest -v
git status
git log -3 --oneline
```

We will only proceed after confirming the configuration tests pass.

---

<details>
<summary>Follow-up</summary>

Excellent. Sprint 29, Step 1 is complete.

10/10 tests passing

Your results confirm three things:

- All six configuration loader tests pass.
- Your original five tests still pass.
- Your feature branch is clean, and the configuration validation commit is recorded.

Your latest commit is:

```
7a42c70 feat(config): validate configured ETL sources
```

We should now connect the configuration to the actual ETL execution.

## **Step 2. Make extraction configuration-driven**

Currently, your `ETLPipeline` receives a file path and uses its extension to select an extractor.

We want the pipeline to receive the configured source details instead.

Before changing the pipeline, I want to inspect two files to avoid breaking existing extractor behaviour.

Please share:

1. `src/extract/csv_extractor.py`
2. `src/extract/excel_extractor.py`
3. `src/extract/json_extractor.py`

I will then guide you through updating `ExtractorFactory` and `ETLPipeline` so each hospital uses its YAML configuration.

Our target execution will look like this:

```
main.py
   |
   v
SourceConfigLoader
   |
   v
ETL Orchestrator
   |
   +---- Hospital A --> CSV Extractor
   |
   +---- Hospital B --> Excel Extractor
   |
   +---- Hospital C --> JSON Extractor
                         |
                         v
                    ETL Pipeline
                         |
                         v
                 PostgreSQL Database
```

One source should be processed independently of the others. If Hospital B fails, the orchestrator should record the failure and continue processing Hospital C.

We will implement and test that behaviour after confirming your extractor interfaces.

<details>
<summary>Then</summary>

Your extractors have a consistent interface. All three implement `extract(source: Path)` and return a Pandas DataFrame. This is good. We should preserve that interface.

I noticed two issues worth addressing before orchestration:

1. `JSONExtractor` assumes every JSON file contains `patient_id` and `phone`. This couples extraction to Hospital C's schema. Extraction should read the source data without assuming which hospital supplied it.
2. `ExtractorFactory` currently selects an extractor from the file extension. We want the YAML `type` to determine the extractor, with the extension checked against the configured type.

We will keep extraction separate from standardization. The extractor reads source data. The standardizer converts source-specific column names into the common schema.

## **Step 2A. Make JSON extraction source-independent**

Open `src/extract/json_extractor.py`.

Replace its contents with:

```
import jsonfrom pathlib import Pathimport pandas as pdfrom src.extract.base import BaseExtractorclass JSONExtractor(BaseExtractor):    """Extract data from JSON files."""    def extract(self, source: Path) -> pd.DataFrame:        with Path(source).open("r", encoding="utf-8") as file:            data = json.load(file)        if not isinstance(data, (list, dict)):            raise ValueError(                "JSON source must contain a list or dictionary."            )        return pd.DataFrame(data)
```

### **Why remove the identifier conversions?**

Your previous implementation contained:

```
dataframe["patient_id"] = dataframe["patient_id"].astype("string")dataframe["phone"] = dataframe["phone"].astype("string")
```

Those columns belong to Hospital C's current schema. The extractor should not depend on them.

Your transformation and standardization layers should handle source-specific requirements.

One important data-quality rule: JSON patient identifiers and phone numbers should be represented as strings in the source file. For example:

```
[
  {
    "patient_id": "00125",
    "phone": "0788123456"
  }
]
```

This preserves leading zeros.

## **Step 2B. Add JSON extractor tests**

Create a new file:

`tests/test_json_extractor.py`

Add:

```
        encoding="utf-8",    )    extractor = JSONExtractor()    dataframe = extractor.extract(source)    assert len(dataframe) == 1    assert dataframe.loc[0, "patient_id"] == "00125"    assert dataframe.loc[0, "phone"] == "0788123456"def test_extract_json_without_patient_specific_columns(tmp_path):    source = tmp_path / "facilities.json"    records = [        {            "facility_name": "Hospital A",            "district": "Gasabo",        }    ]    source.write_text(        json.dumps(records),        encoding="utf-8",    )    extractor = JSONExtractor()    dataframe = extractor.extract(source)    assert len(dataframe) == 1    assert "facility_name" in dataframe.columns    assert "district" in dataframe.columnsdef test_reject_invalid_json_structure(tmp_path):    source = tmp_path / "patients.json"    source.write_text(        json.dumps("invalid records"),        encoding="utf-8",    )    extractor = JSONExtractor()    import pytest    with pytest.raises(ValueError, match="list or dictionary"):        extractor.extract(source)
```

## **Step 2C. Run the tests**

```
pytest -v tests/test_json_extractor.py
```

Expected: 3 passing tests.

Then run:

```
pytest -v
```

Expected: 13 passing tests.

## **Step 2D. Commit**

After all tests pass:

```
git add src/extract/json_extractor.py tests/test_json_extractor.py

git commit -m "refactor(extract): decouple JSON extraction from source schema"
```

## **What comes next**

We will update `ExtractorFactory` to accept the configured source type:

```
ExtractorFactory.create(source_type)
```

Then we will update `ETLPipeline` to receive both the configured file path and type.

We will not modify the orchestrator yet. First, we need reliable configuration-driven extraction.

Share your test results and latest commit after completing this step.

<details>
<summary>Then</summary>
Excellent. Step 2A is complete.

13/13 tests passing

Your latest commit confirms the JSON extractor no longer depends on Hospital C's column names.

```
1a6332c refactor(extract): decouple JSON extraction from source schema
```

Your feature branch is clean. We can now connect the configured source type to the extraction layer.

## **Step 2B. Update the extractor factory**

Currently, `ExtractorFactory.create()` accepts a file path and determines the extractor from its extension.

We want the YAML configuration to determine the extractor. The factory will also verify that the configured type matches the file extension.

This gives us two safeguards:

- The configuration explicitly determines the extraction format.
- A mismatch fails early with a clear error.

### **1. Replace&#x20;**`src/extract/factory.py`

Replace the entire file with:

```
from src.extract.csv_extractor import CSVExtractorfrom src.extract.excel_extractor import ExcelExtractorfrom src.extract.json_extractor import JSONExtractorclass ExtractorFactory:    """Creates extractors based on configured source type."""    EXTRACTORS = {        "csv": CSVExtractor,        "xlsx": ExcelExtractor,        "json": JSONExtractor,    }    @classmethod    def create(cls, source_type: str):        """Return the extractor associated with a source type."""        if not isinstance(source_type, str):            raise ValueError("Source type must be a string.")        source_type = source_type.lower().strip()        extractor_class = cls.EXTRACTORS.get(source_type)        if extractor_class is None:            raise ValueError(                f"Unsupported source type: {source_type}"            )        return extractor_class()
```

### **2. Understand the design**

Previously, the factory contained several conditional statements:

```
if suffix == ".csv":    return CSVExtractor()
```

Now it uses a dictionary called `EXTRACTORS`.

This is a registry pattern.

| Configured type | Extractor        |
| --------------- | ---------------- |
| `csv`           | `CSVExtractor`   |
| `xlsx`          | `ExcelExtractor` |
| `json`          | `JSONExtractor`  |

The factory no longer needs to know the file path. The configuration loader already validates the relationship between file type and extension.

This separation gives each component one responsibility.

### **3. Create factory tests**

Create:

`tests/test_extractor_factory.py`

Add:

```
import pytestfrom src.extract.factory import ExtractorFactoryfrom src.extract.csv_extractor import CSVExtractorfrom src.extract.excel_extractor import ExcelExtractorfrom src.extract.json_extractor import JSONExtractordef test_create_csv_extractor():    extractor = ExtractorFactory.create("csv")    assert isinstance(extractor, CSVExtractor)def test_create_excel_extractor():    extractor = ExtractorFactory.create("xlsx")    assert isinstance(extractor, ExcelExtractor)def test_create_json_extractor():    extractor = ExtractorFactory.create("json")    assert isinstance(extractor, JSONExtractor)def test_source_type_is_case_insensitive():    extractor = ExtractorFactory.create("CSV")    assert isinstance(extractor, CSVExtractor)def test_reject_unsupported_source_type():    with pytest.raises(        ValueError,        match="Unsupported source type",    ):        ExtractorFactory.create("xml")def test_reject_non_string_source_type():    with pytest.raises(        ValueError,        match="must be a string",    ):        ExtractorFactory.create(None)
```

### **4. Run the tests**

First, test the factory:

```
pytest -v tests/test_extractor_factory.py
```

Expected: 6 passing tests.

Then run the complete suite:

```
pytest -v
```

Expected: 19 passing tests.

### **5. Commit the changes**

Once all tests pass:

```
git add src/extract/factory.py tests/test_extractor_factory.py

git commit -m "refactor(extract): select extractors from configured source types"
```

Verify:

```
git status
git log -3 --oneline
```

## **Next step: connect the factory to the ETL pipeline**

After this commit, we will update `ETLPipeline` so its extraction method receives both:

```
source: Pathsource_type: str
```

The pipeline will then call:

```
extractor = ExtractorFactory.create(source_type)dataframe = extractor.extract(source)
```

Afterwards, we will build the orchestrator to process Hospital A, Hospital B and Hospital C from the YAML configuration.

Share your test results and commit once Step 2B is complete.

<details>
<summary>Then</summary>
Excellent. Your implementation and tests are in a good state.

The latest results confirm:

- All 19 tests pass.
- The extractor factory creates the correct extractor for CSV, Excel, and JSON.
- Source type matching is case-insensitive.
- Unsupported source types and invalid input types raise clear errors.
- Your branch is up to date with the remote branch.
- Your working tree is clean.

Your latest commit is also appropriate:

`b642920 refactor(extract): select extractors from configured source types`

## **Next step: Connect the factory to the ETL pipeline**

At present, the factory selects an extractor using the configured source type, but we still need to connect this behavior to `ETLPipeline`.

The target flow is:

```

sources.yaml
    |
    v
SourceConfigLoader
    |
    v
Configured source type and file path
    |
    v
ETLPipeline
    |
    v
ExtractorFactory
    |
    v
CSVExtractor / ExcelExtractor / JSONExtractor
    |
    v
Extracted DataFrame

```

This change removes the pipeline's dependency on file extensions when selecting an extractor.

Before changing the pipeline, let's inspect its current implementation and all call sites. This prevents us from breaking existing behavior.

### **1. Inspect&#x20;**`ETLPipeline`

Run this from your project root:

```
Get-Content src/pipeline/etl_pipeline.py
```

### **2. Find every pipeline invocation**

Run:

```
Get-ChildItem -Recurse -File -Include *.py |
    Select-String -Pattern "pipeline\.run|ETLPipeline\("
```

This identifies the places where the pipeline gets instantiated or executed.

### **3. Inspect the application entry point**

Run:

```
Get-Content main.py
```

### **What we will change**

Once we review those outputs, we will:

1. Update `_extract()` to accept `source_type`.
2. Pass `source_type` from `run()` into the extractor factory.
3. Update existing pipeline callers.
4. Add focused tests for source-type propagation.
5. Run the full test suite.

We will keep this step focused. We will not introduce the multi-source orchestrator yet. First, we need a reliable pipeline that processes one configured source correctly.

Share the outputs of those three commands, and we will implement the changes together.

<details>
<summary>Then...</summary>

Your current pipeline confirms one issue we need to fix.

In `_extract()`, you still call:

```
extractor = ExtractorFactory.create(source)
```

But we changed `ExtractorFactory.create()` to accept a source type such as `"csv"`, `"xlsx"`, or `"json"`. Passing a `Path` now conflicts with the factory's interface.

We will update the pipeline to receive the source type from its caller and pass it to the factory.

## **Step 1. Update&#x20;**`src/pipeline/etl_pipeline.py`

### **A. Replace&#x20;**`_extract()`

Find the existing `_extract()` method and replace it with:

```
def _extract(self, source: Path, source_type: str):    """Extract data using the configured source type."""    logger.info(        "Starting extraction for source type: %s",        source_type,    )    extractor = ExtractorFactory.create(source_type)    dataframe = extractor.extract(source)    logger.info(        "Extracted %s records",        len(dataframe),    )    return dataframe
```

The key distinction:

- `source_type` determines which extractor to create.
- `source` tells the extractor where to find the file.

This separates file selection from file location.

### **B. Update&#x20;**`run()`

Find:

```
def run(self, source: Path, source_system: str):
```

Replace it with:

```
def run(    self,    source: Path,    source_system: str,    source_type: str,):
```

Next, find the extraction section inside `run()`:

```
dataframe = context.timer.measure(    "Extraction",    lambda: self._extract(source),)
```

Replace it with:

```
dataframe = context.timer.measure(    "Extraction",    lambda: self._extract(        source,        source_type,    ),)
```

Leave the remaining pipeline stages unchanged for now.

## **Step 2. Update&#x20;**`main.py`

Your current `main.py` is the only place calling `pipeline.run()`. Since `run()` now requires `source_type`, update the call.

Replace:

```
dataframe = pipeline.run(    source=Path("data/raw/hospital_a/patients.csv"),    source_system="hospital_a",)
```

With:

```
dataframe = pipeline.run(    source=Path("data/raw/hospital_a/patients.csv"),    source_system="hospital_a",    source_type="csv",)
```

For now, we are still running Hospital A manually. Later, the orchestrator will read the path and type from `config/sources.yaml`.

## **Step 3. Add a focused pipeline test**

Create:

`tests/test_etl_pipeline.py`

Add:

```
from unittest.mock import MagicMockimport pandas as pdfrom src.pipeline.etl_pipeline import ETLPipelinefrom src.extract.factory import ExtractorFactorydef test_extract_uses_configured_source_type(tmp_path, monkeypatch):    source = tmp_path / "patients.csv"    source.touch()    expected_dataframe = pd.DataFrame(        {"patient_id": ["001", "002"]}    )    mock_extractor = MagicMock()    mock_extractor.extract.return_value = expected_dataframe    factory_mock = MagicMock(return_value=mock_extractor)    monkeypatch.setattr(        ExtractorFactory,        "create",        factory_mock,    )    pipeline = ETLPipeline()    result = pipeline._extract(        source=source,        source_type="csv",    )    factory_mock.assert_called_once_with("csv")    mock_extractor.extract.assert_called_once_with(source)
```

### **What this test verifies**

1. The pipeline passes `"csv"` to the factory.
2. The factory's returned extractor receives the correct file path.
3. The pipeline returns the extracted DataFrame without changing its contents.

This is a unit test. It does not connect to PostgreSQL or execute the full ETL workflow.

## **Step 4. Run the tests**

First, run the new test:

```
pytest -v tests/test_etl_pipeline.py
```

Then run the full suite:

```
pytest -v
```

Expected result: 20 tests passing.

If everything passes, inspect the changes:

```
git diff
git status
```

Then commit:

```
git add src/pipeline/etl_pipeline.py main.py tests/test_etl_pipeline.py

git commit -m "refactor(pipeline): use configured source types for extraction"
```

Verify:

```
git status
git log -1
```

One important issue for our next stage: your failure handler rolls back the database transaction, then saves a failed ETL run without committing it. The failed-run record is therefore at risk of being lost when the session closes. We will address this before introducing multi-source orchestration.

Share your test results and latest Git status before we proceed.

<details>
<summary>Next</summary>
Let's continue with Sprint 29.

We are now addressing the failed ETL run transaction handling before building multi-source orchestration.

## **Step 1. Understand the transaction problem**

Your current exception handler follows this sequence:

1. An error occurs during ETL execution.
2. `context.session.rollback()` reverses the current transaction.
3. `_save_pipeline_run()` creates a `FAILED` run record.
4. The exception gets re-raised.

The problem is step 3. SQLAlchemy does not automatically commit the new failed-run record. When the session closes, the record is at risk of being lost.

Our target behavior:

```

ETL execution fails
       |
       v
Rollback failed transaction
       |
       v
Create FAILED run record
       |
       v
Commit failed-run record
       |
       v
Re-raise original exception

```

We also need to handle a second failure. For example, PostgreSQL itself might be unavailable when we try to save the failed-run record. Such a failure must not hide the original ETL error.

## **Step 2. Inspect four files**

Before changing code, let's inspect the database session configuration and run repository.

Run these commands from your project root:

1\. `src/database/connection.py`

```
Get-Content src/database/connection.py
```

2\. `src/load/run_repository.py`

```
Get-Content src/load/run_repository.py
```

3\. `src/pipeline/context.py`

```
Get-Content src/pipeline/context.py
```

4\. `src/database/models.py`

```
Get-Content src/database/models.py
```

Share the outputs.

## **What we will implement**

After reviewing those files, we will:

- Persist failed-run records in a separate transaction after rollback.
- Prevent audit-record persistence errors from replacing the original ETL exception.
- Add tests for successful failure-record persistence.
- Add a test for failure while saving the audit record.
- Verify the full test suite.

We will keep the existing successful pipeline behavior intact.

This step matters because our upcoming orchestrator needs reliable execution records for every source, including sources whose processing fails.

<details>
<summary>Then</summary>
Thanks. These files confirm the transaction design we need.

Your `SessionLocal` factory supports independent database sessions. We will use this to save failed ETL run records in a separate transaction.

This is safer than reusing the original session because the original transaction has already failed.

## **Step 1. Update&#x20;**`src/pipeline/etl_pipeline.py`

We will make a small change to `_save_pipeline_run()` and the exception handler.

### **A. Import SQLAlchemy Session**

At the top of `src/pipeline/etl_pipeline.py`, add:

```
from sqlalchemy.orm import Session
```

### **B. Update&#x20;**`_save_pipeline_run()`

Replace your existing method with:

```
def _save_pipeline_run(    self,    context: PipelineContext,    source: Path,    source_system: str,    status: str,    error_message: str | None = None,    session: Session | None = None,):    """Persist an ETL execution record."""    active_session = (        session if session is not None else context.session    )    repository = ETLRunRepository(active_session)    run = context.tracker.build(        source_system=source_system,        source_file=str(source),        extracted=context.extracted_records,        loaded=context.loaded_records,        duration=context.timer.total_time,        status=status,        error_message=error_message,    )    repository.save(run)
```

Notice the new `session` parameter.

- During successful execution, the method uses `context.session`.
- During failed execution, we will supply a separate session.

This keeps the successful execution flow unchanged.

### **C. Update the exception handler**

Find the existing exception handler at the bottom of `run()`:

```
except Exception as error:    context.session.rollback()    logger.exception("Pipeline execution failed")    self._save_pipeline_run(        context=context,        source=source,        source_system=source_system,        status="FAILED",        error_message=str(error),    )    raise
```

Replace it with:

```
except Exception as error:    context.session.rollback()    logger.exception("Pipeline execution failed")    try:        with SessionLocal() as audit_session:            self._save_pipeline_run(                context=context,                source=source,                source_system=source_system,                status="FAILED",                error_message=str(error),                session=audit_session,            )            audit_session.commit()            logger.info(                "Failed ETL run recorded for source: %s",                source_system,            )    except Exception:        logger.exception(            "Failed to persist the ETL failure record for source: %s",            source_system,        )    raise
```

### **Why this implementation matters**

Consider a failure while processing Hospital B.

```

Hospital B ETL execution
        |
        v
      ERROR
        |
        v
Rollback original transaction
        |
        v
Open independent audit session
        |
        v
Save FAILED execution record
        |
        v
Commit audit transaction
        |
        v
Re-raise original ETL exception

```

There are two important protections:

1. A failed ETL transaction does not affect the independent audit transaction.
2. If saving the audit record also fails, the original ETL exception still propagates.

The nested `try/except` ensures the second failure does not replace the first.

## **Step 2. Add tests**

Create or update:

`tests/test_etl_pipeline.py`

Keep your existing `test_extract_uses_configured_source_type` test.

Add these imports:

```
from unittest.mock import MagicMockimport pytestfrom src.pipeline.etl_pipeline import ETLPipeline
```

You already have some of these imports. Avoid duplicating them.

Now add the following tests.

### **Test 1. Failed ETL execution persists an audit record**

```
def test_failed_pipeline_persists_failure_record(monkeypatch):    primary_session = MagicMock()    audit_session = MagicMock()    primary_context = MagicMock()    primary_context.__enter__.return_value = primary_session    audit_context = MagicMock()    audit_context.__enter__.return_value = audit_session    session_factory = MagicMock(        side_effect=[primary_context, audit_context]    )    monkeypatch.setattr(        "src.pipeline.etl_pipeline.SessionLocal",        session_factory,    )    pipeline = ETLPipeline()    pipeline._extract = MagicMock(        side_effect=RuntimeError("Extraction failed")    )    save_run = MagicMock()    monkeypatch.setattr(        pipeline,        "_save_pipeline_run",        save_run,    )    with pytest.raises(RuntimeError, match="Extraction failed"):        pipeline.run(            source=Path("patients.csv"),            source_system="hospital_a",            source_type="csv",        )    primary_session.rollback.assert_called_once()    audit_session.commit.assert_called_once()    assert save_run.call_count == 1    saved_arguments = save_run.call_args.kwargs    assert saved_arguments["status"] == "FAILED"    assert saved_arguments["error_message"] == "Extraction failed"    assert saved_arguments["session"] is audit_session
```

### **Test 2. Preserve the original exception if audit persistence fails**

```
def test_original_error_survives_failure_record_error(monkeypatch):    primary_session = MagicMock()    audit_session = MagicMock()    primary_context = MagicMock()    primary_context.__enter__.return_value = primary_session    audit_context = MagicMock()    audit_context.__enter__.return_value = audit_session    session_factory = MagicMock(        side_effect=[primary_context, audit_context]    )    monkeypatch.setattr(        "src.pipeline.etl_pipeline.SessionLocal",        session_factory,    )    pipeline = ETLPipeline()    pipeline._extract = MagicMock(        side_effect=RuntimeError("Original extraction error")    )    monkeypatch.setattr(        pipeline,        "_save_pipeline_run",        MagicMock(side_effect=RuntimeError("Audit persistence error")),    )    with pytest.raises(        RuntimeError,        match="Original extraction error",    ):        pipeline.run(
```

Add `from pathlib import Path` if your test file does not already import it.

### **What these tests prove**

| Test                       | Expected behavior                 |
| -------------------------- | --------------------------------- |
| Failure record persistence | Independent audit session commits |
| Audit persistence failure  | Original ETL exception survives   |

These tests use mocked sessions. They do not require a running PostgreSQL server.

## **Step 3. Run the tests**

Start with:

```
pytest -v tests/test_etl_pipeline.py
```

Then:

```
pytest -v
```

Your expected total is 22 passing tests.

If both tests pass, inspect the changes:

```
git diff
git status
```

Commit:

```
git add src/pipeline/etl_pipeline.py tests/test_etl_pipeline.py

git commit -m "fix(pipeline): persist failed ETL runs independently"
```

Then verify:

```
git status
git log -1
```

## **What follows this task?**

Once we verify the implementation, we will move to multi-source orchestration.

The goal is to read all three hospitals from `config/sources.yaml`, execute each source independently, record its outcome, and continue processing when one source fails.

That will complete the central orchestration functionality of Sprint 29.

<details>
<summary>Then</summary>

Excellent. The failed-run transaction fix is complete.

Your results confirm:

- All 22 tests pass.
- Failed ETL records use an independent database session.
- The audit transaction commits after a pipeline failure.
- Audit persistence errors do not replace the original ETL exception.
- Your working tree is clean.
- Your branch is synchronized with the remote.
  Latest commit:

5f27423 fix(pipeline): persist failed ETL runs independently
One warning to address
Pytest reports two deprecation warnings:
datetime.datetime.utcnow() is deprecated.
Use timezone-aware objects:
datetime.datetime.now(datetime.UTC)

The warning comes from:

src/monitoring/run_tracker.py, line 9.

Let's fix this before introducing orchestration.
Step 1. Inspect src/monitoring/run_tracker.py
Run:
Get-Content src/monitoring/run_tracker.py

Also inspect the timer implementation:
Get-Content src/monitoring/timer.py

Share both outputs.

We will check how your tracker records start and completion timestamps, then update the implementation to use timezone-aware UTC timestamps.
Sprint 29 progress
Task Status
Source configuration validation Complete
JSON extractor decoupling Complete
Configured extractor selection Complete
Pipeline integration Complete
Failed-run transaction handling Complete
UTC timestamp cleanup In progress
Multi-source orchestration Pending
Orchestration tests Pending

After the timestamp cleanup, we will implement the orchestrator that processes Hospital A, Hospital B, and Hospital C from config/sources.yaml, with independent execution results for each source.

<details>
<summary>Next</summary>
Excellent. The timestamp cleanup is complete.

Your results confirm:

- All 24 tests pass.
- The deprecation warnings are gone.
- ETL execution records now use timezone-aware UTC timestamps.
- Your working tree is clean.
- Your branch is synchronized with the remote.

Latest commit:

`c57f745 fix(monitoring): use timezone-aware UTC timestamps`

We are ready for the main milestone of Sprint 29: multi-source orchestration.

## **Sprint 29: Multi-source orchestration**

We have completed the preparation work. Now we will connect the configuration loader to the ETL pipeline.

Currently, `main.py` manually selects Hospital A. Our goal is to remove this hard-coded execution and let the application process every source defined in `config/sources.yaml`.

The expected execution flow:

```

main.py
   |
   v
ETLOrchestrator
   |
   v
SourceConfigLoader
   |
   v
Read configured hospitals
   |
   +------------------+
   |                  |
   v                  v
Hospital A         Hospital B
   |                  |
   v                  v
ETLPipeline        ETLPipeline
   |                  |
   v                  v
CSV Extractor      Excel Extractor
   |                  |
   +--------+---------+
            |
            v
       Hospital C
            |
            v
       JSON Extractor
            |
            v
    Execution Summary

```

An important design decision: the orchestrator will handle each hospital independently. If Hospital B fails, Hospital C still gets processed.

## **Step 1. Create the orchestrator**

Create a new file:

`src/pipeline/orchestrator.py`

Add the following implementation:

```
from dataclasses import dataclassfrom pathlib import Pathfrom src.config.loader import SourceConfigLoaderfrom src.logging.logger import loggerfrom src.pipeline.etl_pipeline import ETLPipeline@dataclassclass SourceRunResult:    """Stores the execution outcome of one configured source."""    source_system: str    source_file: str    status: str    loaded_records: int = 0    error_message: str | None = Noneclass ETLOrchestrator:    """Coordinates ETL execution across configured sources."""    def __init__(        self,        config_path: Path,        pipeline: ETLPipeline | None = None,    ):        self.config_path = Path(config_path)        self.config_loader = SourceConfigLoader(self.config_path)        self.pipeline = (            pipeline if pipeline is not None else ETLPipeline()        )        # The configuration lives in the project's config directory.        self.project_root = self.config_path.resolve().parent.parent
```

### **Understand the design**

There are three important parts.

1. `SourceRunResult`

   This dataclass represents the outcome of one hospital's ETL execution.

   It stores:
   - Hospital identifier.
   - Source file.
   - Execution status.
   - Number of loaded records.
   - Error message, when applicable.

2. `_resolve_source_path()`

   Your YAML contains paths such as:

   `data/raw/hospital_a/patients.csv`

   This method resolves those paths against the project root, rather than depending on the directory from which the application happens to execute.

3. `run_all()`

   This method reads the configuration once and loops through every configured source.

   Each pipeline execution has its own exception handler. One hospital's failure does not stop the remaining hospitals.

## **Step 2. Add orchestration tests**

Create:

`tests/test_orchestrator.py`

Add these tests:

```
from unittest.mock import MagicMockimport pandas as pdfrom src.pipeline.orchestrator import ETLOrchestratordef create_test_config(tmp_path):    config_directory = tmp_path / "config"    config_directory.mkdir()    config_path = config_directory / "sources.yaml"    config_path.write_text(        """sources:  hospital_a:    type: csv    path: data/raw/hospital_a/patients.csv  hospital_b:    type: xlsx    path: data/raw/hospital_b/patients.xlsx  hospital_c:    type: json    path: data/raw/hospital_c/patients.json""",        encoding="utf-8",    )    return config_pathdef test_orchestrator_processes_all_configured_sources(tmp_path):    config_path = create_test_config(tmp_path)
```

### **What are we testing?**

| Test                | Expected behavior                                |
| ------------------- | ------------------------------------------------ |
| All sources succeed | Three hospitals produce three successful results |
| One source fails    | Remaining hospitals still execute                |
| Relative paths      | YAML paths resolve against the project root      |

These tests use a mocked pipeline. They do not write to PostgreSQL or modify your actual hospital data.

## **Step 3. Update&#x20;**`main.py`

Now that the orchestrator handles source selection, `main.py` no longer needs to specify Hospital A manually.

Replace the entire contents of `main.py` with:

```
from pathlib import Pathfrom src.database.init_db import create_databasefrom src.pipeline.orchestrator import ETLOrchestratordef main():    create_database()    orchestrator = ETLOrchestrator(        config_path=Path("config/sources.yaml"),    )    results = orchestrator.run_all()    successful = sum(        result.status == "SUCCESS"        for result in results    )    failed = sum(        result.status == "FAILED"        for result in results    )    print("\nETL ORCHESTRATION SUMMARY")    print("=" * 50)    for result in results:        print(f"\nSource: {result.source_system}")        print(f"File: {result.source_file}")        print(f"Status: {result.status}")        print(f"Loaded records: {result.loaded_records}")        if result.error_message:            print(f"Error: {result.error_message}")
```

## **Step 4. Run the tests**

Start with the new orchestration tests:

```
pytest -v tests/test_orchestrator.py
```

Expected: 3 passed.

Then run the complete suite:

```
pytest -v
```

Expected: 27 passed.

Do not run `python main.py` yet. First, let's verify the unit tests and review the changes.

## **What we are building toward**

Once the tests pass, we will run the actual application against your three synthetic hospital datasets.

We will inspect:

- Whether all three extractors execute correctly.
- Whether source-specific mappings work.
- Whether valid records reach PostgreSQL.
- Whether rejected records retain their validation reasons.
- Whether the `etl_runs` table records each hospital's outcome.

This will give us our first complete configuration-driven, multi-source ETL execution.

Share your test results before we proceed.

<details>
<summary>Next</summary>
Excellent. The multi-source orchestration tests pass.

Your results confirm:

- All three configured sources execute successfully in the test scenario.
- A failed source does not stop subsequent sources.
- Relative file paths resolve against the project root.
- All 27 project tests pass.
- No test failures or deprecation warnings appear.

We have completed the first implementation of multi-source orchestration.

## **Step 1. Commit the implementation**

Before running against PostgreSQL, inspect your changes:

```
git status
git diff
```

Then commit:

```
git add src/pipeline/orchestrator.py tests/test_orchestrator.py main.py

git commit -m "feat(pipeline): orchestrate ETL across configured sources"
```

Verify:

```
git status
git log -1
```

## **Step 2. Run the actual multi-source pipeline**

Now we move from mocked tests to an integration run using your three synthetic hospital datasets and configured PostgreSQL database.

From the project root, execute:

```
python main.py
```

Your application should process:

| Hospital   | Input format | Extractor      |
| ---------- | ------------ | -------------- |
| Hospital A | CSV          | CSVExtractor   |
| Hospital B | Excel        | ExcelExtractor |
| Hospital C | JSON         | JSONExtractor  |

The terminal should display an execution summary containing each hospital's status and loaded record count.

Important: This run writes to your configured PostgreSQL database. Review your `.env` configuration first and ensure it points to your development database.

## **Step 3. Share the execution results**

Please share:

1. The complete terminal output from `python main.py`.
2. Any errors reported in `logs/etl.log`.
3. The latest `git status` and `git log -1`.

We will use the actual execution results to verify the complete flow, including extraction, transformation, validation, database loading, rejected records, and ETL audit history.

## **Sprint 29 progress**

27 tests passing

The core multi-source orchestration implementation is complete. The next milestone is validating the complete application against PostgreSQL with all three configured sources.

</details>

</details>

</details>

</details>

</details>

</details>

</details>

</details>

</details>

</details>

</details>

---

<details>
<summary>Rejected Records Duplicate Fix</summary>
Thanks. We now have enough evidence to understand why the rejected-record count increased.

## **1. What your current implementation does**

Your `RejectedRecord` table has three business fields:

- `source_system`
- `reason`
- `payload`

The `id` column identifies each database row. There is no unique constraint on the other fields.

Your repository uses:

```
def save_many(self, records: list[RejectedRecord]):    self.session.add_all(records)
```

This inserts every rejected record on every execution.

That explains the increase from 47 to 51.

## **2. An important design decision**

I recommend we do not globally deduplicate rejected records.

Consider a patient rejected during Monday's ETL run and rejected again during Tuesday's run. Both events matter for auditing. Removing the second event would hide evidence of a repeated data-quality problem.

A better design is:

- Preserve each rejection event.
- Associate each rejection with its ETL run.
- Prevent accidental duplicate entries within the same run, where appropriate.
- Keep the original patient payload and rejection reason.

Your current design lacks the ETL run relationship. We should address this before adding deduplication.

## **3. Next step: inspect the persistence flow**

Before modifying the database model, I want to see how your pipeline creates rejected records and saves ETL runs.

Run these commands in PowerShell:

```
Get-Content src/load/run_repository.py
```

```
Get-Content src/pipeline/etl_pipeline.py
```

```
Get-Content src/pipeline/context.py
```

Also locate the rejected-record tests:

```
Get-ChildItem tests -Recurse -File |
    Select-String -Pattern "RejectedRecord|rejected_records|save_many"
```

Share the outputs.

We are still working on Sprint 29, specifically data integrity and auditability. Our next implementation will connect rejected records to individual ETL executions without destroying your existing rejection history. We will handle the database schema change carefully so existing records remain intact.

<details>
<summary>Then</summary>
Thanks. I have reviewed the execution flow. We now understand the persistence problem and how to improve the design.

## **1. Findings from your implementation**

Your pipeline currently follows this sequence:

1. Extract source data.
2. Profile and transform records.
3. Validate records.
4. Save rejected records.
5. Load valid records.
6. Create and save the ETL run.
7. Commit the transaction.

The rejected records and successful ETL run share the same database session and transaction.

This gives us an important opportunity: we should associate rejected records with the ETL run responsible for them.

## **2. Recommended database design**

I recommend adding an `etl_run_id` foreign key to `rejected_records`.

The relationship will look like this:

```

ETLRun
------
id (PK)
source_system
source_file
status
started_at
completed_at

       1
       |
       | One execution produces
       | zero or many rejected records
       |
       *

RejectedRecord
--------------
id (PK)
etl_run_id (FK)
source_system
reason
payload

```

This gives you:

- Traceability from each rejected record to its execution.
- Accurate rejection counts per ETL run.
- Historical records without unnecessary deletion.
- A foundation for data-quality reports.

We will preserve your existing 51 rejected records. Their new `etl_run_id` values will initially be NULL because their original execution IDs are not reliably available from the current schema.

For future executions, every rejected record will reference its ETL run.

## **3. One important transaction detail**

We should create the ETL run before saving rejected records.

The pipeline will then:

1. Create the ETL run.
2. Flush the session to obtain its database ID.
3. Save rejected records with the new `etl_run_id`.
4. Load valid records.
5. Update the run status and counts.
6. Commit everything together.

If processing fails, the transaction rolls back. A separate audit session records the failed run, as your existing implementation already does.

This design keeps successful records, rejected records, and successful execution history consistent.

## **4. Before implementation, inspect database initialization**

I want to establish how your project manages schema changes. Adding a column to your SQLAlchemy model alone will not update an existing PostgreSQL table.

Please run:

```
Get-Content src/database/init_db.py
```

Then show your test directory:

```
Get-ChildItem tests -Recurse -File |
    Select-Object FullName
```

Also inspect the current database connection configuration:

```
Get-Content src/database/connection.py
```

Share those outputs.

We will then implement the database change safely, add tests for rejected-record-to-run relationships, and verify that your existing rejection history remains intact.

Sprint 29 is still our current focus. We are strengthening auditability before moving to the next engineering milestone.

<details>
<summary>Next...</summary>
Good. Your project currently uses SQLAlchemy's `Base.metadata.create_all()` to create tables.

There is one important limitation: `create_all()` creates missing tables, but it does not add new columns to existing tables. We need a controlled schema migration.

For this project, I recommend introducing Alembic rather than relying on manual SQL changes as the schema grows.

We will use Alembic to:

- Add `etl_run_id` to `rejected_records`.
- Preserve all 51 existing records.
- Add a foreign key to `etl_runs.id`.
- Allow NULL values for historical records.
- Associate new rejection records with their execution.

## **Step 1. Install Alembic**

From your activated virtual environment, run:

```
python -m pip install alembic
```

Verify installation:

```
python -m alembic --version
```

Then inspect your dependencies and working tree:

```
Get-Content requirements.txt
git status
```

Do not modify `models.py` or `init_db.py` yet.

## **Why we are doing this**

Alembic tracks database schema changes through numbered migration files.

For example:

```
alembic/
    versions/
        001_add_etl_run_id_to_rejected_records.py
```

This gives you a repeatable way to update development, testing, and production databases without dropping existing tables.

Once you share the command outputs, we will configure Alembic to use your existing SQLAlchemy models and database settings.

<details>
<summary>Next</summary>

Dependency verification passed. Alembic is installed correctly, and pip reports no broken requirements.

## **Step 4. Initialize Alembic**

From your project root, run:

```
python -m alembic init alembic
```

This generates the migration structure:

```
healthcare-data-integration-etl/
│
├── alembic/
│   ├── versions/
│   ├── env.py
│   ├── README
│   └── script.py.mako
│
├── alembic.ini
├── src/
├── tests/
├── main.py
└── requirements.txt
```

Here is what the important files do:

- `alembic.ini` holds Alembic configuration.
- `env.py` connects Alembic to your SQLAlchemy models and database.
- `versions/` stores individual migration scripts.
- `script.py.mako` defines the template for new migrations.

Do not edit these files yet.

After initialization, run:

```
git status
```

Then share the output and confirm whether Alembic generated the expected files.

Next, we will configure `env.py` to import your existing `Base.metadata` and database settings.

<details>
<summary>Next...</summary>
Alembic initialized successfully. Your project now has the migration directory and configuration file.

Initialization successful

## **Step 5. Configure Alembic**

We need Alembic to use your existing SQLAlchemy models and PostgreSQL connection.

First, open:

`alembic/env.py`

Replace the entire file with the following:

```
from logging.config import fileConfigfrom alembic import contextfrom sqlalchemy import engine_from_config, poolfrom src.config.settings import settingsfrom src.database.models import Baseconfig = context.configif config.config_file_name is not None:    fileConfig(config.config_file_name)target_metadata = Base.metadatadef get_database_url() -> str:    """Build the database URL from application settings."""    return (        f"postgresql://{settings.database_user}:"        f"{settings.database_password}@"        f"{settings.database_host}:"        f"{settings.database_port}/"        f"{settings.database_name}"    )def run_migrations_offline() -> None:    """Run migrations without creating a database connection."""    context.configure(        url=get_database_url(),        target_metadata=target_metadata,        literal_binds=True,        dialect_opts={"paramstyle": "named"},        compare_type=True,    )    with context.begin_transaction():        context.run_migrations()def run_migrations_online() -> None:    """Run migrations using a live database connection."""    configuration = config.get_section(config.config_ini_section) or {}    configuration["sqlalchemy.url"] = get_database_url()    connectable = engine_from_config(        configuration,        prefix="sqlalchemy.",        poolclass=pool.NullPool,    )    with connectable.connect() as connection:        context.configure(            connection=connection,            target_metadata=target_metadata,            compare_type=True,        )        with context.begin_transaction():
```

### **Understanding the important changes**

1. `Base.metadata` exposes your SQLAlchemy table definitions to Alembic.
2. `get_database_url()` reuses your existing application settings.
3. `compare_type=True` tells Alembic to detect database column type differences.
4. `engine_from_config()` creates a connection for migration execution.
5. `NullPool` avoids retaining unnecessary database connections.

We also avoid placing your database password directly in `alembic.ini`.

## **Step 6. Verify the configuration**

Save `env.py`, then run:

```
python -m alembic current
```

This checks whether Alembic connects to your configured PostgreSQL database and reads its migration version.

Your database currently has no Alembic migration history, so an empty result is expected.

Do not generate or run migrations yet.

Share the command output. We will inspect the connection before proceeding.

<details>
<summary>Next</summary>
Excellent. Alembic successfully connected to your PostgreSQL database.

The output confirms:

- `PostgresqlImpl`: Alembic detected PostgreSQL.
- `transactional DDL`: PostgreSQL supports transactional schema changes.
- No revision identifier: Your database has not yet been assigned an Alembic migration revision.

Database connection verified

## **Step 7. Generate the initial migration baseline**

There is an important detail in your project.

Your three tables already exist because `create_database()` uses `Base.metadata.create_all()`. We must tell Alembic about the existing schema without attempting to recreate those tables.

We will establish a baseline migration, then add our `etl_run_id` change as a separate migration.

First, generate the baseline:

```
python -m alembic revision --autogenerate -m "baseline existing database schema"
```

Do not run `alembic upgrade` yet.

Share the complete output.

I want to inspect the generated migration before we proceed. Since your database already contains patient records and rejection history, we must avoid any operation that recreates or drops existing tables.

One additional improvement: after establishing Alembic, we should remove automatic schema creation from the normal application startup path. Schema changes should go through migrations instead.

<details>
<summary>Next...</summary>
The baseline revision generated successfully. Alembic also recognized the PostgreSQL `SERIAL` sequences, so it did not treat them as missing schema objects.

Next, inspect the generated migration before applying or stamping anything. We need to confirm the baseline contains no table-creation or alteration operations, since your database already has the three tables.

Open:

```
alembic/versions/8eca51f2ffad_baseline_existing_database_schema.py
```

Please paste the complete file contents here.

Do not run `alembic upgrade` or `alembic stamp` yet. Once we confirm the migration is empty, we will use `alembic stamp head` to register the existing database without recreating its tables.

<details>
<summary>Next</summary>
Excellent. The multi-source orchestration tests pass.

Your results confirm:

- All three configured sources execute successfully in the test scenario.
- A failed source does not stop subsequent sources.
- Relative file paths resolve against the project root.
- All 27 project tests pass.
- No test failures or deprecation warnings appear.

We have completed the first implementation of multi-source orchestration.

## **Step 1. Commit the implementation**

Before running against PostgreSQL, inspect your changes:

```
git status
git diff
```

Then commit:

```
git add src/pipeline/orchestrator.py tests/test_orchestrator.py main.py

git commit -m "feat(pipeline): orchestrate ETL across configured sources"
```

Verify:

```
git status
git log -1
```

## **Step 2. Run the actual multi-source pipeline**

Now we move from mocked tests to an integration run using your three synthetic hospital datasets and configured PostgreSQL database.

From the project root, execute:

```
python main.py
```

Your application should process:

| Hospital   | Input format | Extractor      |
| ---------- | ------------ | -------------- |
| Hospital A | CSV          | CSVExtractor   |
| Hospital B | Excel        | ExcelExtractor |
| Hospital C | JSON         | JSONExtractor  |

The terminal should display an execution summary containing each hospital's status and loaded record count.

Important: This run writes to your configured PostgreSQL database. Review your `.env` configuration first and ensure it points to your development database.

## **Step 3. Share the execution results**

Please share:

1. The complete terminal output from `python main.py`.
2. Any errors reported in `logs/etl.log`.
3. The latest `git status` and `git log -1`.

We will use the actual execution results to verify the complete flow, including extraction, transformation, validation, database loading, rejected records, and ETL audit history.

## **Sprint 29 progress**

27 tests passing

The core multi-source orchestration implementation is complete. The next milestone is validating the complete application against PostgreSQL with all three configured sources.

<details>
<summary>Next...</summary>
The baseline migration is empty, which is the expected result. Alembic found no schema differences between your existing PostgreSQL tables and your SQLAlchemy models.

We will now mark the existing database as being at this baseline revision. This records the migration state without executing table creation or modification.

Run:

```
python -m alembic stamp head
```

Then verify the recorded revision:

```
python -m alembic current
```

Share both command outputs. We will then add the nullable `etl_run_id` foreign key to the model and generate a separate migration.

<details>
<summary>Next</summary>
Excellent. Your existing PostgreSQL database is now successfully registered with Alembic.

The output confirms:

- The baseline revision `8eca51f2ffad` was stamped successfully.
- Alembic created or updated its version tracking entry.
- Your existing tables were not recreated.
- Your database is now at the baseline revision, ready for incremental migrations.

We can now introduce the `etl_run_id` relationship safely.

## **Sprint 29, Step 2: Update the SQLAlchemy models**

Open:

```
src/database/models.py
```

We will add a nullable foreign key from `RejectedRecord` to `ETLRun`.

Why nullable?

Your existing 51 rejected records have no reliable ETL run association. Keeping the new column nullable preserves every existing record without inventing historical relationships.

Replace the complete file with:

```
from datetime import date, datetimefrom sqlalchemy import (    Date,    DateTime,    Float,    ForeignKey,    Integer,    JSON,    String,)from sqlalchemy.orm import (    DeclarativeBase,    Mapped,    mapped_column,    relationship,)class Base(DeclarativeBase):    """Base class for all ORM models."""    passclass Patient(Base):    __tablename__ = "patients"    id: Mapped[int] = mapped_column(        Integer,        primary_key=True,        autoincrement=True,    )    patient_id: Mapped[str] = mapped_column(        String(50),        nullable=False,
```

This adds three things:

1. `etl_run_id`, a nullable foreign key.
2. An index on `etl_run_id` for efficient lookups.
3. A bidirectional ORM relationship between ETL runs and rejected records.

## **Verify the model change**

Save the file, then run:

```
python -m pytest -v
```

Please share the test output.

Do not generate the next migration yet. We should confirm the existing tests still pass before changing the database schema.

<details>
<summary>Next</summary>
All 27 existing tests pass after the model update.

This confirms the new SQLAlchemy relationship does not break the current application or test suite.

Next, we will generate an incremental migration. This migration should add one nullable column, one index, and one foreign key. It should preserve all existing rejected records.

## **Step 3: Generate the foreign-key migration**

Run:

```
python -m alembic revision --autogenerate -m "add etl run relationship to rejected records"
```

Alembic should detect these schema changes:

1. Add `etl_run_id` to `rejected_records`.
2. Create an index on `etl_run_id`.
3. Add a foreign key referencing `etl_runs.id` with `ON DELETE SET NULL`.

Do not run `alembic upgrade head` yet.

Open the newly generated file under:

```
alembic/versions/
```

Paste its complete contents here. We will inspect the migration before applying it to PostgreSQL.

<details>
<summary>Next...</summary>

Alembic detected the three expected schema changes. The upgrade operations look correct.

There is one issue to fix before applying the migration.

Migration warning

Alembic generated the foreign key without a name:

```
op.create_foreign_key(None, ...)
```

The downgrade operation also tries to drop an unnamed constraint. Alembic warns this operation will fail.

We should assign an explicit name to the constraint. This gives the database a predictable name and makes future migrations easier to maintain.

## **Step 3.1: Give the foreign key an explicit name**

First, open:

```
src/database/models.py
```

Find:

```
ForeignKey("etl_runs.id", ondelete="SET NULL"),
```

Replace with:

```
ForeignKey(    "etl_runs.id",    name="fk_rejected_records_etl_run_id_etl_runs",    ondelete="SET NULL",),
```

Next, open:

```
alembic/versions/cb83a997ea91_add_etl_run_relationship_to_rejected_.py
```

Replace the complete `upgrade()` and `downgrade()` functions with:

```
def upgrade() -> None:    """Upgrade schema."""    op.add_column(        "rejected_records",        sa.Column("etl_run_id", sa.Integer(), nullable=True),    )    op.create_index(        "ix_rejected_records_etl_run_id",        "rejected_records",        ["etl_run_id"],        unique=False,    )    op.create_foreign_key(        "fk_rejected_records_etl_run_id_etl_runs",        "rejected_records",        "etl_runs",        ["etl_run_id"],        ["id"],        ondelete="SET NULL",    )def downgrade() -> None:    """Downgrade schema."""    op.drop_constraint(        "fk_rejected_records_etl_run_id_etl_runs",        "rejected_records",        type_="foreignkey",    )    op.drop_index(        "ix_rejected_records_etl_run_id",        table_name="rejected_records",    )    op.drop_column("rejected_records", "etl_run_id")
```

Save both files.

## **Step 3.2: Verify the changes**

Run:

```
python -m pytest -v
```

Then paste the test summary.

Do not apply the migration yet. We will verify the migration code and tests first.

<details>
<summary>Next</summary>
All 27 tests pass again. The explicit foreign-key name did not introduce regressions.

The migration is ready for database application, subject to one important verification: we will confirm PostgreSQL preserves the existing 51 rejected records and leaves their new `etl_run_id` values as `NULL`.

## **Step 4: Apply the migration**

Run:

```
python -m alembic upgrade head
```

Expected output should show Alembic running revision `8eca51f2ffad` to `cb83a997ea91`.

Then verify the current revision:

```
python -m alembic current
```

Expected:

```
cb83a997ea91 (head)
```

## **Step 4.1: Verify the PostgreSQL schema**

Open your PostgreSQL database:

```
psql -U postgres -d healthcare_dw
```

Run these SQL queries one at a time:

```
\d rejected_records
```

Confirm the table now includes `etl_run_id`.

Next, check the existing records:

```
SELECT
    COUNT(*) AS total_rejected_records,
    COUNT(etl_run_id) AS linked_records,
    COUNT(*) FILTER (WHERE etl_run_id IS NULL) AS unlinked_records
FROM rejected_records;
```

Expected before we update the pipeline:

| Column                 | Expected |
| ---------------------- | -------- |
| total_rejected_records | 51       |
| linked_records         | 0        |
| unlinked_records       | 51       |

The existing rejection history should remain intact.

Share the migration output, Alembic revision, and SQL results. Then we will update the pipeline so every new rejected record references its ETL run.

<details>
<summary>Next...</summary>

The migration succeeded, and PostgreSQL confirms the schema matches our design.

- Alembic is at `cb83a997ea91 (head)`.
- `rejected_records.etl_run_id` exists and allows `NULL`.
- The named foreign key and index exist.
- All 51 existing rejected records remain intact.
- All 51 have `etl_run_id = NULL`, as expected.

We are ready to connect new rejection events to their ETL execution records.

## **Step 5: Link rejected records to their ETL run**

We need to adjust the transaction sequence:

1. Extract, transform, and validate the source data.
2. Create an `ETLRun` record and flush the session to obtain its database ID.
3. Save rejected records with the new `etl_run_id`.
4. Load valid patient records.
5. Update the ETL run's final counts and timing.
6. Commit everything in one transaction.

This ensures each rejected record points to the exact execution which produced the rejection.

Before changing the pipeline, please share the complete contents of:

```
src/monitoring/run_tracker.py
```

I want to inspect how your tracker builds timestamps, counts, and execution status. We will preserve its existing behavior while introducing the relationship.

<details>
<summary>Next</summary>
Your tracker is straightforward. It creates an `ETLRun` with the execution start time and captures the completion time when `build()` runs.

We should preserve this design. One adjustment is important: build the run record before saving rejected records, then flush the session to obtain the generated run ID.

## **Step 5.1: Update&#x20;**`ETLPipeline`

Open:

```
src/pipeline/etl_pipeline.py
```

We need to modify the pipeline's persistence sequence and pass `etl_run_id` into each rejected record.

First, replace `_save_rejected_records()` with:

```
def _save_rejected_records(    self,    validation,    source_system: str,    etl_run_id: int,    context: PipelineContext,) -> None:    """Persist invalid records linked to their ETL execution."""    issues_by_row = {}    for issue in validation.issues:        issues_by_row.setdefault(            issue.row_index,            [],        ).append(issue.message)    rejected = [        RejectedRecord(            source_system=source_system,            reason=", ".join(issues_by_row.get(index, [])),            payload=row_to_json(row),            etl_run_id=etl_run_id,        )        for index, row in validation.invalid_data.iterrows()    ]    if rejected:        repository = RejectedRecordRepository(context.session)        repository.save_many(rejected)
```

Next, replace `_save_pipeline_run()` with:

```
def _save_pipeline_run(    self,    context: PipelineContext,    source: Path,    source_system: str,    status: str,    error_message: str | None = None,    session: Session | None = None,) -> ETLRun:    """Build and stage an ETL execution record."""    active_session = session if session is not None else context.session    repository = ETLRunRepository(active_session)    run = context.tracker.build(        source_system=source_system,        source_file=str(source),        extracted=context.extracted_records,        loaded=context.loaded_records,        duration=context.timer.total_time,        status=status,        error_message=error_message,    )    repository.save(run)    return run
```

This method now returns the staged `ETLRun` object. The caller will flush the session and retrieve its generated ID.

Before we change `run()`, save these two method changes.

Please share your updated `etl_pipeline.py` or confirm once both methods are updated. Then we will modify `run()` carefully to preserve your existing failure-handling transaction.

<details>
<summary>Next...</summary>
Your two helper methods are updated correctly. I also spotted one remaining issue in `run()`.

You still call `_save_rejected_records()` without `etl_run_id`. We will fix this by creating the ETL run before saving rejected records.

And you're right about Git commits. From now on, after each verified implementation step, I will provide a conventional commit message with a clear scope and detailed body. We will commit only after tests and database verification pass.

## **Step 5.2: Update the&#x20;**`run()`**&#x20;method**

In `src/pipeline/etl_pipeline.py`, replace the entire existing `run()` method with:

```
def run(    self,    source: Path,    source_system: str,    source_type: str,):    logger.info("=" * 60)    logger.info("Starting ETL Pipeline")    with SessionLocal() as session:        context = PipelineContext(session=session)        try:            dataframe = context.timer.measure(                "Extraction",                lambda: self._extract(                    source,                    source_type,                ),            )            context.extracted_records = len(dataframe)            context.timer.measure(                "Profiling",                lambda: self._profile(dataframe),            )            dataframe = context.timer.measure(                "Transformation",                lambda: self._transform(                    dataframe,                    source_system,                ),            )
```

### **Important explanation**

The order matters:

- `_save_pipeline_run()` stages the parent record.
- `flush()` sends the pending INSERT to PostgreSQL and retrieves its generated ID. It does not commit the transaction.
- `_save_rejected_records()` assigns the generated ID to each rejected record.
- The patient records, rejected records, and successful ETL run commit together.

If an operation fails, rollback removes all changes from the successful transaction. Your existing independent audit session then records the failed execution.

One more detail: we update `completed_at` after loading so the timestamp reflects the actual completion of the pipeline rather than the start of persistence.

## **Step 5.3: Verify**

Run:

```
python -m pytest -v
```

Share the complete output.

Do not run the live ETL pipeline yet. We should first review the implementation and add focused tests for the new relationship.

No commit yet. I will provide the conventional commit after the implementation and verification pass.

<details>
<summary>Next</summary>
All 27 existing tests pass. Good progress.

Before adding tests, I want to correct one detail in the implementation I gave you. The current `run()` method calls `context.tracker.build()` a second time solely to obtain `completed_at`. This creates an unnecessary ETLRun object.

A cleaner design keeps timestamp management inside `ETLRunTracker`.

## **Step 5.4: Improve ETL run completion tracking**

Open:

```
src/monitoring/run_tracker.py
```

Replace the complete file with:

```
from datetime import UTC, datetimefrom src.database.models import ETLRunclass ETLRunTracker:    """Builds and updates ETL execution records."""    def __init__(self):        self.started_at = datetime.now(UTC)    def build(        self,        source_system: str,        source_file: str,        extracted: int,        loaded: int,        duration: float,        status: str,        error_message: str | None = None,    ) -> ETLRun:        """Build an ETL execution record."""        return ETLRun(            source_system=source_system,            source_file=source_file,            status=status,            extracted_records=extracted,            loaded_records=loaded,            duration_seconds=duration,            started_at=self.started_at,            completed_at=datetime.now(UTC),            error_message=error_message,        )
```

Now return to:

```
src/pipeline/etl_pipeline.py
```

Find this block near the end of the successful execution path:

```
run.loaded_records = context.loaded_recordsrun.duration_seconds = context.timer.total_timerun.completed_at = context.tracker.build(    source_system=source_system,    source_file=str(source),    extracted=context.extracted_records,    loaded=context.loaded_records,    duration=context.timer.total_time,    status="SUCCESS",).completed_at
```

Replace it with:

```
context.tracker.complete(    run=run,    loaded=context.loaded_records,    duration=context.timer.total_time,)
```

This keeps ETL execution lifecycle logic in one class.

## **Step 5.5: Inspect the existing pipeline tests**

Before writing new tests, share the complete contents of:

```
tests/test_etl_pipeline.py
```

I want to build on your existing fixtures and mocking patterns rather than introduce duplicate test infrastructure.

Our next tests should verify:

- Rejected records receive the correct `etl_run_id`.
- The ETL run is flushed before rejected records are saved.
- Successful runs retain accurate record counts.
- A failed transaction does not leave rejected records behind.
- Failure audit records still persist independently.

We will run the expanded suite before the live PostgreSQL test.

<details>
<summary>Next...</summary>
Your existing tests use `monkeypatch` and `MagicMock` consistently. We will keep the same approach and extend `tests/test_etl_pipeline.py`.

One important distinction: the current failure tests cover extraction failures. They do not yet prove rollback after rejected records have been staged. We will add separate coverage for the successful persistence sequence first.## Step 5.6: Add focused pipeline tests

Open:

```
tests/test_etl_pipeline.py
```

Add this import alongside the existing imports:

```
from types import SimpleNamespace
```

Then append these two tests.

### **Test 1: Rejected records receive the ETL run ID**

```
def test_rejected_records_are_linked_to_etl_run(monkeypatch):    pipeline = ETLPipeline()    invalid_data = pd.DataFrame(        {"patient_id": ["P001"]},        index=[5],    )    validation = SimpleNamespace(        invalid_data=invalid_data,        issues=[            SimpleNamespace(                row_index=5,                message="Invalid date of birth",            ),        ],    )    saved_records = {}    class MockRejectedRecordRepository:        def __init__(self, session):            self.session = session        def save_many(self, records):            saved_records["records"] = records    monkeypatch.setattr(        "src.pipeline.etl_pipeline.RejectedRecordRepository",        MockRejectedRecordRepository,    )    monkeypatch.setattr(        "src.pipeline.etl_pipeline.row_to_json",        lambda row: row.to_dict(),    )
```

This verifies the repository receives rejected records with the correct execution ID.

### **Test 2: Flush happens before rejected records are saved**

```
def test_pipeline_flushes_etl_run_before_saving_rejected_records(    monkeypatch,):    primary_session = MagicMock()    session_context = MagicMock()    session_context.__enter__.return_value = primary_session    monkeypatch.setattr(        "src.pipeline.etl_pipeline.SessionLocal",        MagicMock(return_value=session_context),    )    pipeline = ETLPipeline()    dataframe = pd.DataFrame(        {"patient_id": ["P001"]},    )    validation = SimpleNamespace(        valid_data=dataframe,        invalid_data=pd.DataFrame(),        issues=[],    )    pipeline._extract = MagicMock(return_value=dataframe)    pipeline._profile = MagicMock()    pipeline._transform = MagicMock(return_value=dataframe)    pipeline._validate = MagicMock(return_value=validation)    pipeline._load = MagicMock()    etl_run = MagicMock()    etl_run.id = 73    pipeline._save_pipeline_run = MagicMock(        return_value=etl_run,
```

This verifies the ETL run gets flushed before rejected records are saved.

## **Step 5.7: Run the focused tests**

Execute:

```
python -m pytest tests/test_etl_pipeline.py -v
```

Share the output.

If these pass, we will add the rollback test, then run the complete suite and perform a live PostgreSQL execution.

<details>
<summary>Next...</summary>
The implementation reached the new test successfully. The failure comes from my test code, not your pipeline.

`pytest.call` does not exist. The `call` and `ANY` helpers belong to Python's `unittest.mock` module.

Let's correct the test.

## **Step 5.6.1: Fix the test imports**

In `tests/test_etl_pipeline.py`, change:

```
from unittest.mock import MagicMock
```

to:

```
from unittest.mock import ANY, MagicMock, call
```

Then find this assertion:

```
operations.assert_has_calls(    [        pytest.call.flush(),        pytest.call.save_rejected(            validation=validation,            source_system="hospital_a",            etl_run_id=73,            context=pytest.ANY,        ),    ],)
```

Replace it with:

```
operations.assert_has_calls(    [        call.flush(),        call.save_rejected(            validation=validation,            source_system="hospital_a",            etl_run_id=73,            context=ANY,        ),    ],)
```

## **Step 5.6.2: Rerun the focused tests**

```
python -m pytest tests/test_etl_pipeline.py -v
```

Expected result: 5 passed.

Share the output. We will then test rollback after rejection persistence and verify the failure audit behavior.

<details>
<summary>Next</summary>
All 5 pipeline tests now pass.

We have verified two key behaviors:

- Rejected records receive the correct ETL run ID.
- The pipeline flushes the ETL run before persisting rejected records.

Next, we need to verify transaction safety. If loading fails after rejected records have been staged, PostgreSQL must roll back the rejected records and successful run record together. The independent failure audit must still persist.

## **Step 5.7: Test rollback after rejected records are staged**

Open:

```
tests/test_etl_pipeline.py
```

Append this test:

```
def test_pipeline_rolls_back_rejections_when_loading_fails(monkeypatch):    primary_session = MagicMock()    audit_session = MagicMock()    primary_context = MagicMock()    primary_context.__enter__.return_value = primary_session    audit_context = MagicMock()    audit_context.__enter__.return_value = audit_session    session_factory = MagicMock(        side_effect=[primary_context, audit_context],    )    monkeypatch.setattr(        "src.pipeline.etl_pipeline.SessionLocal",        session_factory,    )    pipeline = ETLPipeline()    dataframe = pd.DataFrame(        {"patient_id": ["P001"]},    )    validation = SimpleNamespace(        valid_data=dataframe,        invalid_data=pd.DataFrame(),        issues=[],    )    pipeline._extract = MagicMock(return_value=dataframe)    pipeline._profile = MagicMock()    pipeline._transform = MagicMock(return_value=dataframe)    pipeline._validate = MagicMock(return_value=validation)    pipeline._load = MagicMock(        side_effect=RuntimeError("Database loading failed"),    )    etl_run = MagicMock()    etl_run.id = 73    save_run = MagicMock(return_value=etl_run)    save_rejected = MagicMock()    pipeline._save_pipeline_run = save_run    pipeline._save_rejected_records = save_rejected    with pytest.raises(        RuntimeError,        match="Database loading failed",    ):        pipeline.run(            source=Path("patients.csv"),            source_system="hospital_a",            source_type="csv",        )    primary_session.flush.assert_called_once()
```

### **What this test verifies**

The simulated database loading failure occurs after the pipeline stages rejected records.

The test checks:

1. The ETL run gets flushed.
2. Rejected records are submitted for persistence.
3. Loading fails.
4. The primary transaction rolls back.
5. The primary session does not commit.
6. A separate audit session records the failed run.
7. The audit session commits successfully.

Note: this test verifies the pipeline's transaction-control behavior through mocks. We will also verify the actual PostgreSQL state during the live integration test.

## **Step 5.8: Run the pipeline tests**

```
python -m pytest tests/test_etl_pipeline.py -v
```

Share the output before we proceed to the full suite.

<details>
<summary>Next</summary>
## **Live pipeline verification**

3 of 3 sources succeeded

Your live PostgreSQL run completed successfully.

| Source     | Extracted | Loaded | Rejected issues                  |
| ---------- | --------- | ------ | -------------------------------- |
| hospital_a | 4         | 1      | 2 duplicate IDs, 1 invalid phone |
| hospital_b | 2         | 1      | 1 invalid phone                  |
| hospital_c | 1         | 1      | None                             |
| **Total**  | **7**     | **3**  | **4 validation issues**          |

The results match the expected validation behaviour. All three sources completed without errors.

One important distinction: the four validation issues do not necessarily mean four rejected rows. We will confirm the actual persisted records in PostgreSQL.

## **Next step: Verify ETL run relationships**

Open PostgreSQL:

```
psql -U postgres -d healthcare_dw
```

Run this query:

```
SELECT
    er.id AS etl_run_id,
    er.source_system,
    er.status,
    er.extracted_records,
    er.loaded_records,
    COUNT(rr.id) AS rejected_records
FROM etl_runs er
LEFT JOIN rejected_records rr
    ON rr.etl_run_id = er.id
GROUP BY
    er.id,
    er.source_system,
    er.status,
    er.extracted_records,
    er.loaded_records
ORDER BY er.id DESC
LIMIT 10;
```

Then run:

```
SELECT
    COUNT(*) AS total_rejected_records,
    COUNT(etl_run_id) AS linked_records,
    COUNT(*) FILTER (
        WHERE etl_run_id IS NULL
    ) AS historical_unlinked_records
FROM rejected_records;
```

These queries verify whether the new rejected records reference their corresponding ETL runs while preserving the 51 historical records.

Send me both outputs.

I also noticed `requirements.txt` does not appear in your Git changes. We will verify whether the Alembic dependencies are already recorded before preparing the commit.

<details>
<summary>Next</summary>
Excellent. The PostgreSQL results confirm the new relationship works.

Database verification passed

## **What the results confirm**

Your latest ETL executions are linked correctly:

- Run 38, `hospital_a`: 3 rejected records.
- Run 39, `hospital_b`: 1 rejected record.
- Run 40, `hospital_c`: 0 rejected records.

The totals also reconcile:

| Metric                             | Result |
| ---------------------------------- | ------ |
| Total rejected records             | 55     |
| Linked to ETL runs                 | 4      |
| Historical records without run IDs | 51     |

The 51 historical records retain their original data. The four new rejection records reference their corresponding ETL executions.

This confirms the foreign key, relationship persistence, and preservation of historical records.

Thanks for clarifying `requirements.txt`. Since you already pushed those dependency changes, we will leave the file untouched.

## **Final review before committing**

We now need to review the migration files and documentation changes. I also want to confirm Alembic still points to the expected database revision.

Run these commands from your project root:

```
python -m alembic current
git diff --check
git diff --stat
git status --short
```

Then inspect the migration files:

```
Get-Content alembic\env.py
Get-Content alembic\versions\cb83a997ea91_add_etl_run_relationship_to_rejected_.py
```

Finally, show the documentation changes:

```
git diff -- src/docs/MM.md
```

Send me the outputs. I will review the migration configuration, constraint naming, rollback operation, and documentation before giving you the final commit command.

Our proposed commit title is:

```
feat(audit): associate rejected records with ETL runs
```

We will include a detailed conventional commit description covering the migration, transactional persistence, audit linkage, and tests.

</details>

</details>

</details>

</details>

</details>

</details>

</details>

</details>

</details>

</details>

</details>

</details>

</details>

</details>

</details>

</details>

</details>

</details>

</details>

</details>

</details>

<details>
<summary>Sprint-29 Concl...</summary>
Your latest checks pass:

- Alembic reports `cb83a997ea91 (head)`.
- All 30 tests pass.
- `git diff --check` reports no issues.
- `alembic.ini` contains only a placeholder database URL, no credentials.
- Your updated database URL configuration works.
- `requirements.txt` is already pushed, so no dependency changes are needed.

I found one issue worth fixing before the commit.

## **The baseline migration needs a proper schema definition**

Your current baseline migration has empty `upgrade()` and `downgrade()` functions.

This works for your existing PostgreSQL database because you stamped it with:

```
python -m alembic stamp head
```

But consider a fresh installation. Someone cloning your repository and running:

```
python -m alembic upgrade head
```

would get an empty database schema. The baseline migration creates no tables, and the next migration expects `rejected_records` and `etl_runs` to exist.

We should make the baseline migration create the original three tables:

1. `patients`
2. `etl_runs`
3. `rejected_records`

The next migration will then add `etl_run_id` and its foreign key.

## **Step 1: Update the baseline migration**

Open:

`alembic/versions/8eca51f2ffad_baseline_existing_database_schema.py`

Replace the entire file with:

```
"""baseline existing database schemaRevision ID: 8eca51f2ffadRevises:Create Date: 2026-12-04 14:29:04.060501"""from typing import Sequence, Unionimport sqlalchemy as safrom alembic import oprevision: str = "8eca51f2ffad"down_revision: Union[str, Sequence[str], None] = Nonebranch_labels: Union[str, Sequence[str], None] = Nonedepends_on: Union[str, Sequence[str], None] = Nonedef upgrade() -> None:    """Create the initial database schema."""    op.create_table(        "patients",        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),        sa.Column("patient_id", sa.String(length=50), nullable=False),        sa.Column("full_name", sa.String(length=255), nullable=False),        sa.Column("gender", sa.String(length=20), nullable=False),        sa.Column("date_of_birth", sa.Date(), nullable=False),        sa.Column("phone_number", sa.String(length=20), nullable=False),        sa.Column("district", sa.String(length=100), nullable=False),        sa.PrimaryKeyConstraint("id"),        sa.UniqueConstraint("patient_id"),    )    op.create_table(        "etl_runs",        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),        sa.Column("source_system", sa.String(length=100), nullable=False),        sa.Column("source_file", sa.String(length=255), nullable=False),        sa.Column("status", sa.String(length=20), nullable=False),        sa.Column("extracted_records", sa.Integer(), nullable=False),        sa.Column("loaded_records", sa.Integer(), nullable=False),        sa.Column("duration_seconds", sa.Float(), nullable=False),        sa.Column("started_at", sa.DateTime(), nullable=False),        sa.Column("completed_at", sa.DateTime(), nullable=False),        sa.Column("error_message", sa.String(), nullable=True),        sa.PrimaryKeyConstraint("id"),    )    op.create_table(        "rejected_records",        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),        sa.Column("source_system", sa.String(length=100), nullable=False),        sa.Column("reason", sa.String(length=255), nullable=False),        sa.Column("payload", sa.JSON(), nullable=False),        sa.PrimaryKeyConstraint("id"),    )
```

Important: This change does not require resetting or recreating your existing database. Your database already records the baseline revision. Alembic will continue from the current revision and will not execute the baseline again.

## **Step 2: Verify the migration chain**

Run:

```
python -m alembic upgrade head
python -m alembic current
python -m alembic upgrade head --sql
```

The SQL output should contain the initial table definitions followed by the incremental `etl_run_id` changes.

Send me the output. We will then finish the migration review and prepare your conventional commit.

<details>
<summary>Next...</summary>
Excellent. Your migration chain now passes the key checks.

### **1. What the results confirm**

- `alembic upgrade head` completed without errors.
- Your existing database remains at revision `cb83a997ea91 (head)`.
- The baseline migration generates all three initial tables:
  - `patients`
  - `etl_runs`
  - `rejected_records`
- The second migration adds `etl_run_id`, its index, and the foreign key with `ON DELETE SET NULL`.
- The generated SQL includes the correct migration order.

Your migration setup now supports both existing and fresh databases.

**Important distinction:** Your current database was already stamped at the baseline revision. The successful offline SQL generation confirms the complete migration chain, but does not yet prove a fresh database migration works against a live PostgreSQL instance.

### **2. Final verification**

Run these commands:

```
python -m pytest -v
python -m alembic current
git diff --check
git status --short
git diff --stat
```

Share the outputs with me.

I will review the final working tree and migration files before we commit. We should preserve your existing database and avoid testing the migration by downgrading your current database.

### **3. Planned commit**

Once the final checks pass, use:

`feat(audit): associate rejected records with ETL runs`

The commit will cover:

- Alembic migration setup and initial schema.
- Rejected-record relationship with ETL runs.
- Rejection-to-execution traceability.
- ETL execution metrics and transaction handling.
- Failure auditing and rollback protection.
- Tests for the new audit behaviour.

We will commit only after the final review.

</details>

</details>

</details>

<br/><hr/><br/>

<details>
<summary><b>Sprint-30</b></summary>

Great. Sprint 29 is complete and committed as `eaa8599`. We can move into Sprint 30.

I recommend making the next sprint about **database lifecycle management and deployment readiness**.

Your project now has an Alembic migration chain, but the application startup still calls `create_database()` from `main.py`. We should review this before treating Alembic as the single authority for database schema changes.

## Sprint 30: Database lifecycle and deployment readiness

**Sprint objective**

Make database schema management predictable across development, testing, and fresh deployments.

### Planned tasks

| Step | Task                                                 | Expected result                                  |
| ---- | ---------------------------------------------------- | ------------------------------------------------ |
| 1    | Review database initialization                       | Understand current startup behaviour             |
| 2    | Remove automatic schema creation from normal startup | Alembic manages schema changes                   |
| 3    | Verify migration configuration                       | Consistent database settings                     |
| 4    | Test migrations against a separate empty database    | Fresh database builds successfully               |
| 5    | Verify existing database compatibility               | Existing patient and audit records remain intact |
| 6    | Update documentation                                 | Clear setup and migration instructions           |
| 7    | Run tests and commit                                 | Verified, documented milestone                   |

### Acceptance criteria

By the end of Sprint 30:

- Application startup does not silently create database tables.
- Alembic manages schema creation and changes.
- A fresh PostgreSQL database builds successfully through migrations.
- Existing database records remain intact.
- All automated tests pass.
- README instructions explain database setup and migration commands.

## Step 1: Inspect the current database initialization

Before changing code, let's establish exactly how your application initializes PostgreSQL.

Run these commands from your project root:

```
Get-Content main.py
```

```
Get-Content src/database/init_db.py
```

```
Get-Content src/database/connection.py
```

Share the complete outputs.

I will review the startup flow, database connection management, and schema initialization. Then we will implement Step 1 together without disrupting your existing database.

We will continue using the same workflow: one step at a time, explain the engineering decisions, write tests, verify the result, and finish each completed feature with a detailed conventional commit.

---

Yes. We should create a new feature branch for Sprint 30.

Your current branch, `feat/config-driven-pipeline-orchestration`, contains the completed Sprint 29 work. Keep its history intact. Since the latest commit is already pushed and your working tree is clean, create a new branch from the current commit.

## **1. Create the Sprint 30 branch**

I recommend:

`feat/database-lifecycle-management`

Run:

```
git switch -c feat/database-lifecycle-management
```

Verify:

```
git branch --show-current
git status
```

## **2. Initial code review**

Your current startup flow has one issue worth addressing.

In `main.py`:

```
from src.database.init_db import create_databasedef main():    create_database()
```

And in `src/database/init_db.py`:

```
def create_database():    """Create all database tables."""    Base.metadata.create_all(bind=engine)
```

`Base.metadata.create_all()` creates missing tables, but does not manage schema changes through your migration history.

Since Alembic now manages your schema, normal application startup should not automatically create tables.

Our target architecture:

**Alembic**

Creates and updates database schemas

**PostgreSQL**

Stores application data and ETL audit history

**ETL application**

Connects to the existing database and processes records

We will also review your connection URL construction. SQLAlchemy's `URL.create()` offers safer handling of database credentials containing special characters.

## **3. First action**

After creating the branch, run:

```
Get-ChildItem -Path src,tests -Recurse -File |
    Select-String -Pattern "create_database|create_all"
```

Share the output.

I want to identify every reference to `create_database()` and `Base.metadata.create_all()` before changing the initialization process. We will preserve anything required by your tests and avoid disrupting your existing PostgreSQL database.

---

Your search confirms the issue is isolated to the application startup code.

Here is what we found:

| Location                  | Finding                                  | Action                     |
| ------------------------- | ---------------------------------------- | -------------------------- |
| `main.py`                 | Imports and calls `create_database()`    | Remove both                |
| `src/database/init_db.py` | Calls `Base.metadata.create_all()`       | Retire this module         |
| `tests/`                  | No references found                      | No test changes needed yet |
| `src/docs/MM.md`          | Contains historical implementation notes | Preserve the history       |
| `__pycache__/`            | Contains generated Python bytecode       | Ignore                     |

We should make Alembic the only mechanism for managing database schemas.

## **Step 1: Confirm your feature branch**

Run:

```
git branch --show-current
git status --short
```

Expected branch:

```
feat/database-lifecycle-management
```

If you are on this branch and your working tree is clean, proceed.

## **Step 2: Update&#x20;**`main.py`

Replace the entire contents of:

`main.py`

with:

```
from pathlib import Pathfrom src.pipeline.orchestrator import ETLOrchestratordef main():    orchestrator = ETLOrchestrator(        config_path=Path("config/sources.yaml"),    )    results = orchestrator.run_all()    successful = sum(result.status == "SUCCESS" for result in results)    failed = sum(result.status == "FAILED" for result in results)    print("\nETL ORCHESTRATION SUMMARY")    print("=" * 50)    for result in results:        print(f"\nSource: {result.source_system}")        print(f"File: {result.source_file}")        print(f"Status: {result.status}")        print(f"Loaded records: {result.loaded_records}")        if result.error_message:            print(f"Error: {result.error_message}")    print("\n" + "=" * 50)    print(f"Total sources: {len(results)}")    print(f"Successful: {successful}")    print(f"Failed: {failed}")    print("=" * 50)if __name__ == "__main__":    main()
```

This removes automatic schema creation from application startup.

## **Step 3: Remove the obsolete initialization module**

Delete:

```
src/database/init_db.py
```

The project no longer needs `create_database()` because Alembic handles schema creation and updates.

Do not delete your existing PostgreSQL tables or records.

## **Step 4: Verify the changes**

Run:

```
Get-ChildItem -Path src,tests,main.py -Recurse -File |
    Where-Object { $_.FullName -notmatch "__pycache__" } |
    Select-String -Pattern "create_database|create_all"
```

Then:

```
python -m pytest -v
```

Share the outputs, including the branch verification.

We will review these results before moving to the next step. No commit yet.

---

<details>
<summary>Next</summary>
Good progress. The first Sprint 30 implementation step passes verification.

30 tests passed

### **1. Review results**

- You are working on `feat/database-lifecycle-management`.
- `main.py` no longer imports or calls `create_database()`.
- `src/database/init_db.py` has been deleted.
- No active application or test code references `create_database()` or `create_all()`.
- The remaining matches belong to `src/docs/MM.md`, which contains historical development notes.
- All 30 tests pass.

We should preserve those historical notes. They document how the project evolved.

### **2. One item to inspect before committing**

Your Git status also shows:

```
 M src/docs/MM.md
```

I don't want to include unrelated documentation changes without reviewing them.

Run:

```
git diff -- src/docs/MM.md
```

Also run:

```
git diff -- main.py src/database/init_db.py
```

### **3. Proposed conventional commit**

Once we review the documentation change, the implementation commit will be:

```
refactor(database): delegate schema management to Alembic
```

Commit description:

```
- Remove automatic database schema creation from application startup
- Remove the obsolete database initialization module
- Delegate schema creation and updates to Alembic
- Preserve existing database records and migration history
```

The application changes and all tests are successful. We only need to review the documentation diff before staging and committing.

<details>
<summary>Next...</summary>
Sprint 30, Step 1 completed

Your commit is successful.

- Commit: `95efe1d`
- Message: `refactor(database): delegate schema management to Alembic`
- Branch: `feat/database-lifecycle-management`
- Remote: Synchronized with origin.
- Working tree: Clean.

Your database schema now has a single management authority: Alembic.

## **Step 2: Improve database connection configuration**

Your current `src/database/connection.py` builds the database URL through string interpolation:

```
DATABASE_URL = (    f"postgresql://{settings.database_user}:"    f"{settings.database_password}@"    f"{settings.database_host}:"    f"{settings.database_port}/"    f"{settings.database_name}")
```

This approach has a weakness. Special characters in database usernames or passwords, such as `@`, `/`, `#`, and `:`, require URL encoding.

SQLAlchemy provides `URL.create()` to handle this safely.

### **First, inspect your configuration**

Please run:

```
Get-Content src/database/connection.py
```

And:

```
Get-Content src/config/settings.py
```

I want to inspect the settings types and current engine configuration before changing anything.

Our target implementation will use:

- `URL.create()` for safe connection URL construction.
- The existing application settings.
- The existing SQLAlchemy engine and session factory.
- Consistent connection configuration between Alembic and the application.

We will preserve your current PostgreSQL credentials and database.

No code changes yet.

---

Thanks. Your configuration is straightforward, and we have everything needed for this change.

Your `Settings` dataclass already provides the five connection parameters as typed values:

- Host: `str`
- Port: `int`
- Database name: `str`
- Username: `str`
- Password: `str`

We will leave `settings.py` unchanged.

The improvement belongs in `src/database/connection.py`. SQLAlchemy's `URL.create()` accepts each connection component separately, so passwords containing special URL characters won't break connection parsing.

## **Step 2: Update the database connection**

Open:

`src/database/connection.py`

Replace the entire file with:

```
from sqlalchemy import create_enginefrom sqlalchemy.engine import URLfrom sqlalchemy.orm import sessionmakerfrom src.config.settings import settingsDATABASE_URL = URL.create(    drivername="postgresql",    username=settings.database_user,    password=settings.database_password,    host=settings.database_host,    port=settings.database_port,    database=settings.database_name,)engine = create_engine(    DATABASE_URL,    echo=False,    future=True,)SessionLocal = sessionmaker(    bind=engine,    autoflush=False,    autocommit=False,)
```

### **Why this implementation?**

`URL.create()` accepts connection details separately.

For example, a password containing `@` won't be mistaken for the boundary between the password and hostname.

SQLAlchemy handles the necessary URL encoding internally.

We also preserve:

- Your existing PostgreSQL engine.
- Your `SessionLocal` factory.
- Your current session configuration.
- Your application settings.

Alembic already uses `URL.create()`, so both database connection paths follow the same approach.

## **Step 3: Verify the connection**

First, inspect the generated URL without exposing your password:

```
python -c "from src.database.connection import DATABASE_URL; print(DATABASE_URL.render_as_string(hide_password=True))"
```

Next, verify the actual PostgreSQL connection:

```
python -c "from sqlalchemy import text; from src.database.connection import engine; connection = engine.connect(); print(connection.execute(text('SELECT current_database(), current_user')).one()); connection.close()"
```

Then run the complete test suite:

```
python -m pytest -v
```

Finally:

```
git diff --check
git status --short
git diff -- src/database/connection.py
```

Share the outputs.

We will commit this step after confirming the connection and all tests pass.

---

Excellent. Step 2 passes all verification checks.

Verified

### **1. Verification results**

| Check                       | Result               |
| --------------------------- | -------------------- |
| SQLAlchemy URL construction | Passed               |
| Password masking            | Passed               |
| PostgreSQL connection       | Passed               |
| Database selected           | `healthcare_dw`      |
| Database user               | `postgres`           |
| Automated tests             | 30 passed            |
| Git whitespace check        | Clean                |
| Working tree changes        | Only `connection.py` |

Your connection now uses SQLAlchemy's structured URL construction. Both the application and Alembic follow the same approach.

### **2. Create the commit**

Stage the file:

```
git add src/database/connection.py
```

Use this conventional commit:

```

git commit -m "refactor(database): build connection URL with SQLAlchemy URL.create" `
  -m "Replace manual database URL interpolation with SQLAlchemy URL.create." `
  -m "Handle special characters in database credentials safely." `
  -m "Preserve the existing engine and session factory configuration." `
  -m "Keep database connection settings centralized in application settings."

```

Verify:

```
git status
git log -1 --oneline
```

### **3. Next step: Database migration testing**

After this commit, we will test migrations against a separate, empty PostgreSQL database.

This is important because generating offline SQL does not prove successful execution against a fresh database.

Our test will verify:

1. Alembic creates all three tables.
2. The `rejected_records.etl_run_id` column exists.
3. The foreign key and index exist.
4. The migration version reaches `cb83a997ea91`.
5. The existing `healthcare_dw` database stays untouched.

We will use a separate test database and never run destructive migration commands against your existing database.

---

<details>
<summary>Next</summary>
Step 2 committed

Your second Sprint 30 implementation step is complete.

- Commit: `95f5d06`
- Message: `refactor(database): build connection URL with SQLAlchemy URL.create`
- Branch: `feat/database-lifecycle-management`
- Working tree: Clean.
- Remote status: One commit ahead of origin.

### **1. Push your commit**

Run:

```
git push origin feat/database-lifecycle-management
```

### **2. Step 3: Test migrations against a fresh database**

Now we will verify the complete Alembic migration chain against a separate PostgreSQL database.

**Database isolation**

Existing database

Preserve

`healthcare_dw`

Migration test database

New database

`healthcare_dw_migration_test`

We will not modify or delete records in `healthcare_dw`.

### **Step 3.1: Check PostgreSQL access**

First, run:

```
psql -U postgres -d postgres -c "SELECT current_database(), current_user;"
```

If PostgreSQL requests a password, enter your PostgreSQL password.

Then check whether the proposed test database already exists:

```
psql -U postgres -d postgres -c "SELECT datname FROM pg_database WHERE datname = 'healthcare_dw_migration_test';"
```

Share both outputs.

Once we confirm PostgreSQL access and database availability, I will guide you through creating the isolated test database and running the migrations.

We will verify the tables, foreign key, index, and Alembic revision before declaring this step complete.

---

Great. PostgreSQL command-line access is working.

Your results confirm:

- PostgreSQL accepts connections using the `postgres` account.
- The maintenance database `postgres` is accessible.
- `healthcare_dw_migration_test` does not exist yet.
- Your existing `healthcare_dw` database remains separate.

We are ready to create an isolated migration test database.

## **Step 3.2: Create the test database**

Run this PowerShell command:

```
psql -U postgres -d postgres -c "CREATE DATABASE healthcare_dw_migration_test;"
```

Expected result:

```
CREATE DATABASE
```

This creates an empty database. It does not affect `healthcare_dw`.

## **Step 3.3: Point Alembic to the test database**

Your Alembic configuration reads database settings from environment variables. We will temporarily override only `DATABASE_NAME`.

In the same PowerShell session, run:

```
$env:DATABASE_NAME = "healthcare_dw_migration_test"
```

Confirm the selected database:

```
python -c "from src.database.connection import DATABASE_URL; print(DATABASE_URL.render_as_string(hide_password=True))"
```

Expected URL:

```
postgresql://postgres:***@localhost:5432/healthcare_dw_migration_test
```

Now execute the complete migration chain:

```
python -m alembic upgrade head
```

This should create the initial schema and apply the rejected-record relationship migration.

**Stop after this command and share the output.** We will inspect the actual PostgreSQL schema before proceeding.

Keep the temporary environment variable set until we finish verifying the test database.

---

<details>
<summary>Next...</summary>
Excellent. Both migrations executed successfully against a genuinely empty PostgreSQL database.

Fresh database migration passed

Your output confirms:

1. Alembic created the initial schema using revision `8eca51f2ffad`.
2. Alembic applied revision `cb83a997ea91`.
3. No migration errors occurred.

This is stronger evidence than offline SQL generation. We have now verified actual migration execution against PostgreSQL.

## **Step 3.4: Inspect the new database schema**

Keep this environment variable:

```
$env:DATABASE_NAME = "healthcare_dw_migration_test"
```

Run the following commands.

**1. Check the Alembic revision**

```
python -m alembic current
```

Expected:

```
cb83a997ea91 (head)
```

**2. List the tables**

```
psql -U postgres -d healthcare_dw_migration_test -c "\dt"
```

Expected tables:

- `alembic_version`
- `patients`
- `etl_runs`
- `rejected_records`

**3. Inspect the rejected records table**

```
psql -U postgres -d healthcare_dw_migration_test -c "\d rejected_records"
```

Verify these details:

- `etl_run_id` exists and allows NULL.
- `ix_rejected_records_etl_run_id` exists.
- `fk_rejected_records_etl_run_id_etl_runs` exists.
- The foreign key references `etl_runs(id)`.
- The deletion rule is `ON DELETE SET NULL`.

**4. Inspect the migration version**

```
psql -U postgres -d healthcare_dw_migration_test -c "SELECT * FROM alembic_version;"
```

Share all four outputs.

After confirming the schema, we will test whether the application itself processes data successfully against this fresh database. We will then restore your original database environment setting.

---

Fresh database migrations verified

Your fresh database test passed. The inspection confirms:

- Alembic reports `cb83a997ea91 (head)`.
- PostgreSQL created all four expected tables.
- `rejected_records.etl_run_id` is nullable.
- The foreign key references `etl_runs(id)` with `ON DELETE SET NULL`.
- The migration version table records `cb83a997ea91`.

The first `psql` attempt failed authentication, but your retry succeeded. No migration issue remains.

Next, let's verify the application runs against this fresh database. This confirms the migrated schema supports the ETL pipeline, not only table creation.

Your PowerShell session should still have `DATABASE_NAME` set to `healthcare_dw_migration_test`. Confirm before running the pipeline:

```
$env:DATABASE_NAME
```

Expected output:

```
healthcare_dw_migration_test
```

If correct, run:

```
python main.py
```

Share the complete output. We will check whether all three sources run successfully and whether the pipeline writes records into the fresh database. Do not remove the environment variable yet.

<hr/>

<details>
<summary>Next</summary>
ETL pipeline verified on fresh database

All three sources completed successfully against `healthcare_dw_migration_test`.

| Source     | Format | Extracted | Loaded |
| ---------- | ------ | --------- | ------ |
| hospital_a | CSV    | 4         | 1      |
| hospital_b | Excel  | 2         | 1      |
| hospital_c | JSON   | 1         | 1      |
| **Total**  |        | **7**     | **3**  |

The run confirms:

- Alembic-created tables support the application.
- CSV, Excel, and JSON extraction work.
- Validation and rejection handling execute.
- PostgreSQL accepts valid records.
- The orchestrator reports 3 successes and 0 failures.

The rejected rows are expected from your test data. Hospital A had duplicate patient IDs and an invalid phone number. Hospital B had an invalid phone number.

Next, let's verify the actual database records and audit history.

Run these commands:

```
psql -U postgres -d healthcare_dw_migration_test -c "SELECT COUNT(*) AS total_patients FROM patients;"

psql -U postgres -d healthcare_dw_migration_test -c "SELECT COUNT(*) AS total_etl_runs FROM etl_runs;"

psql -U postgres -d healthcare_dw_migration_test -c "SELECT COUNT(*) AS total_rejected_records FROM rejected_records;"

psql -U postgres -d healthcare_dw_migration_test -c "SELECT COUNT(*) AS linked_rejected_records FROM rejected_records WHERE etl_run_id IS NOT NULL;"
```

Expected results from this run:

- 3 patient records.
- 3 ETL run records.
- 3 rejected records.
- 3 rejected records linked to their ETL runs.

Share the outputs. Then we'll restore the original database setting and verify its existing records remain intact.

---

Fresh database ETL test passed

Your application successfully processed all three sources against `healthcare_dw_migration_test`.

The database results match the pipeline logs:

| Verification                  | Result |
| ----------------------------- | ------ |
| Successful sources            | 3      |
| Failed sources                | 0      |
| Patients loaded               | 3      |
| ETL runs recorded             | 3      |
| Rejected records              | 4      |
| Rejections linked to ETL runs | 4      |

This confirms several things:

1. Alembic builds the schema in a fresh PostgreSQL database.
2. The application runs against the migrated schema.
3. Patient records load successfully.
4. ETL audit records persist.
5. Rejected records retain their relationship with the originating ETL runs.

The fresh database migration and application integration tests have passed.

## **Next: Verify the original database remains intact**

We need to switch back to your original database and verify its existing records.

First, remove the temporary environment variable:

```
Remove-Item Env:DATABASE_NAME
```

Then confirm the connection URL:

```
python -c "from src.database.connection import DATABASE_URL; print(DATABASE_URL.render_as_string(hide_password=True))"
```

Expected database name:

```
healthcare_dw
```

Next, run these checks:

```
python -m alembic current

psql -U postgres -d healthcare_dw -c "SELECT COUNT(*) AS total_patients FROM patients;"

psql -U postgres -d healthcare_dw -c "SELECT COUNT(*) AS total_etl_runs FROM etl_runs;"

psql -U postgres -d healthcare_dw -c "SELECT COUNT(*) AS total_rejected_records FROM rejected_records;"
```

Share the outputs.

We will verify the original database still contains its records and its migration version remains at the latest revision.

---

<details>
<summary>Next...</summary>
Original database integrity verified

Your original database remains intact after the fresh-database test.

| Check            | Original database     |
| ---------------- | --------------------- |
| Database         | `healthcare_dw`       |
| Alembic revision | `cb83a997ea91 (head)` |
| Patients         | 4                     |
| ETL runs         | 40                    |
| Rejected records | 55                    |

These counts match the previously recorded state. The test database received its own three ETL runs and four rejected records. Your original database did not receive those test records.

This confirms fresh installation and existing-database compatibility, two key Sprint 30 acceptance criteria.

## **Next: Final regression checks**

Before closing Sprint 30, let's rerun the full test suite and inspect the Git working tree.

Run:

```
python -m pytest -v
```

Then:

```
git diff --check
git status -sb
```

Share all three outputs.

We need to confirm:

- All tests still pass after the database changes.
- No whitespace errors exist.
- The working tree contains only the expected changes.
- Whether commit `95f5d06` has been pushed to the remote branch.

Afterward, we will review the README migration instructions and complete the Sprint 30 documentation before deciding whether another commit is needed.

---

Regression checks passed

Your final checks are clean:

- 30 tests passed in 3.76 seconds.
- `git diff --check` reported no whitespace errors.
- `git status -sb` shows a clean working tree.
- Your local branch matches `origin/feat/database-lifecycle-management`. The earlier connection refactor commit has been pushed.

Sprint 30's database lifecycle implementation now passes both automated tests and live PostgreSQL checks.

## **Final Sprint 30 task: Documentation**

Before closing the sprint, let's verify your README explains how a developer sets up the database from scratch.

Please run:

```
Get-Content README.md
```

Share the output.

I will review the setup instructions for:

1. PostgreSQL installation and database creation.
2. Environment variable configuration.
3. Python dependency installation.
4. Alembic migration commands.
5. Running the ETL application after migrations.
6. The distinction between applying migrations and starting the application.

We will update only what is missing, preserve your existing documentation, rerun the relevant checks, and commit the completed documentation with a detailed Conventional Commit message.

---

I reviewed your README. The main setup instructions still use the old database initialization method:

```
from src.database.init_db import init_dbinit_db()
```

Sprint 30 removed `src/database/init_db.py`. Alembic now owns schema creation and upgrades.

There are also two documentation inconsistencies:

- The project structure still lists `src/database/init_db.py`.
- The environment example refers to `DATABASE_URL`, while your current settings use separate `DATABASE_HOST`, `DATABASE_PORT`, `DATABASE_NAME`, `DATABASE_USER`, and `DATABASE_PASSWORD` variables.

We should correct these before calling the README complete.&#x20;

Pasted text(3).txt

## **What else needs correction**

The README should document this sequence:

1. Clone the repository.
2. Create and activate a virtual environment.
3. Install dependencies.
4. Create the PostgreSQL database.
5. Configure `.env`.
6. Apply Alembic migrations with `python -m alembic upgrade head`.
7. Run the ETL pipeline with `python main.py`.

The application must not create tables automatically. Developers must apply migrations before running the pipeline.

Before editing, let's verify the exact configuration and migration files in your repository.

Run these commands from the project root:

```
Get-Content .env.example

Get-Content requirements.txt

Get-Content alembic.ini

Get-Content alembic\env.py

Get-ChildItem -Force | Select-Object Name, Mode
```

Share the outputs. I will use them to prepare accurate README changes, including the correct environment variables, migration commands, and project structure. We will preserve the rest of your existing README.

</details>

</details>

</details>

</details>

</details>

</details>

</details>

<br/><hr/><br/>

<details>
<summary><b>Sprint 31</b></summary>
Great. We'll continue with the same engineering workflow:

1. Define the sprint objectives and acceptance criteria.
2. Inspect the existing implementation before changing anything.
3. Break the work into small, verifiable steps.
4. Implement one step at a time.
5. Run relevant tests and verify actual behaviour.
6. Review the changes before committing.
7. Use detailed Conventional Commits.
8. Update `src/docs/MM.md` as we progress and keep the README aligned with implemented features.

## **Sprint 31: Pipeline Reliability and Observability**

Sprint 30 established reliable database lifecycle management. The next step is to improve how the pipeline handles failures, records execution details, and communicates operational results.

### **Proposed objectives**

| Area                 | Objective                                                   |
| -------------------- | ----------------------------------------------------------- |
| Structured logging   | Make logs consistent and useful for troubleshooting.        |
| Error handling       | Improve exception handling across pipeline stages.          |
| Retry mechanisms     | Handle transient database failures safely.                  |
| Execution reporting  | Provide clearer per-source and overall execution summaries. |
| Data quality metrics | Capture useful validation and rejection statistics.         |
| Integration testing  | Test important interactions with PostgreSQL.                |

### **Acceptance criteria**

By the end of Sprint 31:

- Pipeline failures provide useful diagnostic information.
- Transient database failures receive controlled retry attempts.
- Successful and failed source executions produce clear summaries.
- Data quality metrics are available for each execution.
- Integration tests verify critical database interactions.
- Existing functionality continues to pass all tests.
- Documentation reflects the actual implementation.

We will avoid introducing unnecessary complexity. Every feature must solve a specific reliability or observability problem.

## **Step 1: Inspect the current implementation**

Before choosing the first implementation task, I want to understand what your existing logging, monitoring, and pipeline components already support.

Run this command from your project root:

```
$files = @(
    "src/logging/logger.py",
    "src/monitoring/run_tracker.py",
    "src/monitoring/timer.py",
    "src/pipeline/context.py",
    "src/pipeline/etl_pipeline.py",
    "src/pipeline/orchestrator.py",
    "src/load/run_repository.py",
    "tests/test_run_tracker.py",
    "tests/test_etl_pipeline.py",
    "tests/test_orchestrator.py"
)

foreach ($file in $files) {
    Write-Output "`n========== $file =========="
    Get-Content $file
}
```

Share the output.

We will review the existing implementation, identify gaps, and agree on the first concrete task before modifying any code.

---

Yes. We should create a new feature branch for Sprint 31. Keeping each sprint's work isolated makes reviews, testing, and rollbacks easier.

Your Sprint 30 branch is already pushed and synchronized. We should preserve it.

### **1. Create the Sprint 31 branch**

Your current branch is:

`feat/database-lifecycle-management`

Create the next branch from your current, synchronized branch:

```
git switch -c feat/pipeline-reliability-observability
```

Verify:

```
git branch --show-current
git status -sb
```

Expected branch:

```
feat/pipeline-reliability-observability
```

### **2. Initial code review**

I reviewed the supplied implementation. A few areas deserve attention:

1. StageTimer does not record execution time when a stage raises an exception.
2. The orchestrator records individual source outcomes but does not produce a detailed aggregate summary.
3. Execution tracking already records successful and failed runs using separate database transactions.
4. The pipeline already continues processing other sources after one source fails.
5. Retry handling for transient database failures needs investigation.

These are useful foundations. We should improve existing components before introducing new abstractions.

### **3. First implementation task**

I suggest starting with execution timing and failure observability.

We will improve `StageTimer` so failed stages also record their execution duration. We will add focused tests before changing the pipeline.

First, create the branch and share the verification output. Then we'll begin implementation step by step.

---

Excellent. We have confirmed two things:

1. There is no dedicated test module for `StageTimer`.
2. The search found no references to `StageTimer` or its methods in the current `src` and `tests` files.

This gives us a clean opportunity to test the timer independently before integrating further improvements.

### **Step 1.2: Create dedicated timer tests**

Create a new file:

`tests/test_timer.py`

Add the following tests:

```
import pytestfrom src.monitoring.timer import StageTimerdef test_measure_records_successful_operation_duration(monkeypatch):    timer = StageTimer()    timestamps = iter([10.0, 12.5])    monkeypatch.setattr(        "src.monitoring.timer.perf_counter",        lambda: next(timestamps),    )    result = timer.measure("extraction", lambda: "data")    assert result == "data"    assert timer.timings["extraction"] == 2.5    assert timer.total_time == 2.5def test_measure_records_duration_when_operation_fails(monkeypatch):    timer = StageTimer()    timestamps = iter([10.0, 12.0])    monkeypatch.setattr(        "src.monitoring.timer.perf_counter",        lambda: next(timestamps),    )    def failing_operation():        raise ValueError("Extraction failed")    with pytest.raises(ValueError, match="Extraction failed"):        timer.measure("extraction", failing_operation)
```

### **Why these tests matter**

- Test 1 protects the existing successful execution behaviour.
- Test 2 verifies timing survives an exception.
- Test 3 verifies failed-stage timing appears in the execution summary.

We mock `perf_counter()` so tests use predictable durations rather than depending on machine speed.

### **Step 1.3: Run the tests**

Run:

```
python -m pytest tests/test_timer.py -v
```

At this point, the second and third tests should fail because the current implementation does not record timing after an exception.

Share the output. We will confirm the failure before modifying `timer.py`.

---

<details>
<summary>Next</summary>
Excellent. These failures confirm the exact defect we identified.

Expected test behaviour confirmed

- Successful operation test: passed.
- Failed operation timing test: failed because the timing dictionary remained empty.
- Failed stage summary test: failed because the summary showed `0.000 s`.

The original exceptions still propagate correctly. We need to preserve this behaviour.

### **Step 1.4: Update&#x20;**`src/monitoring/timer.py`

Replace the existing `measure()` method with:

```
    def measure(self, stage_name: str, operation):        """        Execute an operation and record its execution time.        Args:            stage_name: Name of the ETL stage.            operation: Callable representing the stage.        Returns:            Whatever the callable returns.        """        start = perf_counter()        try:            return operation()        finally:            elapsed = perf_counter() - start            self._timings[stage_name] = elapsed
```

### **Why this implementation works**

- `try` executes the operation.
- `return` preserves the original result when successful.
- `finally` executes whether the operation succeeds or raises an exception.
- The original exception propagates to the caller.
- The timing dictionary records the duration in both cases.

We also avoid duplicating timing logic.

### **Step 1.5: Verify the implementation**

First, run the dedicated tests:

```
python -m pytest tests/test_timer.py -v
```

Then run the entire test suite:

```
python -m pytest
```

Finally, check formatting and repository changes:

```
git diff --check
git status -sb
git diff -- src/monitoring/timer.py tests/test_timer.py
```

Share all outputs.

If everything passes, we'll review the changes and prepare a detailed Conventional Commit:

`fix(monitoring): record execution time for failed stages`

We will commit only after verification.

---

Excellent. Step 1 has passed verification.

33 tests passing

### **Verification results**

| Check                          | Result    |
| ------------------------------ | --------- |
| Dedicated timer tests          | 3 passed  |
| Full test suite                | 33 passed |
| `git diff --check`             | Passed    |
| Original exception propagation | Preserved |
| Failed-stage timing            | Verified  |
| Execution summary              | Verified  |

The diff also shows minor whitespace cleanup and a final newline in `timer.py`. These changes are harmless.

### **Step 1.6: Commit the implementation**

Let's commit the verified change.

Run:

```
git add src/monitoring/timer.py tests/test_timer.py

git commit -m "fix(monitoring): record execution time for failed stages" `
-m "Ensure stage durations are recorded regardless of operation outcome.

- Use try/finally to capture execution duration.
- Preserve successful operation return values.
- Preserve original exceptions and their propagation.
- Add dedicated tests for successful and failed operations.
- Verify failed-stage durations appear in execution summaries."
```

Then verify:

```
git status -sb
git log -1 --oneline --stat
```

Share the output.

### **What we have improved**

Your monitoring component now captures execution time even when an ETL stage fails.

This matters because failure duration helps distinguish between stages that fail immediately and stages that consume substantial processing time before failing.

After confirming the commit, we'll move to the next Sprint 31 task.

---

Excellent. Step 1 is committed and pushed successfully.

Step 1 complete

Commit: `7ec53b2 fix(monitoring): record execution time for failed stages`

Your Git status confirms:

- Working tree clean.
- Local branch synchronized with GitHub.
- Both `timer.py` and `test_timer.py` included in the commit.

We now have 33 passing tests.

Now we move to Step 2: Integrating execution timing into the ETL pipeline.

There is one important point from our earlier inspection. The search found no references to `StageTimer` in `src` or `tests`.

Our first improvement works and has dedicated tests, but the pipeline does not yet use the timer. We should address this so the improvement has practical value.

### **Step 2.1: Inspect the integration points**

Please run:

```
$files = @(
    "src/pipeline/etl_pipeline.py",
    "src/pipeline/orchestrator.py",
    "src/pipeline/context.py",
    "src/logging/logger.py",
    "tests/test_etl_pipeline.py",
    "tests/test_orchestrator.py"
)

foreach ($file in $files) {
    Write-Output "`n========== $file =========="
    Get-Content $file
}
```

Share the complete output.

We will examine how the pipeline currently measures execution duration, reports failures, and logs stage information.

Then we will decide where `StageTimer` belongs without duplicating existing timing or disrupting ETL run tracking.

As before, one implementation step, automated tests, full verification, and a detailed Conventional Commit before moving forward.

---

I've reviewed the supplied source files and tests. We have an important finding.

### **Step 2 review: Timing is already integrated**

Your `ETLPipeline` already uses `StageTimer` through `PipelineContext`.

The following stages are timed:

1. Extraction
2. Profiling
3. Transformation
4. Validation
5. Loading

For example:

```
dataframe = context.timer.measure(    "Extraction",    lambda: self._extract(source, source_type),)
```

The pipeline also stores the total measured duration in its `ETLRun` record and prints the timing summary after successful execution.

My earlier conclusion that the timer was not integrated was incorrect. The search command returned no matches because the earlier search occurred before the integration code was available in the inspected output. We should work from the current implementation.

### **Existing reliability strengths**

| Component        | Current behaviour                                      |
| ---------------- | ------------------------------------------------------ |
| PipelineContext  | Creates a separate timer per execution.                |
| ETLPipeline      | Measures five processing stages.                       |
| Failure handling | Rolls back the primary transaction.                    |
| Failure auditing | Uses an independent database session.                  |
| Orchestrator     | Continues processing after individual source failures. |
| ETLRun           | Stores total execution duration.                       |

There is no need to redesign these components.

### **Step 2: Improve failure-path observability**

One gap remains.

Your successful pipeline logs the timing summary:

```
logger.info("\n%s", context.timer.summary())
```

But the exception handler does not.

Now that `StageTimer` records failed-stage durations, we should expose those measurements in failure logs too.

This gives you useful information when an extraction, transformation, validation, or loading operation fails.

### **Step 2.1: Add a regression test**

Open:

`tests/test_etl_pipeline.py`

Add this test at the end:

```
def test_failed_pipeline_logs_execution_timing_summary(monkeypatch):    primary_session = MagicMock()    audit_session = MagicMock()    primary_context = MagicMock()    primary_context.__enter__.return_value = primary_session    audit_context = MagicMock()    audit_context.__enter__.return_value = audit_session    session_factory = MagicMock(        side_effect=[primary_context, audit_context]    )    monkeypatch.setattr(        "src.pipeline.etl_pipeline.SessionLocal",        session_factory,    )    timestamps = iter([10.0, 12.5])    monkeypatch.setattr(        "src.monitoring.timer.perf_counter",        lambda: next(timestamps),    )    logger_mock = MagicMock()    monkeypatch.setattr(        "src.pipeline.etl_pipeline.logger",        logger_mock,    )    pipeline = ETLPipeline()    pipeline._extract = MagicMock(        side_effect=RuntimeError("Extraction failed")    )    with pytest.raises(RuntimeError, match="Extraction failed"):        pipeline.run(            source=Path("patients.csv"),            source_system="hospital_a",            source_type="csv",        )    timing_calls = [        call_args        for call_args in logger_mock.info.call_args_list        if call_args.args and call_args.args[0] == "\n%s"    ]    assert len(timing_calls) == 1    assert "Extraction" in timing_calls[0].args[1]    assert "2.500 s" in timing_calls[0].args[1]    assert "Total" in timing_calls[0].args[1]
```

### **Step 2.2: Confirm the test fails first**

Run:

```
python -m pytest tests/test_etl_pipeline.py::test_failed_pipeline_logs_execution_timing_summary -v
```

Expected result: the test fails because the exception handler currently does not log the timing summary.

Share the output. Then we'll make the smallest possible production-code change in `src/pipeline/etl_pipeline.py`.

We'll keep the original exception handling and independent failure-audit transaction intact.

---

The test failed for the expected reason. The pipeline re-raises the extraction error, but the exception handler does not log the timing summary.

Your regression test is working as intended. It also confirms the failure occurs before the proposed implementation change.

## **Step 2.1: Log timing summaries on failure**

Open `src/pipeline/etl_pipeline.py`.

Find the exception handler inside `ETLPipeline.run()`:

```
except Exception as error:    context.session.rollback()    logger.exception("Pipeline execution failed")    try:        ...
```

Add one logging statement immediately after `logger.exception()`:

```
except Exception as error:    context.session.rollback()    logger.exception("Pipeline execution failed")    logger.info("\n%s", context.timer.summary())    try:        ...
```

This placement matters:

- `StageTimer.measure()` records the failed stage duration in its `finally` block.
- The exception handler runs after the timer records the duration.
- The summary gets logged before the separate failure-audit operation.
- The original exception still propagates unchanged.

Save the file, then run the focused test:

```
python -m pytest tests/test_etl_pipeline.py::test_failed_pipeline_logs_execution_timing_summary -v
```

Expected result:

```
1 passed
```

Share the output. Once the focused test passes, we will run the complete pipeline test module and then the full test suite before preparing the commit.

---

Focused test passed

The failure-path timing log now works. The test confirms the pipeline logs the failed extraction stage, its 2.5-second duration, and the total execution time.

Next, verify the existing pipeline tests to check for regressions.

Run:

```
python -m pytest tests/test_etl_pipeline.py -v
```

Please share the complete output. We will address any failures before running the full test suite.

---

7/7 pipeline tests passed

All existing pipeline tests pass alongside the new regression test. This confirms the change preserves:

- Failure-record persistence.
- Independent failure auditing.
- Original exception propagation.
- Rejected-record transaction handling.
- ETL run relationships.
- Failed-stage timing logs.

## **Next: Run the full test suite**

From the project root, execute:

```
python -m pytest -v
```

Share the complete result. If all tests pass, we will inspect the final diff, update `src/docs/MM.md`, and prepare the Conventional Commit for Step 2.

---

<details>
<summary>Next</summary>
Sprint 31, Step 2 complete
Your commit is successful and pushed.

Commit: 1ca7024

Message: fix(pipeline): log stage timings after execution failures

Verification:
- 34 tests passed.
- git diff --check passed.
- Working tree is clean.
- Local branch matches the remote branch.
- No pending changes.
Sprint 31 progress
Step	Area	Status
1	Record failed-stage execution duration	Complete
2	Log timing summaries after pipeline failures	Complete
3	Next reliability improvement	Pending

Next: Review orchestrator execution reporting
Our next focus is src/pipeline/orchestrator.py.

We previously identified an observability gap. The orchestrator logs how many sources it processed, but does not provide an aggregate summary of successful sources, failed sources, and total loaded records.

Before changing anything, let's inspect the current implementation and tests.

Run:
Get-Content src/pipeline/orchestrator.py
Get-Content tests/test_orchestrator.py


Share both outputs.

We will review the current behaviour, define the expected reporting contract, and write regression tests before implementing the improvement.

---

The orchestrator review confirms an observability gap.

Your current implementation already handles individual source outcomes correctly:

- Records each source as `SUCCESS` or `FAILED`.
- Tracks loaded record counts for successful sources.
- Captures error messages for failed sources.
- Continues processing after a source failure.
- Returns a list of `SourceRunResult` objects.

The missing piece is the final aggregate execution report.

## **Step 3: Multi-source execution summary**

I recommend adding these metrics to the final orchestration log:

| Metric               | Meaning                                         |
| -------------------- | ----------------------------------------------- |
| Total sources        | Number of configured sources                    |
| Successful sources   | Sources with `SUCCESS` status                   |
| Failed sources       | Sources with `FAILED` status                    |
| Total loaded records | Sum of records loaded across successful sources |

For example, given three sources with two successes and one failure:

```
============================================================
MULTI-SOURCE ETL EXECUTION SUMMARY
============================================================
Total sources       : 3
Successful sources  : 2
Failed sources      : 1
Total loaded records: 3
============================================================
```

The summary should use the returned `SourceRunResult` objects as its source of truth. We should preserve the current return type and per-source error handling.

We will implement this as a reporting improvement, not a change to pipeline execution.

Before touching the production code, let's add a regression test for a mixed execution result. This verifies both success and failure accounting.

## **Step 3.1: Add the regression test**

Open `tests/test_orchestrator.py` and append:

```
def test_orchestrator_logs_execution_summary(monkeypatch, tmp_path):    config_path = create_test_config(tmp_path)    pipeline = MagicMock()    pipeline.run.side_effect = [        pd.DataFrame({"patient_id": ["001", "002"]}),        RuntimeError("Hospital B extraction failed"),        pd.DataFrame({"patient_id": ["003"]}),    ]    logger_mock = MagicMock()    monkeypatch.setattr(        "src.pipeline.orchestrator.logger",        logger_mock,    )    orchestrator = ETLOrchestrator(        config_path=config_path,        pipeline=pipeline,    )    results = orchestrator.run_all()    assert len(results) == 3    summary_calls = [        call        for call in logger_mock.info.call_args_list        if call.args and call.args[0] == "\n%s"    ]    assert len(summary_calls) == 1    summary = summary_calls[0].args[1]
```

### **Run the new test**

```
python -m pytest tests/test_orchestrator.py::test_orchestrator_logs_execution_summary -v
```

Expected result at this stage: the test fails because the orchestrator does not yet log an aggregate summary.

Share the output. After confirming the expected failure, we will implement the reporting logic in `src/pipeline/orchestrator.py`.

---

The regression test failed for the expected reason. The orchestrator processes all three sources, but no aggregate summary gets logged.

## **Step 3.2: Implement aggregate execution reporting**

Open `src/pipeline/orchestrator.py`.

Inside `run_all()`, find the existing final logging block:

```
logger.info(    "Multi-source ETL orchestration completed. Processed %s sources.",    len(results),)return results
```

Replace it with:

```
successful_sources = sum(    result.status == "SUCCESS"    for result in results)failed_sources = sum(    result.status == "FAILED"    for result in results)total_loaded_records = sum(    result.loaded_records    for result in results)summary = "\n".join(    [        "=" * 60,        "MULTI-SOURCE ETL EXECUTION SUMMARY",        "=" * 60,        f"{'Total sources':<22}: {len(results)}",        f"{'Successful sources':<22}: {successful_sources}",        f"{'Failed sources':<22}: {failed_sources}",        f"{'Total loaded records':<22}: {total_loaded_records}",        "=" * 60,    ])logger.info("\n%s", summary)return results
```

### **Why this implementation?**

1. It calculates metrics from the final source results.
2. It counts successful and failed sources separately.
3. It sums loaded records across all sources.
4. It handles an empty source configuration without special cases.
5. It preserves the existing `list[SourceRunResult]` return contract.

The summary remains informational. A failed source does not prevent the orchestrator from processing the remaining sources.

### **Verify the implementation**

First, run the new regression test:

```
python -m pytest tests/test_orchestrator.py::test_orchestrator_logs_execution_summary -v
```

Expected result: `1 passed`.

Share the output before we proceed to the existing orchestrator tests.

---

The summary logic works. The test exposed a formatting mismatch.

Your current implementation uses a field width of 22 characters. The test expects 20 characters, based on the longest label, `Total loaded records`.

Let's keep the report compact and align every colon consistently.

## **Step 3.2.1: Correct the summary alignment**

In `src/pipeline/orchestrator.py`, change all four formatting expressions from:

```
f"{'Total sources':<22}: {len(results)}",f"{'Successful sources':<22}: {successful_sources}",f"{'Failed sources':<22}: {failed_sources}",f"{'Total loaded records':<22}: {total_loaded_records}",
```

To:

```
f"{'Total sources':<20}: {len(results)}",f"{'Successful sources':<20}: {successful_sources}",f"{'Failed sources':<20}: {failed_sources}",f"{'Total loaded records':<20}: {total_loaded_records}",
```

This aligns the report labels using the longest label as the field width.

Save the file and rerun:

```
python -m pytest tests/test_orchestrator.py::test_orchestrator_logs_execution_summary -v
```

Share the result. We will continue once the regression test passes.

---

The diff is clean, and the implementation is correct. I spotted one small presentation detail before committing.

The summary currently lacks its closing separator. The example report included one, so let's keep the output consistent.

## **Step 3.4.1: Complete the summary formatting**

In `src/pipeline/orchestrator.py`, add this entry at the end of the `summary` list:

```
"=" * 60,
```

Your complete summary block should look like this:

```
summary = "\n".join(    [        "=" * 60,        "MULTI-SOURCE ETL EXECUTION SUMMARY",        "=" * 60,        f"{'Total sources':<20}: {len(results)}",        f"{'Successful sources':<20}: {successful_sources}",        f"{'Failed sources':<20}: {failed_sources}",        f"{'Total loaded records':<20}: {total_loaded_records}",        "=" * 60,    ])
```

Also add this assertion to `test_orchestrator_logs_execution_summary`:

```
assert summary.endswith("=" * 60)
```

This verifies the closing separator.

Then rerun:

```
python -m pytest tests/test_orchestrator.py -v
python -m pytest -v
git diff --check
```

Share the results. After verification, we will commit Step 3.

---

<details>
<summary>Next</summary>

Push confirmed

Your Sprint 31 Step 3 is complete.

The branch is now synchronized with the remote repository:

```
feat/pipeline-reliability-observability
```

Your latest commit is:

```
66de9e5 feat(orchestrator): add multi-source execution summary
```

The working tree is clean. No pending commits remain.

## **Next: Sprint 31, Step 4**

I suggest we inspect the existing data quality profiling and validation components before adding new metrics.

Please run these commands in PowerShell:

```
Get-Content src/profiling/profiler.py
Get-Content src/validate/report.py
Get-Content src/validate/result.py
```

Share the output. We will review the current implementation, identify gaps, and agree on one focused improvement before changing code.

---

Good. The existing code gives us a clear starting point. We should extend the current profiling system rather than introduce a separate metrics framework.

## **1. What the current implementation provides**

`DataProfiler` already captures five useful dataset characteristics:

- Total rows and columns.
- Column names.
- Data types.
- Missing values per column.
- Duplicate rows.

`ValidationReport` logs validation rule counts.

`ValidationResult` stores:

- Valid records.
- Invalid records.
- Validation counts.
- Individual validation issues.

## **2. The gap to address**

The profiler currently returns metrics but does not produce a consolidated data quality summary.

For better observability, I want us to examine how profiling and validation results flow through the ETL pipeline. We should establish where to report metrics without duplicating existing calculations.

## **3. Inspect the integration points**

Run these commands:

```
Get-Content src/pipeline/etl_pipeline.py
```

```
Get-Content src/profiling/profiler.py
```

```
Get-Content tests/test_etl_pipeline.py
```

Then locate all profiler and validation report references:

```
Get-ChildItem src,tests -Recurse -File |
    Select-String -Pattern "DataProfiler|\.profile\(|ValidationReport|ValidationResult"
```

Share the outputs.

Our next implementation should give each source a useful data quality summary, including missing values, duplicate rows, valid records, rejected records, and validation issue counts. We will first confirm which metrics the existing pipeline already calculates.

---

The pipeline review shows an important gap.

Your profiler already calculates dataset-level metrics, but the pipeline discards the returned `DatasetProfile`. The `_profile()` method logs the object and returns nothing.

Your validation stage provides more useful information:

- `valid_data` contains accepted records.
- `invalid_data` contains rejected records.
- `report` contains validation rule counts.
- `issues` contains individual validation issues.

The pipeline also knows the extracted and loaded record counts through `PipelineContext`.

This gives us enough existing information to build a meaningful per-source data quality report without introducing another profiling dependency.&#x20;

Pasted text(8).txt

Pasted text(8).txt



## **Proposed Step 4: Per-source data quality reporting**

I recommend one consolidated report for each ETL execution.

| Metric                    | Source                      |
| ------------------------- | --------------------------- |
| Extracted records         | `context.extracted_records` |
| Missing values per column | `DatasetProfile`            |
| Duplicate rows            | `DatasetProfile`            |
| Valid records             | `validation.valid_data`     |
| Rejected records          | `validation.invalid_data`   |
| Validation issue counts   | `validation.report`         |

One design decision matters: profiling happens before transformation, while validation happens after transformation. We should preserve this distinction so the report describes the correct processing stage.

## **Before implementation**

I want to inspect three more components:

```
Get-Content src/pipeline/context.py
Get-Content src/validate/validator.py
Get-Content src/validate/issue.py
```

Also inspect the existing profiler tests:

```
Get-Content tests/test_profiler.py
```

Share the output.

Then we will define the report structure, write regression tests first, implement the change, run the full suite, and commit the verified step.

---

Excellent. We now understand how validation works and where the metrics come from.

## **1. Important findings**

### **PipelineContext**

The context currently tracks:

- `extracted_records`
- `loaded_records`
- Execution timings
- ETL run tracking
- Database session

It does not store profiling or validation results. We do not need to add fields to the context if we generate the report directly inside the pipeline.

### **DataValidator**

Your validator runs five rules:

1. Patient ID
2. Duplicate patient ID
3. Gender
4. Date of birth
5. Phone number

It combines their failure masks to separate valid and invalid records.

One important distinction: a single record might fail multiple rules. Therefore, total validation issues and rejected records are different metrics.

### **Profiler tests**

`tests/test_profiler.py` does not exist. We will create it.

## **2. Agreed implementation design**

I recommend introducing a dedicated `DataQualityReport` class.

Proposed location:

```
src/profiling/report.py
```

Its responsibility will be to log a consolidated report containing:

| Metric            | Description                          |
| ----------------- | ------------------------------------ |
| Extracted rows    | Records received from the source     |
| Columns           | Number of dataset columns            |
| Missing values    | Missing values grouped by column     |
| Duplicate rows    | Exact duplicate rows detected        |
| Valid records     | Records passing all validation rules |
| Rejected records  | Records failing at least one rule    |
| Validation issues | Failures grouped by validation rule  |

We will retain the existing `ValidationReport.log()` method. It already serves a separate purpose.

## **3. First implementation step: Add profiler tests**

Before modifying production code, let's establish test coverage for the profiler.

Create this file:

```
tests/test_profiler.py
```

Add the following tests:

```
import pandas as pdfrom src.profiling.profiler import DataProfilerdef test_profile_returns_correct_dataset_dimensions():    dataframe = pd.DataFrame(        {            "patient_id": ["P001", "P002", "P003"],            "gender": ["M", "F", "M"],        }    )    profile = DataProfiler().profile(dataframe)    assert profile.rows == 3    assert profile.columns == 2def test_profile_returns_column_names_and_data_types():    dataframe = pd.DataFrame(        {            "patient_id": ["P001", "P002"],            "age": [25, 30],        }    )    profile = DataProfiler().profile(dataframe)    assert profile.column_names == ["patient_id", "age"]    assert profile.data_types == {        "patient_id": "object",        "age": "int64",    }
```

## **4. Run the focused tests**

```
python -m pytest tests/test_profiler.py -v
```

All five tests should pass against your existing profiler.

Share the output before we proceed. We will then implement the consolidated report using the existing profiling and validation results.

---

Good catch. Four tests passed. One exposed a difference in your current Python and pandas environment.

Your Python 3.14 environment infers string columns as `str`, rather than `object`.

Our test assumed the older pandas behaviour. The profiler correctly reports the actual DataFrame dtype.

We should fix the test, not the production code. The profiler's responsibility is to report the dtype pandas provides, not force a particular dtype representation.

## **Step 1: Correct the test**

Open:

```
tests/test_profiler.py
```

Replace this assertion:

```
assert profile.data_types == {    "patient_id": "object",    "age": "int64",}
```

With:

```
assert profile.data_types == {    column: str(dtype)    for column, dtype in dataframe.dtypes.items()}
```

This verifies the profiler's output against the actual DataFrame dtypes.

## **Step 2: Run the focused tests again**

```
python -m pytest tests/test_profiler.py -v
```

Expected result:

```
5 passed
```

Share the output. We will then run the full test suite before committing this test-coverage step.

---

Push verified

Your branch is now synchronized with origin:

```
feat/pipeline-reliability-observability
```

The working tree is clean.

### **Sprint 31 progress**

| Step | Work                                          | Status               |
| ---- | --------------------------------------------- | -------------------- |
| 1    | Record failed-stage execution time            | Committed            |
| 2    | Log timing summaries after failures           | Committed            |
| 3    | Aggregate multi-source execution summary      | Committed            |
| 4    | Add DataProfiler test coverage                | Committed and pushed |
| 5    | Implement consolidated data quality reporting | Next                 |

### **Step 5: Understand the reporting design**

Before changing code, let's establish the metrics and their sources.

| Metric                     | Source                               |
| -------------------------- | ------------------------------------ |
| Extracted rows             | `DatasetProfile.rows`                |
| Number of columns          | `DatasetProfile.columns`             |
| Missing values per column  | `DatasetProfile.missing_values`      |
| Duplicate rows             | `DatasetProfile.duplicate_rows`      |
| Valid records              | `len(ValidationResult.valid_data)`   |
| Rejected records           | `len(ValidationResult.invalid_data)` |
| Validation issues per rule | `ValidationResult.report`            |

One important distinction: validation issue counts and rejected record counts are different. A single record might fail multiple validation rules.

I propose a dedicated `DataQualityReport` class in:

```
src/profiling/report.py
```

The ETL pipeline will pass the profiling and validation results to this class. This keeps reporting separate from extraction, transformation, and validation logic.

### **First, inspect the current pipeline**

Please share the current contents of:

```
Get-Content src/pipeline/etl_pipeline.py
Get-Content src/profiling/profiler.py
Get-Content src/validate/result.py
Get-Content src/validate/report.py
```

We will use your current implementation to design the reporting interface and write regression tests before changing production code.

---

<details>
<summary>Next</summary>

The current implementation gives us a clean place to add data quality reporting without changing the existing validation rules or database schema.

I recommend keeping the responsibilities separate:

- `DataProfiler` measures the extracted dataset.
- `DataValidator` identifies invalid records and validation issues.
- `DataQualityReport` combines both results into one readable report.
- `ETLPipeline` coordinates the process.

One important detail in your pipeline: profiling happens before transformation, while validation happens after transformation. We should preserve this distinction in the report.

The report will show:

| Metric            | Meaning                                      |
| ----------------- | -------------------------------------------- |
| Source system     | Hospital or data source being processed      |
| Extracted records | Rows received from extraction                |
| Columns           | Number of extracted columns                  |
| Missing values    | Missing values grouped by column             |
| Duplicate rows    | Exact duplicate rows in extracted data       |
| Valid records     | Records passing validation                   |
| Rejected records  | Records failing at least one validation rule |
| Validation issues | Failures grouped by validation rule          |

Validation issues and rejected records will have separate totals because one record might fail several rules.

### **Step 5.1: Write tests for DataQualityReport**

We will start with the reporting class in isolation. No production code changes yet.

Create:

```
tests/test_data_quality_report.py
```

Add the following tests:

```
import loggingfrom unittest.mock import patchimport pandas as pdfrom src.profiling.profiler import DataProfilerfrom src.validate.result import ValidationResultfrom src.profiling.report import DataQualityReportdef test_report_logs_dataset_and_validation_metrics():    dataframe = pd.DataFrame(        {            "patient_id": ["P001", "P002", None, "P004"],            "gender": ["M", "F", "M", "M"],        }    )    profile = DataProfiler().profile(dataframe)    validation = ValidationResult(        valid_data=dataframe.iloc[[0, 1]].copy(),        invalid_data=dataframe.iloc[[2, 3]].copy(),        report={            "missing_patient_id": 1,            "invalid_gender": 1,        },        issues=[],    )    with patch("src.profiling.report.logger.info") as mock_info:        DataQualityReport.log(            source_system="hospital_a",            profile=profile,            validation=validation,        )    logged_messages = [        " ".join(str(argument) for argument in call.args)        for call in mock_info.call_args_list    ]    report_text = "\n".join(logged_messages)    assert "DATA QUALITY REPORT" in report_text    assert "hospital_a" in report_text    assert "Extracted records" in report_text    assert "4" in report_text    assert "Missing values" in report_text    assert "patient_id" in report_text    assert "Duplicate rows" in report_text    assert "Valid records" in report_text    assert "Rejected records" in report_text    assert "Validation issues" in report_text    assert "missing_patient_id" in report_text    assert "invalid_gender" in report_textdef test_report_distinguishes_rejected_records_from_validation_issues():    dataframe = pd.DataFrame(        {
```

The first test checks whether the report includes the required metrics. The second protects the distinction between rejected records and total validation failures.

Note: `logging` is not needed in this test file. Remove the `import logging` line if your editor flags it as unused.

### **Run the tests**

```
python -m pytest tests/test_data_quality_report.py -v
```

The tests should fail initially because `src/profiling/report.py` does not exist. This is the expected test-first result.

Share the output. We will then review the test design before implementing the reporting class.

---

This error is expected at this stage. It does not indicate a problem with the test logic.

The traceback shows:

```
ModuleNotFoundError: No module named 'src.profiling.report'
```

Your test imports `DataQualityReport` from `src.profiling.report`, but the production module does not exist yet.

This is the expected red phase of test-driven development. We write the tests first, confirm they fail, then implement the functionality.

### **What we have confirmed**

- Pytest found `tests/test_data_quality_report.py`.
- Test collection started.
- Import failed because `src/profiling/report.py` has not been created.
- No production code has changed yet.

### **Next step: Review the test file**

Before implementing the report, share its contents:

```
Get-Content tests/test_data_quality_report.py
```

I want to verify the expected report structure, metrics, and logging behaviour before we create `src/profiling/report.py`.

We will keep the implementation separate from `DataProfiler` and preserve the existing `ValidationReport` behaviour.

---

The tests define a good reporting boundary. `DataQualityReport` will receive three inputs:

- `source_system`, to identify the hospital.
- `DatasetProfile`, to report extraction-time data characteristics.
- `ValidationResult`, to report validation outcomes.

The report will distinguish two important measurements:

- Rejected records: number of rows in `validation.invalid_data`.
- Validation issues: total number of rule failures in `validation.report`.

For example, two rejected records with three validation failures should appear as two rejected records and three validation issues.

One detail in the current tests: they check whether metric names and values appear in the log output. They do not yet verify exact formatting. We will preserve that flexibility.

### **Step 1: Create&#x20;**`src/profiling/report.py`

Create a new file:

```
src/profiling/report.py
```

Add the following implementation:

```
from src.logging.logger import loggerfrom src.profiling.profiler import DatasetProfilefrom src.validate.result import ValidationResultclass DataQualityReport:    """Logs consolidated dataset profiling and validation metrics."""    @staticmethod    def log(        source_system: str,        profile: DatasetProfile,        validation: ValidationResult,    ) -> None:        validation_issues = sum(validation.report.values())        report_lines = [            "=" * 60,            "DATA QUALITY REPORT",            "=" * 60,            f"Source system       : {source_system}",            f"Extracted records   : {profile.rows}",            f"Number of columns   : {profile.columns}",            "",            "Missing values:",        ]        for column, count in profile.missing_values.items():            report_lines.append(f"  {column}: {count}")        report_lines.extend(            [                f"Duplicate rows      : {profile.duplicate_rows}",                f"Valid records       : {len(validation.valid_data)}",                f"Rejected records    : {len(validation.invalid_data)}",                f"Validation issues   : {validation_issues}",                "",                "Validation issues by rule:",            ]        )        for rule, count in validation.report.items():            report_lines.append(f"  {rule}: {count}")        report_lines.append("=" * 60)        for line in report_lines:            logger.info("%s", line)
```

### **Understanding the implementation**

1. `validation_issues` sums all rule failure counts. One record failing two rules contributes two issues.
2. `profile.missing_values` provides missing-value counts for each column.
3. `len(validation.invalid_data)` gives the number of rejected rows.
4. `len(validation.valid_data)` gives the number of valid rows.
5. The report logs each line separately. This keeps the output readable and makes individual metrics easy to find.

### **Step 2: Run the focused tests**

Save the new file, then run:

```
python -m pytest tests/test_data_quality_report.py -v
```

Share the complete output.

We will verify both tests before integrating the report into `ETLPipeline`. Do not modify `etl_pipeline.py` yet.

---

Both focused tests pass. The new `DataQualityReport` implementation meets the current test expectations.

2 tests passed

We have verified:

- Source identification.
- Extracted record count.
- Missing values by column.
- Duplicate row count.
- Valid and rejected record counts.
- Validation issue totals and per-rule counts.
- Separate counting of rejected records and validation issues.

Next, we need to connect the report to the ETL pipeline. We should do this with a regression test first.

### **Step 2: Prepare pipeline integration**

Currently, `_profile()` logs the profile but returns nothing. We need it to return `DatasetProfile` so `run()` can pass the result to `DataQualityReport`.

The intended flow:

```
Extraction
    |
Profiling, retain DatasetProfile
    |
Transformation
    |
Validation, retain ValidationResult
    |
DataQualityReport
    |
Save rejected records and load valid records
```

We will preserve the existing validation report and ETL database behaviour.

Before writing the regression test, please share the existing pipeline tests:

```
Get-Content tests/test_etl_pipeline.py
```

I want to follow your current mocking and test conventions rather than introduce a different testing pattern.

---

The existing tests use `MagicMock` effectively for pipeline dependencies. We will follow the same pattern.

### **Step 3: Add a pipeline integration regression test**

Open:

```
tests/test_etl_pipeline.py
```

Add the following imports:

```
from src.profiling.profiler import DataProfiler
```

Actually, for this integration test, we do not need to import `DataProfiler`. We will use a mock profile object.

Add this test at the end of the file:

```
def test_pipeline_logs_data_quality_report(monkeypatch):    primary_session = MagicMock()    session_context = MagicMock()    session_context.__enter__.return_value = primary_session    monkeypatch.setattr(        "src.pipeline.etl_pipeline.SessionLocal",        MagicMock(return_value=session_context),    )    pipeline = ETLPipeline()    dataframe = pd.DataFrame(        {"patient_id": ["P001"]},    )    profile = MagicMock()    validation = SimpleNamespace(        valid_data=dataframe,        invalid_data=pd.DataFrame(),        report={"missing_patient_id": 0},        issues=[],    )    pipeline._extract = MagicMock(return_value=dataframe)    pipeline._profile = MagicMock(return_value=profile)    pipeline._transform = MagicMock(return_value=dataframe)    pipeline._validate = MagicMock(return_value=validation)    pipeline._load = MagicMock()    etl_run = MagicMock()    etl_run.id = 73
```

This test verifies the full integration contract:

- The pipeline retains the profile returned by `_profile()`.
- The pipeline retains the validation result.
- The report receives the correct source system.
- The report receives the exact profile and validation objects.

### **Step 4: Run the regression test**

```
python -m pytest tests/test_etl_pipeline.py::test_pipeline_logs_data_quality_report -v
```

Expected result: the test fails because `DataQualityReport` has not yet been imported or integrated into `ETLPipeline`.

Share the output. We will then implement the smallest production-code change needed to pass the test.

---

Good. The regression test fails because `ETLPipeline` does not yet expose `DataQualityReport`.

This confirms the integration test reaches the expected missing dependency. We will now make two small production changes.

### **Step 4: Integrate the report into&#x20;**`ETLPipeline`

Open:

```
src/pipeline/etl_pipeline.py
```

Change 1. Add this import alongside the other profiling imports:

```
from src.profiling.report import DataQualityReport
```

Change 2. Modify `_profile()` to return the generated profile.

Replace:

```
def _profile(self, dataframe):    """Generate dataset profile."""    profile = self.profiler.profile(dataframe)    logger.info(        "Dataset Profile: %s",        profile,    )
```

With:

```
def _profile(self, dataframe):    """Generate dataset profile."""    profile = self.profiler.profile(dataframe)    logger.info(        "Dataset Profile: %s",        profile,    )    return profile
```

Why return the profile?

Previously, `_profile()` generated and logged the profile, then discarded the result. Returning it allows the pipeline to reuse the same profiling data without profiling the DataFrame twice.

Change 3. Find this section inside `run()`:

```
context.timer.measure(    "Profiling",    lambda: self._profile(dataframe),)
```

Replace it with:

```
profile = context.timer.measure(    "Profiling",    lambda: self._profile(dataframe),)
```

The pipeline now retains the profile.

Change 4. Immediately after the validation section:

```
validation = context.timer.measure(    "Validation",    lambda: self._validate(dataframe),)
```

Add:

```
DataQualityReport.log(    source_system=source_system,    profile=profile,    validation=validation,)
```

The report now runs after validation and before database persistence.

### **Step 5: Run the focused integration test**

Save the file and run:

```
python -m pytest tests/test_etl_pipeline.py::test_pipeline_logs_data_quality_report -v
```

Share the output.

Do not commit yet. We still need to test the existing pipeline behaviour and run the full suite.

---

The pipeline integration test now passes.

1 test passed

This confirms the pipeline:

- Captures the profile returned by `_profile()`.
- Retains the validation result.
- Sends both results and the source identifier to `DataQualityReport`.
- Calls the report after validation.

The report integration is working in the isolated test. Next, we need to check for regressions in the existing pipeline tests.

### **Step 6: Run all pipeline tests**

Execute:

```
python -m pytest tests/test_etl_pipeline.py tests/test_data_quality_report.py -v
```

This checks:

- Data quality report generation.
- Successful pipeline execution.
- Failure auditing and rollback.
- Rejected-record persistence.
- ETL run flushing before rejection persistence.
- Execution timing logs.

Share the complete output. If all tests pass, we will run the full test suite.

---

The two failures reveal an important test-fixture issue, not a defect in the report implementation.

Both existing tests create simplified validation objects using `SimpleNamespace`. Those objects contain:

```
valid_datainvalid_dataissues
```

The new report also expects:

```
validation.report
```

A real `ValidationResult` always contains this field. The test fixtures need to reflect the updated interface.

### **Step 7: Update the two test fixtures**

Open:

```
tests/test_etl_pipeline.py
```

Find `test_pipeline_flushes_etl_run_before_saving_rejected_records`.

Change its validation fixture to:

```
validation = SimpleNamespace(    valid_data=dataframe,    invalid_data=pd.DataFrame(),    report={},    issues=[],)
```

Now find `test_pipeline_rolls_back_rejections_when_loading_fails`.

Make the same change:

```
validation = SimpleNamespace(    valid_data=dataframe,    invalid_data=pd.DataFrame(),    report={},    issues=[],)
```

### **Why this is the correct fix**

We should not weaken `DataQualityReport` by making `validation.report` optional.

The report depends on validation metrics. A missing report indicates an incomplete validation result.

Updating the fixtures preserves the production contract and keeps the tests representative of `ValidationResult`.

### **Step 8: Rerun the affected tests**

```
python -m pytest tests/test_etl_pipeline.py tests/test_data_quality_report.py -v
```

Share the output. We will proceed to the full suite once all ten tests pass.

---

All 10 focused tests now pass.

10 tests passed

The updated fixtures now match the `ValidationResult` interface. The pipeline also preserves its existing database behaviour:

- ETL run flushes before rejected-record persistence.
- Loading failures trigger rollback.
- Failure audit records still persist.
- Data quality reporting runs after validation.

The integration is ready for full-suite regression testing.

### **Step 9: Run the complete test suite**

Execute:

```
python -m pytest -v
```

Share the complete result, including the final test count.

If all tests pass, we will review the changes, inspect the live ETL output, and prepare the Conventional Commit for this implementation step.

---

The implementation looks structurally sound.

Review results:

- `DataQualityReport` separates rejected records from validation issues. This distinction is correct because one rejected row might trigger multiple validation rules.
- The report includes profiling metrics and per-rule validation counts.
- The pipeline captures the profiling result and passes it to the report.
- The report runs after validation and before database persistence.
- Existing pipeline fixtures now include the required `report` field.
- `git diff --check` passes.
- All 43 tests pass.

One improvement before committing: strengthen the second report test. Its current assertions check only whether metric labels appear. They do not verify the actual counts.

In `tests/test_data_quality_report.py`, inside `test_report_distinguishes_rejected_records_from_validation_issues`, add these assertions:

```
assert "Rejected records    : 2" in report_textassert "Validation issues   : 3" in report_textassert "missing_patient_id: 1" in report_textassert "invalid_gender: 2" in report_text
```

These assertions verify the key distinction directly:

- Rejected records: 2
- Validation issues: 3

Run the focused tests:

```
python -m pytest tests/test_data_quality_report.py -v
```

Share the result. Then we'll run the full suite once more and prepare the commit for Step 5.

<details>
<summary>Next</summary>

Sprint 31, Step 5 is complete.

Your verification confirms:

- 43 tests passed.
- Commit `abd63f4` was created successfully.
- The commit was pushed to `origin/feat/pipeline-reliability-observability`.
- Local and remote branches are synchronized.
- Working tree is clean.

The consolidated data quality report now forms part of each ETL pipeline execution. It reports profiling metrics, valid and rejected records, and validation issues by rule.

Let's move to the next Sprint 31 item: controlled retries for transient database failures.

Before implementation, we need to understand the current database persistence flow. Retrying database operations without respecting transaction boundaries risks duplicate writes or failed sessions.

### **Step 6: Inspect database retry requirements**

Please run these commands:

```
Get-Content src/load/loader.py
Get-Content src/load/repository.py
Get-Content src/load/run_repository.py
```

Also check whether retry logic or database exception handling already exists:

```
Get-ChildItem src -Recurse -Filter *.py |
    Select-String -Pattern "retry|OperationalError|DBAPIError|IntegrityError|commit|rollback"
```

Share the output.

We'll use the existing architecture to decide:

1. Which database operations need retries.
2. Which exceptions qualify as transient.
3. How to handle failed transactions between attempts.
4. How to test retry limits and recovery.

We'll implement one focused change, test it, review it, and commit it before moving forward.

---

The inspection reveals an important design detail.

Your patient repository performs a PostgreSQL upsert through `session.execute()`. It does not commit independently. The pipeline controls the transaction and commits after the loading and audit operations.

This is the right boundary to consider when designing retries.

A retry must account for SQLAlchemy's transaction state. After a database error, the current transaction often requires a rollback before another attempt. We should avoid retrying the entire pipeline because extraction, transformation, validation, and audit persistence have different failure characteristics.

### **Step 6.1: Inspect transaction boundaries**

Please share these files:

```
Get-Content src/pipeline/etl_pipeline.py
Get-Content src/database/connection.py
Get-Content src/pipeline/context.py
```

Also inspect the existing pipeline tests:

```
Get-Content tests/test_etl_pipeline.py
```

I want to establish:

- Where the database transaction begins and ends.
- Which operations share the same session.
- How the pipeline records failed runs.
- Whether a retry would affect rejected-record persistence.
- How existing tests mock database sessions.

After reviewing these, we'll choose a retry strategy with controlled attempts, explicit exception handling, and tests for both successful recovery and exhausted retries.

---

The transaction flow is now clear. There is one important design decision before we implement retries.

### **What your current pipeline does**

Your main ETL transaction includes:

1. Creating the successful ETL run record.
2. Flushing the run to obtain its database ID.
3. Saving rejected records.
4. Upserting valid patient records.
5. Updating the ETL run status.
6. Committing the transaction.

If any operation fails, the pipeline rolls back the entire transaction. It then uses a separate session to record the failed run.

This preserves consistency between patient records, rejected records, and ETL execution history.

### **Recommended retry design**

I recommend a dedicated database retry utility rather than placing retry loops inside `ETLPipeline`.

The utility should:

- Retry only transient database errors.
- Use SQLAlchemy's `OperationalError` and selected `DBAPIError` cases.
- Roll back the session after each failed attempt.
- Use a configurable maximum attempt count.
- Apply exponential backoff between attempts.
- Re-raise the original exception after exhausting retries.

One important distinction: we should not retry every `OperationalError` blindly. Connection failures and temporary database unavailability deserve retries. Invalid SQL, integrity violations, and programming errors do not.

We should also retry the complete transaction, not an isolated SQL statement after a transaction failure. PostgreSQL transactions enter an aborted state after many database errors.

### **Step 6.2: Inspect the current configuration structure**

Before introducing retry settings, let's inspect how your project manages configuration.

Run:

```
Get-Content src/config/settings.py
Get-Content src/config/loader.py
Get-Content .env.example
Get-Content requirements.txt
```

I want to determine whether retry settings belong in your existing application settings or in a dedicated database configuration.

We'll keep the first implementation focused and independently testable.

---

Your configuration is straightforward. We already have a central `Settings` dataclass, so database retry parameters belong there.

I recommend three settings:

| Setting               | Default | Purpose                                          |
| --------------------- | ------- | ------------------------------------------------ |
| `DB_MAX_RETRIES`      | 3       | Maximum retry attempts after the initial attempt |
| `DB_RETRY_BASE_DELAY` | 1.0     | Initial delay in seconds                         |
| `DB_RETRY_MAX_DELAY`  | 8.0     | Maximum delay between attempts                   |

We'll use exponential backoff:

- Attempt 1 fails, wait 1 second.
- Attempt 2 fails, wait 2 seconds.
- Attempt 3 fails, wait 4 seconds.
- Stop after the configured retry limit.

One correction to the earlier design: the retry utility should wrap the complete database transaction. It should not retry individual statements using a session whose transaction has failed.

### **Step 6.3: Add retry settings**

Open:

```
src/config/settings.py
```

Update the `Settings` dataclass and its initialization as follows.

```
from dataclasses import dataclassfrom dotenv import load_dotenvimport osload_dotenv()@dataclass(frozen=True)class Settings:    database_host: str    database_port: int    database_name: str    database_user: str    database_password: str    db_max_retries: int    db_retry_base_delay: float    db_retry_max_delay: floatsettings = Settings(    database_host=os.getenv("DATABASE_HOST", "localhost"),    database_port=int(os.getenv("DATABASE_PORT", 5432)),    database_name=os.getenv("DATABASE_NAME", "healthcare_dw"),    database_user=os.getenv("DATABASE_USER", "postgres"),    database_password=os.getenv("DATABASE_PASSWORD", ""),    db_max_retries=int(os.getenv("DB_MAX_RETRIES", 3)),    db_retry_base_delay=float(os.getenv("DB_RETRY_BASE_DELAY", 1.0)),    db_retry_max_delay=float(os.getenv("DB_RETRY_MAX_DELAY", 8.0)),)
```

Then update `.env.example` by adding:

```
# Database retry configuration
DB_MAX_RETRIES=3
DB_RETRY_BASE_DELAY=1.0
DB_RETRY_MAX_DELAY=8.0
```

These settings will remain configurable without changing application code.

### **Verify this step**

Run:

```
python -c "from src.config.settings import settings; print(settings.db_max_retries, settings.db_retry_base_delay, settings.db_retry_max_delay)"
```

Expected output with default settings:

```
3 1.0 8.0
```

Also run:

```
python -m pytest tests/test_config_loader.py -v
```

Share both outputs.

We won't implement the retry utility until these settings load correctly.

---

The diff is clean and the changes are limited to the intended configuration files.

I noticed two small improvements before committing:

1. Both files lack a final newline. Add one to each file.
2. We should add dedicated tests for the new settings. The existing six tests cover source configuration, not database retry configuration.

### **Step 6.3.1: Add settings tests**

Create:

```
tests/test_settings.py
```

Add these tests:

```
import importlibimport src.config.settings as settings_moduledef test_settings_load_database_retry_defaults(monkeypatch):    monkeypatch.delenv("DB_MAX_RETRIES", raising=False)    monkeypatch.delenv("DB_RETRY_BASE_DELAY", raising=False)    monkeypatch.delenv("DB_RETRY_MAX_DELAY", raising=False)    module = importlib.reload(settings_module)    assert module.settings.db_max_retries == 3    assert module.settings.db_retry_base_delay == 1.0    assert module.settings.db_retry_max_delay == 8.0def test_settings_load_custom_database_retry_values(monkeypatch):    monkeypatch.setenv("DB_MAX_RETRIES", "5")    monkeypatch.setenv("DB_RETRY_BASE_DELAY", "0.5")    monkeypatch.setenv("DB_RETRY_MAX_DELAY", "10.0")    module = importlib.reload(settings_module)    assert module.settings.db_max_retries == 5    assert module.settings.db_retry_base_delay == 0.5    assert module.settings.db_retry_max_delay == 10.0
```

These tests verify both default and environment-provided values.

Run:

```
python -m pytest tests/test_settings.py -v
```

Share the result. Afterward, we'll run the full suite and review the final changes before committing.

Suggested commit once verified:

`feat(config): add configurable database retry settings`

This keeps configuration work separate from the retry implementation.

---

Both settings tests pass. The default values and custom environment values load correctly.

Before moving to the retry implementation, we should address one test-isolation issue.

Your second test reloads `src.config.settings` with custom values. After the test finishes, the module-level `settings` object still holds those values. Other tests might then use the wrong retry configuration.

### **Step 6.3.1: Restore settings after each test**

In `tests/test_settings.py`, add this fixture:

```
import pytest@pytest.fixture(autouse=True)def restore_settings_module(monkeypatch):    yield    monkeypatch.undo()    importlib.reload(settings_module)
```

Keep your two existing tests unchanged.

This fixture:

1. Runs automatically for both tests.
2. Restores environment variables after each test.
3. Reloads the settings module using the restored environment.
4. Prevents custom test values from leaking into other tests.

Now run:

```
python -m pytest tests/test_settings.py -v
python -m pytest -v
```

Share both outputs. We will verify the full suite before moving to the retry implementation.

---

<details>
<summary>Next</summary>
Step 6.3 complete

Commit `5e1ef57` is confirmed. Your branch is clean and synchronized with the remote.

### **Step 6.4: Inspect the database transaction lifecycle**

Before implementing retries, we need to understand exactly where the pipeline creates, commits, rolls back, and closes database sessions.

Please run:

```
Get-Content src/pipeline/etl_pipeline.py
Get-Content src/pipeline/context.py
Get-Content src/database/connection.py
```

Share all three outputs.

Our design goals:

1. Retry transient database failures only.
2. Create a fresh SQLAlchemy session for each attempt.
3. Keep rejected records, patient upserts, and ETL run records within one atomic transaction.
4. Preserve independent failure auditing.
5. Avoid repeating extraction, transformation, and validation.

We will design the retry boundary before changing implementation code.

---

I've reviewed all three files. The current transaction structure gives us a clear place to introduce retries without repeating the ETL processing stages.

### **Step 6.4.1: Transaction lifecycle assessment**

Your current pipeline follows this sequence:

**1. Data processing**

Extraction → Profiling → Transformation → Validation

**2. Database transaction**

Create ETL run → Flush → Save rejected records → Load valid records → Update run → Commit

**3. Failure handling**

Rollback → Open independent session → Record failed ETL run → Re-raise error

The important observation: all database writes already belong to one transaction. We should preserve this.

### **Proposed retry architecture**

I recommend the following changes:

1. Run extraction, profiling, transformation, and validation once.
2. Move the complete database persistence operation into a dedicated method.
3. Execute this method through a retry mechanism.
4. Create a new SQLAlchemy session for every attempt.
5. Roll back and close a failed session before retrying.
6. Retry only recognized transient database errors.
7. Preserve the independent failure-audit session after retries are exhausted.

We'll use exponential backoff with your configured limits:

| Attempt         | Delay     |
| --------------- | --------- |
| Initial attempt | 0 seconds |
| Retry 1         | 1 second  |
| Retry 2         | 2 seconds |
| Retry 3         | 4 seconds |

The maximum delay setting will cap the calculated delay.

We should also distinguish transient connection failures and deadlocks from permanent errors such as invalid credentials, constraint violations, and malformed SQL.

### **Step 6.4.2: Inspect existing pipeline tests**

Before changing the pipeline, I want to understand its existing test fixtures and mocked sessions. This refactor affects several tests.

Run:

```
Get-Content tests/test_etl_pipeline.py
Get-Content requirements.txt
```

Share both outputs.

We'll then define the retry utility's interface and its tests before integrating it into `ETLPipeline`.

---

The existing tests confirm an important design constraint: your pipeline currently uses one session for its entire database transaction, while failure auditing uses a separate session.

We should preserve both behaviours.

### **Step 6.4.3: Define the retry utility**

I recommend separating retry logic from pipeline orchestration.

Create:

```
src/database/retry.py
```

The utility will accept a database operation as a callable. The pipeline will supply an operation which creates and manages a fresh session.

This separation gives us three benefits:

- Retry logic remains independent of ETL business logic.
- We can test retry behaviour without connecting to PostgreSQL.
- Every attempt gets a fresh session and transaction.

### **Retry policy**

We'll classify these PostgreSQL failures as transient:

| Failure                                     | Retry? |
| ------------------------------------------- | ------ |
| Invalidated database connection             | Yes    |
| Connection-related SQLSTATE class `08`      | Yes    |
| Serialization failure `40001`               | Yes    |
| Deadlock `40P01`                            | Yes    |
| Database shutdown `57P01`, `57P02`, `57P03` | Yes    |
| Integrity violation                         | No     |
| Invalid SQL or programming error            | No     |
| Authentication failure                      | No     |

We'll use SQLAlchemy's `DBAPIError` as the exception boundary. We won't retry every database exception.

### **Step 6.4.4: Implement the retry utility**

Create `src/database/retry.py` with:

```
import timefrom collections.abc import Callablefrom typing import TypeVarfrom sqlalchemy.exc import DBAPIErrorfrom src.config.settings import settingsfrom src.logging.logger import loggerT = TypeVar("T")TRANSIENT_SQLSTATE_CODES = {    "40001",  # Serialization failure    "40P01",  # Deadlock detected    "55P03",  # Lock not available    "57P01",  # Admin shutdown    "57P02",  # Crash shutdown    "57P03",  # Cannot connect now}def is_transient_database_error(error: DBAPIError) -> bool:    """Determine whether a database error is safe to retry."""    if error.connection_invalidated:        return True    original_error = error.orig    sqlstate = getattr(original_error, "pgcode", None)    if sqlstate is None:        sqlstate = getattr(original_error, "sqlstate", None)    if sqlstate is None:
```

### **Important design detail**

`execute_with_retry()` does not create or reuse database sessions. The operation supplied by the caller must create a fresh session for every invocation.

This prevents retries from reusing an invalidated or failed transaction.

### **Stop here**

Do not integrate this utility into `ETLPipeline` yet.

Once you've created the file, run:

```
Get-Content src/database/retry.py
python -m py_compile src/database/retry.py
```

Share the output. Next, we'll write focused tests for transient error classification, permanent errors, retry limits, and exponential backoff.

---

The retry utility compiles successfully. The implementation also follows the intended separation between retry orchestration and session management.

One important detail before testing: `connection_invalidated=True` triggers a retry regardless of SQLSTATE. This is appropriate for invalidated connections, while other errors require an explicitly recognized PostgreSQL SQLSTATE.

### **Step 6.4.5: Add retry utility tests**

Create:

```
tests/test_database_retry.py
```

Add these tests:

```
from unittest.mock import MagicMock, callimport pytestfrom sqlalchemy.exc import DBAPIErrorfrom src.database.retry import (    execute_with_retry,    is_transient_database_error,)def make_database_error(    sqlstate=None,    connection_invalidated=False,):    original_error = Exception("Database operation failed")    if sqlstate:        original_error.pgcode = sqlstate    return DBAPIError(        statement="SELECT 1",        params={},        orig=original_error,        connection_invalidated=connection_invalidated,    )@pytest.mark.parametrize(    "sqlstate",    [        "08006",        "40001",        "40P01",        "55P03",
```

Run the focused tests:

```
python -m pytest tests/test_database_retry.py -v
```

Share the results. We will correct any failures before integrating the retry utility into the pipeline.

---

All 20 retry tests pass.

The tests cover:

- Transient PostgreSQL error classification.
- Permanent error classification.
- Invalidated connections.
- Successful retry after a transient failure.
- Exponential backoff.
- Maximum delay enforcement.
- Retry exhaustion.
- Invalid retry configuration.

The retry utility has passed its focused tests. Next, we need to check for regressions across the existing ETL project.

### **Step 6.4.6: Run the full test suite**

Run:

```
python -m pytest -v
git diff --check
git status --short
```

Share the output.

If the full suite passes, we'll review and commit the standalone retry utility before integrating it into the pipeline.

Next, we'll integrate retries around the complete persistence transaction. Each attempt will receive a fresh session and context, while reusing the already processed and validated DataFrame. This preserves transaction atomicity and avoids repeating extraction or validation.

---

Step 6.4 is committed and pushed.

- Commit: `5c1de0b feat(database): add transient failure retry utility`
- Branch: `feat/pipeline-reliability-observability`
- Working tree: clean
- Local branch and remote branch: synchronized

The retry utility now has 20 focused tests. The full suite previously passed all 65 tests.

Next, we need to integrate retries into the ETL persistence transaction without repeating extraction, profiling, transformation, or validation.

### **Sprint 31, Step 6.5: Prepare the persistence integration**

Before changing the pipeline, let's inspect how timing and run tracking work. These details determine how we preserve execution metrics across retry attempts.

Run:

```
Get-Content src/monitoring/timer.py
Get-Content src/monitoring/run_tracker.py
```

Share both outputs.

I’ll use them to define the retry boundary and session lifecycle before we modify `etl_pipeline.py`. Each retry must use a fresh database session while preserving the original ETL execution context.

---

The two components confirm how we should handle retries.

1. `StageTimer` stores one duration per stage name. A repeated measurement overwrites the previous duration.
2. `ETLRunTracker` stores the original start time. Reusing the tracker preserves the true start time across attempts.
3. A fresh `PipelineContext` per attempt should share the original timer and tracker. It should also carry the original extracted-record count.
4. Each attempt should start with `loaded_records = 0`. Only a successful transaction should commit the final loaded count.

One important detail: the retry must wrap the complete persistence transaction. This includes creating the ETL run, saving rejected records, loading valid records, updating the run, and committing. A failed attempt must roll back before another attempt starts.

### **Step 6.5.1: Inspect the current pipeline**

Before editing, let's review the complete pipeline and its context definition.

Run:

```
Get-Content src/pipeline/etl_pipeline.py
Get-Content src/pipeline/context.py
```

Also show the current pipeline tests:

```
Get-Content tests/test_etl_pipeline.py
```

Share the outputs. We’ll use the existing method structure and tests to make a focused change. I want to preserve the current failure-audit behaviour and avoid repeating the ETL processing stages during retries.

---

The pipeline structure is clear. We should separate persistence from orchestration before introducing retries.

I recommend a two-stage refactor:

- First, extract the existing database transaction into a dedicated `_persist()` method. Keep current behaviour unchanged.
- Then, wrap `_persist()` with `execute_with_retry()` and give every attempt a fresh session.

This keeps the retry logic small and makes transaction boundaries easier to test.

### **Step 6.5.2: Extract the persistence transaction**

Open:

```
src/pipeline/etl_pipeline.py
```

Add the following method inside `ETLPipeline`, immediately after `_save_pipeline_run()`:

```
    def _persist(        self,        validation,        source: Path,        source_system: str,        context: PipelineContext,    ) -> None:        """Persist one ETL execution in a single database transaction."""        # Create the ETL run before persisting rejected records.        run = self._save_pipeline_run(            context=context,            source=source,            source_system=source_system,            status="SUCCESS",        )        # Execute INSERT to obtain the generated ETL run ID.        context.session.flush()        # Associate rejected records with this execution.        self._save_rejected_records(            validation=validation,            source_system=source_system,            etl_run_id=run.id,            context=context,        )        context.timer.measure(            "Loading",            lambda: self._load(                validation.valid_data,                context,            ),        )        context.loaded_records = len(validation.valid_data)        context.tracker.complete(            run=run,            loaded=context.loaded_records,            duration=context.timer.total_time,        )        context.session.commit()
```

Next, inside `run()`, find the existing persistence block beginning with:

```
# Create the ETL run before persisting rejected records.
```

Replace the entire block, through `context.session.commit()`, with:

```
self._persist(    validation=validation,    source=source,    source_system=source_system,    context=context,)
```

Do not change the exception handler yet. We want to verify this refactoring independently before changing session management.

### **Verify**

Run:

```
python -m pytest tests/test_etl_pipeline.py -v
```

Share the output. We should preserve all eight existing pipeline tests before moving to retry integration.

---

<details>
<summary>Next</summary>

The persistence refactoring is committed and pushed.

- Commit: `8a62ec6 refactor(pipeline): isolate database persistence transaction`
- Branch: `feat/pipeline-reliability-observability`
- Working tree: clean
- Local and remote branches: synchronized

Next, we’ll integrate retries around `_persist()`. Each attempt will receive a new SQLAlchemy session. The original ETL stages will run once.

### **Sprint 31, Step 6.6: Integrate database retries**

We need one more structural adjustment before adding the retry wrapper.

Currently, `run()` opens a database session before extraction. If we keep this structure, the original session stays open while retry attempts create new sessions. We should avoid holding an unused connection throughout ETL processing.

The target structure is:

1. Create the shared execution context with its timer and tracker.
2. Run extraction, profiling, transformation, and validation once.
3. Call `execute_with_retry()` around database persistence.
4. Open a fresh session inside each retry attempt.
5. Roll back a failed attempt before retrying.
6. After retries are exhausted, record the failure using a separate audit session.

The timer and tracker will be shared across attempts. Each attempt will get a new `PipelineContext` with its own session and a fresh loaded-record count.

### **Step 6.6.1: Check context usage**

Before changing the session lifecycle, run:

```
Get-Content src/pipeline/context.py
Get-Content src/database/retry.py
```

Then search for all `PipelineContext` constructions:

```
Get-ChildItem src,tests -Recurse -Filter *.py |
    Select-String -Pattern "PipelineContext\("
```

Share the output.

This will help us update the context safely without breaking other parts of the pipeline or its tests.

---

Good. `PipelineContext` is instantiated in only one place in the application. This gives us room to adjust session ownership without affecting other modules.

One design decision: we should preserve the shared timer and tracker, but create a new context for each database attempt. The original context will no longer need a database session.

### **Step 6.6.2: Make the session optional in PipelineContext**

Open:

```
src/pipeline/context.py
```

Replace the existing class with:

```
from dataclasses import dataclass, fieldfrom sqlalchemy.orm import Sessionfrom src.monitoring.run_tracker import ETLRunTrackerfrom src.monitoring.timer import StageTimer@dataclassclass PipelineContext:    """Shared resources for one ETL execution."""    session: Session | None = None    timer: StageTimer = field(default_factory=StageTimer)    tracker: ETLRunTracker = field(default_factory=ETLRunTracker)    extracted_records: int = 0    loaded_records: int = 0
```

Why this change?

- The main ETL execution context needs timing, tracking, and extraction metrics.
- Database sessions belong to individual persistence attempts.
- Optional sessions let us create the original context without opening a database connection.
- Each retry gets a separate context with its own session.

We will also add a guard in `_persist()` later so database operations never run without a session.

### **Verify this change**

Run:

```
python -m pytest tests/test_etl_pipeline.py -v
python -m pytest tests/test_run_tracker.py tests/test_timer.py -v
git diff --check
```

Share the results. Do not commit yet. We still need to integrate the retry lifecycle and update the affected tests.

---

All 13 focused tests pass. `git diff --check` is clean.

The optional session change has not broken the existing tests. We can now move to the actual retry integration.

### **Step 6.6.3: Update the persistence method**

Open `src/pipeline/etl_pipeline.py`.

First, add these imports:

```
from src.database.retry import execute_with_retry
```

Next, replace `_persist()` with this version:

```
    def _persist(        self,        validation,        source: Path,        source_system: str,        context: PipelineContext,    ) -> None:        """Persist one ETL execution in a single database transaction."""        if context.session is None:            raise RuntimeError(                "A database session is required for persistence."            )        run = self._save_pipeline_run(            context=context,            source=source,            source_system=source_system,            status="SUCCESS",        )        context.session.flush()        self._save_rejected_records(            validation=validation,            source_system=source_system,            etl_run_id=run.id,            context=context,        )        context.timer.measure(            "Loading",            lambda: self._load(                validation.valid_data,                context,            ),
```

This keeps the transaction logic unchanged while ensuring the session exists.

Do not change `run()` yet. We will update its session lifecycle and retry wrapper together in the next step.

After editing, run:

```
python -m pytest tests/test_etl_pipeline.py -v
git diff --check
```

Share the output.

---

The eight pipeline tests still pass, and the diff check is clean.

Now we need to change `run()` so the shared execution context no longer owns a long-lived database session. Each retry attempt will open and close its own session.

### **Step 6.6.4: Add a fresh session for every persistence attempt**

In `src/pipeline/etl_pipeline.py`, add this method immediately after `_persist()`:

```
    def _persist_attempt(        self,        validation,        source: Path,        source_system: str,        context: PipelineContext,    ) -> None:        """Execute persistence using a fresh database session."""        with SessionLocal() as session:            attempt_context = PipelineContext(                session=session,                timer=context.timer,                tracker=context.tracker,                extracted_records=context.extracted_records,            )            try:                self._persist(                    validation=validation,                    source=source,                    source_system=source_system,                    context=attempt_context,                )            except Exception:                try:                    session.rollback()                except Exception:                    logger.exception(                        "Database rollback failed after persistence error."                    )                raise            context.loaded_records = attempt_context.loaded_records
```

This method gives each attempt:

- A fresh SQLAlchemy session.
- The original execution timer.
- The original run tracker and start time.
- The original extracted-record count.
- A fresh loaded-record count.

It also attempts an explicit rollback before allowing the retry utility to handle the error. The session context manager closes the session afterward.

### **Step 6.6.5: Replace&#x20;**`run()`

Replace your existing `run()` method with:

```
    def run(        self,        source: Path,        source_system: str,        source_type: str,    ):        logger.info("=" * 60)        logger.info("Starting ETL Pipeline")        context = PipelineContext()        try:            dataframe = context.timer.measure(                "Extraction",                lambda: self._extract(                    source,                    source_type,                ),            )            context.extracted_records = len(dataframe)            profile = context.timer.measure(                "Profiling",                lambda: self._profile(dataframe),            )            dataframe = context.timer.measure(                "Transformation",                lambda: self._transform(                    dataframe,                    source_system,                ),            )            validation = context.timer.measure(                "Validation",
```

Notice the changes:

1. Extraction and validation happen before any database session opens.
2. `execute_with_retry()` wraps only `_persist_attempt()`.
3. Every persistence attempt opens a new session.
4. The failure audit uses another independent session.
5. The original exception still propagates if the audit fails.

One reliability concern to address during our tests: a connection failure during `commit()` leaves uncertainty about whether PostgreSQL committed the transaction. Retrying such an operation risks duplicate ETL audit or rejected-record entries. We need to examine and handle this commit-outcome scenario before declaring the retry implementation production-ready.

### **Verify the implementation**

Run:

```
python -m pytest tests/test_etl_pipeline.py -v
```

Some existing tests mock the old session lifecycle, so failures at this stage are possible. Share the complete output. We’ll update the tests to reflect the new lifecycle rather than weakening their assertions.

---

The failures are expected after changing session ownership. They expose two outdated test assumptions.

Both tests still expect `run()` to open a primary database session before extraction. The new design opens sessions only when persistence starts. Extraction fails before any persistence session exists, so there is nothing to roll back.

The failure audit still runs through its own session. We should update the tests to verify the new behaviour rather than restore the old session lifecycle.

### **Step 6.6.6: Update the two failure-audit tests**

Open:

```
tests/test_etl_pipeline.py
```

#### **1. Update&#x20;**`test_failed_pipeline_persists_failure_record`

Replace the test with:

```
def test_failed_pipeline_persists_failure_record(monkeypatch):    audit_session = MagicMock()    audit_context = MagicMock()    audit_context.__enter__.return_value = audit_session    session_factory = MagicMock(return_value=audit_context)    monkeypatch.setattr(        "src.pipeline.etl_pipeline.SessionLocal",        session_factory,    )    pipeline = ETLPipeline()    pipeline._extract = MagicMock(        side_effect=RuntimeError("Extraction failed")    )    save_run = MagicMock()    monkeypatch.setattr(        pipeline,        "_save_pipeline_run",        save_run,    )    with pytest.raises(RuntimeError, match="Extraction failed"):        pipeline.run(            source=Path("patients.csv"),            source_system="hospital_a",            source_type="csv",        )    session_factory.assert_called_once_with()    audit_session.commit.assert_called_once()
```

#### **2. Update&#x20;**`test_original_error_survives_failure_record_error`

Replace the test with:

```
def test_original_error_survives_failure_record_error(monkeypatch):    audit_session = MagicMock()    audit_context = MagicMock()    audit_context.__enter__.return_value = audit_session    session_factory = MagicMock(return_value=audit_context)    monkeypatch.setattr(        "src.pipeline.etl_pipeline.SessionLocal",        session_factory,    )    pipeline = ETLPipeline()    pipeline._extract = MagicMock(        side_effect=RuntimeError("Original extraction error")    )    monkeypatch.setattr(        pipeline,        "_save_pipeline_run",        MagicMock(side_effect=RuntimeError("Audit persistence error")),    )    with pytest.raises(        RuntimeError,        match="Original extraction error",    ):        pipeline.run(            source=Path("patients.csv"),            source_system="hospital_a",            source_type="csv",        )    session_factory.assert_called_once_with()
```

### **Verify**

Run:

```
python -m pytest tests/test_etl_pipeline.py -v
```

Share the complete output.

Next, we'll add dedicated tests for transient persistence failures, fresh sessions, rollback, and retry exhaustion. Those tests will verify the new behaviour directly.

---

Good. All 8 pipeline tests now pass.

The session lifecycle refactor works with the updated failure-audit tests. Extraction failures no longer trigger a rollback on a session that was never opened. The failure audit still uses an independent session.

Next, run the full test suite to check for regressions across the project.

```
python -m pytest -v
```

Share the complete summary, including the number of passed and failed tests. Do not commit yet. We still need to test the retry integration.

Once the full suite passes, we’ll add focused tests for transient database failures, fresh sessions per retry, and retry exhaustion.

---

Excellent. The full suite passes: 65 tests, with no regressions.

Before adding retry integration tests, we need to address one important transaction risk.

### **Commit acknowledgement and retry safety**

Your retry wrapper currently retries the entire persistence operation. Consider this sequence:

1. PostgreSQL commits the transaction.
2. The connection drops before the application receives confirmation.
3. SQLAlchemy raises a connection error.
4. The retry wrapper starts a new persistence attempt.

The second attempt might create another ETL run and duplicate rejected-record history, even though the first transaction succeeded.

We should handle this uncertain commit outcome before calling the retry implementation reliable.

### **Next step: inspect the current implementation**

Run these commands and share their output:

```
Get-Content src/pipeline/etl_pipeline.py
Get-Content src/database/retry.py
Get-Content src/database/models.py
```

I’ll use the current implementation to design a safe retry boundary, preserve transaction atomicity, and avoid duplicate audit records. We’ll keep the existing 65 passing tests as our regression baseline.

---

The three files confirm the risk. We should change the retry boundary before adding integration tests.

Your current implementation has three important properties:

- Each persistence attempt gets a fresh SQLAlchemy session.
- All writes within an attempt share one transaction.
- Extraction, profiling, transformation, and validation run only once.

Those are good design decisions. We should preserve them.

### **The commit ambiguity problem**

The critical line is:

```
context.session.commit()
```

A connection error during `commit()` does not always tell us whether PostgreSQL committed the transaction.

If PostgreSQL committed but the acknowledgement never reached Python, retrying the transaction creates a second ETL run and another set of rejected-record entries.

### **Proposed correction**

We'll introduce an explicit `CommitOutcomeUnknownError`.

The revised behaviour will be:

| Failure                          | Behaviour               |
| -------------------------------- | ----------------------- |
| Serialization failure (`40001`)  | Retry                   |
| Deadlock (`40P01`)               | Retry                   |
| Connection failure before commit | Retry                   |
| Connection loss during commit    | Do not retry            |
| Permanent database error         | Do not retry            |
| Retry limit reached              | Record a failed ETL run |

For an uncertain commit outcome, we'll log the uncertainty and skip the failed-run audit. Recording `FAILED` would be misleading because PostgreSQL might already contain a successful transaction.

This conservative approach avoids duplicate persistence without requiring a database migration or an idempotency column.

### **Step 6.6.7: Inspect existing test helpers**

Before changing code, run:

```
Get-Content tests/test_database_retry.py
Get-Content tests/test_etl_pipeline.py
```

Share both outputs.

I'll use your existing test conventions to add coverage for:

1. Identifying uncertain commit errors.
2. Preventing retries after an uncertain commit.
3. Preventing a misleading failure audit.
4. Retrying confirmed transient failures with fresh sessions.
5. Preserving the original extraction and validation results across retries.

We will keep the existing 65 passing tests intact and verify each change before committing.

---

The test structure gives us a clean way to handle this without changing your database schema.

We'll separate two decisions:

1. Is a database error transient?
2. Does a commit error leave the transaction outcome uncertain?

These are different questions. A serialization failure (`40001`) is retryable because PostgreSQL reports a transaction failure. A lost connection during commit is different because we do not know whether the transaction committed.

### **Step 6.6.7.1: Add commit-outcome classification**

First, modify `src/database/retry.py`.

Add this exception immediately below `T = TypeVar("T")`:

```
class CommitOutcomeUnknownError(RuntimeError):    """Raised when a database commit outcome cannot be confirmed."""
```

Then add this function immediately below `is_transient_database_error()`:

```
def is_commit_outcome_unknown(error: DBAPIError) -> bool:    """Identify database errors with an uncertain commit outcome."""    if error.connection_invalidated:        return True    original_error = error.orig    sqlstate = getattr(original_error, "pgcode", None)    if sqlstate is None:        sqlstate = getattr(original_error, "sqlstate", None)    if sqlstate is None:        return False    return sqlstate.startswith("08") or sqlstate in {        "57P01",        "57P02",        "57P03",    }
```

This classification treats connection failures and PostgreSQL shutdown errors as uncertain during commit. Known transaction-abort errors such as `40001` and `40P01` remain eligible for retry.

### **Add unit tests**

Open `tests/test_database_retry.py`.

Add the following import:

```
from src.database.retry import (    CommitOutcomeUnknownError,    execute_with_retry,    is_commit_outcome_unknown,    is_transient_database_error,)
```

Add these tests at the bottom:

```
@pytest.mark.parametrize(    "sqlstate",    [        "08006",        "57P01",        "57P02",        "57P03",    ],)def test_identifies_uncertain_commit_outcomes(sqlstate):    error = make_database_error(sqlstate=sqlstate)    assert is_commit_outcome_unknown(error) is Truedef test_identifies_invalidated_connection_as_uncertain_commit():    error = make_database_error(        connection_invalidated=True,    )    assert is_commit_outcome_unknown(error) is True@pytest.mark.parametrize(    "sqlstate",    [        "40001",        "40P01",        "55P03",        "23505",    ],)def test_identifies_confirmed_transaction_errors(sqlstate):    error = make_database_error(sqlstate=sqlstate)    assert is_commit_outcome_unknown(error) is False
```

The `CommitOutcomeUnknownError` import will be used in the next implementation step. It is fine if your editor temporarily marks the import as unused.

Run the focused tests:

```
python -m pytest tests/test_database_retry.py -v
```

Share the result before we proceed. We will then integrate this classification into `_persist()` and `run()`, ensuring uncertain commits never trigger another persistence attempt or a misleading failed-run audit.

---

Good. All 29 retry tests pass.

The classification now distinguishes uncertain commit outcomes from confirmed transaction failures.

### **Step 6.6.7.2: Protect the commit boundary**

Now update `src/pipeline/etl_pipeline.py`.

First, replace the retry import:

```
from src.database.retry import (    CommitOutcomeUnknownError,    execute_with_retry,    is_commit_outcome_unknown,)
```

Next, replace the final commit line inside `_persist()`:

```
context.session.commit()
```

with:

```
try:    context.session.commit()except DBAPIError as error:    if is_commit_outcome_unknown(error):        raise CommitOutcomeUnknownError(            "The database connection failed during commit. "            "The transaction outcome is unknown. "            "Automatic retry has been stopped."        ) from error    raise
```

Add this import at the top:

```
from sqlalchemy.exc import DBAPIError
```

The custom exception is not a `DBAPIError`, so `execute_with_retry()` will not retry it.

Finally, update the `except` block in `run()`.

Immediately after:

```
except Exception as error:
```

add:

```
if isinstance(error, CommitOutcomeUnknownError):    logger.critical(        "ETL persistence outcome is unknown for source %s. "        "Skipping failure audit to avoid recording a potentially "        "successful transaction as failed.",        source_system,    )    raise
```

Keep the existing failure-audit logic below this condition.

### **Why this matters**

- Confirmed transient failures still receive retries.
- Uncertain commits stop immediately.
- The application does not create another ETL run after an uncertain commit.
- The application does not record a potentially successful transaction as failed.

Now run:

```
python -m pytest tests/test_etl_pipeline.py tests/test_database_retry.py -v
```

Share the output. Next, we'll add regression tests proving the pipeline stops retries and skips failure auditing when a commit outcome is unknown.

---

Good. All 37 focused tests pass after the commit-boundary change.

Now we need regression tests for the new behaviour. The existing tests do not yet prove that uncertain commits skip retries and failure auditing.

### **Step 6.6.7.3: Add pipeline regression tests**

Open `tests/test_etl_pipeline.py`.

Add these imports:

```
from sqlalchemy.exc import DBAPIErrorfrom src.database.retry import CommitOutcomeUnknownError
```

Add this helper near the top of the file, below the imports:

```
def make_database_error(sqlstate="08006", connection_invalidated=False):    original_error = Exception("Database operation failed")    if sqlstate:        original_error.pgcode = sqlstate    return DBAPIError(        statement="COMMIT",        params={},        orig=original_error,        connection_invalidated=connection_invalidated,    )
```

Add the following test at the bottom:

```
def test_uncertain_commit_stops_retry_and_skips_failure_audit(monkeypatch):    primary_session = MagicMock()    audit_session = MagicMock()    primary_context = MagicMock()    primary_context.__enter__.return_value = primary_session    audit_context = MagicMock()    audit_context.__enter__.return_value = audit_session    session_factory = MagicMock(return_value=primary_context)    monkeypatch.setattr(        "src.pipeline.etl_pipeline.SessionLocal",        session_factory,    )    pipeline = ETLPipeline()    dataframe = pd.DataFrame({"patient_id": ["P001"]})    validation = SimpleNamespace(        valid_data=dataframe,        invalid_data=pd.DataFrame(),        report={},        issues=[],    )    pipeline._extract = MagicMock(return_value=dataframe)    pipeline._profile = MagicMock()    pipeline._transform = MagicMock(return_value=dataframe)    pipeline._validate = MagicMock(return_value=validation)    pipeline._load = MagicMock()    etl_run = MagicMock()    etl_run.id = 73
```

One correction to the test setup: the pipeline should use a separate session only for failure auditing. Since uncertain commits skip failure auditing, the session factory should be called once. The test above checks this.

Run:

```
python -m pytest tests/test_etl_pipeline.py -v
```

Share the output. If the test passes, we'll add the complementary test proving a confirmed transient error triggers a fresh persistence attempt.

---

Excellent. The new regression test passes.

We have verified three important behaviours:

- The pipeline stops after an uncertain commit.
- It does not open a second persistence session.
- It skips the failed-run audit to avoid a misleading status.

### **Step 6.6.7.4: Test retries with a fresh session**

Now add a complementary test to `tests/test_etl_pipeline.py`.

Append:

```
def test_transient_commit_failure_retries_with_fresh_session(monkeypatch):    first_session = MagicMock()    second_session = MagicMock()    first_context = MagicMock()    first_context.__enter__.return_value = first_session    second_context = MagicMock()    second_context.__enter__.return_value = second_session    session_factory = MagicMock(        side_effect=[first_context, second_context],    )    monkeypatch.setattr(        "src.pipeline.etl_pipeline.SessionLocal",        session_factory,    )    monkeypatch.setattr(        "src.database.retry.time.sleep",        MagicMock(),    )    pipeline = ETLPipeline()    dataframe = pd.DataFrame({"patient_id": ["P001"]})    validation = SimpleNamespace(        valid_data=dataframe,        invalid_data=pd.DataFrame(),        report={},        issues=[],    )    pipeline._extract = MagicMock(return_value=dataframe)
```

This test simulates a PostgreSQL serialization failure during commit. PostgreSQL reports `40001`, so the application retries the transaction using a fresh session.

Run:

```
python -m pytest tests/test_etl_pipeline.py -v
```

Share the output. We should see 10 passing tests.

---

The new retry integration test passes. The pipeline now retries a confirmed transient commit failure with a fresh database session. Extraction, profiling, transformation, and validation run only once.

The uncertain-commit test also passes. It confirms the pipeline stops automatic retries and skips failure auditing when the commit outcome is unknown.

Next, we need to verify retry exhaustion. After all permitted attempts fail, the pipeline should record one failed ETL run.

Before adding the test, please share these two sections so I match the test to your current implementation.

1\. From `src/pipeline/etl_pipeline.py`:

```
Get-Content src/pipeline/etl_pipeline.py
```

2\. The imports and existing test helpers from `tests/test_etl_pipeline.py`:

```
Get-Content tests/test_etl_pipeline.py -TotalCount 100
```

I’ll use the actual failure-audit flow to write the retry-exhaustion test. We’ll verify two failed persistence attempts, fresh sessions, one failure audit, and no repeated extraction or validation.

---

Your implementation supports a focused retry-exhaustion test.

We will configure one retry, giving the pipeline two persistence attempts. Both attempts will fail with PostgreSQL SQLSTATE `40001`, which represents a serialization failure. The pipeline should then open a third session to save one `FAILED` audit record.

### **Step 1. Add the test**

Open `tests/test_etl_pipeline.py` and append:

```
def test_retry_exhaustion_persists_failure_record(monkeypatch):    first_session = MagicMock()    second_session = MagicMock()    audit_session = MagicMock()    contexts = []    for session in (        first_session,        second_session,        audit_session,    ):        context = MagicMock()        context.__enter__.return_value = session        contexts.append(context)    session_factory = MagicMock(side_effect=contexts)    monkeypatch.setattr(        "src.pipeline.etl_pipeline.SessionLocal",        session_factory,    )    monkeypatch.setattr(        "src.database.retry.settings",        SimpleNamespace(            db_max_retries=1,            db_retry_base_delay=0,            db_retry_max_delay=0,        ),    )    monkeypatch.setattr(        "src.database.retry.time.sleep",        MagicMock(),    )    pipeline = ETLPipeline()    dataframe = pd.DataFrame({"patient_id": ["P001"]})    validation = SimpleNamespace(        valid_data=dataframe,        invalid_data=pd.DataFrame(),        report={},        issues=[],    )    pipeline._extract = MagicMock(return_value=dataframe)    pipeline._profile = MagicMock()    pipeline._transform = MagicMock(return_value=dataframe)    pipeline._validate = MagicMock(return_value=validation)    pipeline._load = MagicMock()    etl_run = MagicMock()    etl_run.id = 74    save_run = MagicMock(return_value=etl_run)    pipeline._save_pipeline_run = save_run    pipeline._save_rejected_records = MagicMock()
```

### **Step 2. Run the focused tests**

```
python -m pytest tests/test_etl_pipeline.py -v
```

Expected result: 11 tests pass.

Send me the output. We will inspect any failure before proceeding to the full test suite.

---

<details>
<summary>Testing...</summary>
Your `.env` currently points to `healthcare_dw`, your primary database.

We will leave that database untouched. The migration test database, `healthcare_dw_migration_test`, is our target for live verification.

### **Step 1. Temporarily select the test database**

In the same PowerShell session, run:

```
$env:DATABASE_NAME = "healthcare_dw_migration_test"
```

Verify the application picked up the override:

```
python -c "from src.config.settings import settings; print('Database host:', settings.database_host); print('Database name:', settings.database_name)"
```

Expected database name:

```
healthcare_dw_migration_test
```

### **Step 2. Verify the migration state**

Run:

```
python -m alembic current
```

Expected revision:

```
cb83a997ea91 (head)
```

Share both command outputs before running the ETL. We'll confirm the database target and migration state first.

---

The database override worked. Alembic confirms `healthcare_dw_migration_test` is at `cb83a997ea91 (head)`.

We have confirmed the correct test database. The primary `healthcare_dw` database remains untouched.

### **Step 3. Run the ETL against the test database**

Run:

```
python main.py
```

This will process the three configured synthetic hospital sources and write ETL runs, patient records, and rejected records to the test database.

Share the complete output. We'll inspect source results, retry-related logs, and any errors before checking the database records.

---

The live ETL run succeeded on the migration test database.

3 of 3 sources succeeded

| Source     | Extracted | Valid | Rejected | Loaded |
| ---------- | --------- | ----- | -------- | ------ |
| hospital_a | 4         | 1     | 3        | 1      |
| hospital_b | 2         | 1     | 1        | 1      |
| hospital_c | 1         | 1     | 0        | 1      |
| Total      | 7         | 3     | 4        | 3      |

The run confirms:

- CSV, Excel, and JSON extraction still work.
- Profiling and consolidated quality reports run for every source.
- All three persistence transactions committed successfully.
- The orchestrator reports zero failed sources.

No retry occurred during this run. The retry tests cover transient failures, retry exhaustion, and uncertain commit outcomes. A successful run alone does not exercise those paths.

### **Step 4. Verify persisted database records**

Run this read-only check:

```
python -c "from sqlalchemy import text; from src.database.connection import SessionLocal; session=SessionLocal(); print('Patients:', session.execute(text('SELECT COUNT(*) FROM patients')).scalar_one()); print('ETL runs:', session.execute(text('SELECT COUNT(*) FROM etl_runs')).scalar_one()); print('Rejected records:', session.execute(text('SELECT COUNT(*) FROM rejected_records')).scalar_one()); print('Rejected records linked to runs:', session.execute(text('SELECT COUNT(*) FROM rejected_records WHERE etl_run_id IS NOT NULL')).scalar_one()); session.close()"
```

Share the counts. Then we'll review the final changes and prepare the retry integration commit separately from the README commit.

---

The database counts confirm successful persistence:

| Table                               | Records |
| ----------------------------------- | ------- |
| `patients`                          | 3       |
| `etl_runs`                          | 6       |
| `rejected_records`                  | 8       |
| Rejected records linked to ETL runs | 8       |

All eight rejected records have valid ETL run relationships. The test database now contains six execution records, including the three from this live run.

### **Step 5. Final code review**

Before committing, let's inspect the retry utility and context changes.

Run:

```
git diff -- src/database/retry.py src/pipeline/context.py
```

Share the output. I'll review the implementation before we inspect the pipeline integration and tests.

---

The changes look sound so far.

- `CommitOutcomeUnknownError` separates uncertain commits from retryable failures.
- `is_commit_outcome_unknown()` checks invalidated connections and PostgreSQL connection or shutdown errors.
- `PipelineContext.session` is optional because each persistence attempt now owns a fresh session.
- The formatting changes in `context.py` are clean.

One important detail: the optional session requires every database operation to receive a context with an active session. I'll verify this in the pipeline implementation.

First, exit the Git pager by pressing `q`.

Then run:

```
git diff -- src/pipeline/etl_pipeline.py
```

Share the complete output. We'll review the transaction boundaries, retry handling, and failure audit before moving to the tests.

---

The pipeline integration has the right transaction structure.

1. Extraction, profiling, transformation, and validation run once.
2. Each persistence attempt gets a fresh SQLAlchemy session.
3. Failed attempts roll back before retry.
4. Only transient database errors reach the retry mechanism.
5. An uncertain commit stops automatic retries.
6. Failure auditing uses an independent session.

I found one observability improvement worth making before committing.

### **Uncertain commit logging**

This branch:

```
if isinstance(error, CommitOutcomeUnknownError):    logger.critical(...)    raise
```

correctly skips failure auditing. However, it also skips the exception traceback and execution timing summary.

Add both to this branch. An uncertain commit is especially important to diagnose.

Keep the safety behaviour unchanged. Do not retry or write a failed audit record.

Before changing anything, let's inspect the regression tests.

Run:

```
git diff -- tests/test_database_retry.py tests/test_etl_pipeline.py
```

Share the output. I'll check whether the tests cover the uncertain-commit behaviour and whether we need a regression assertion for the additional logging.

---

The tests cover the three critical retry scenarios:

1. Transient commit failure followed by successful retry using a fresh session.
2. Retry exhaustion followed by failure auditing.
3. Uncertain commit outcome stopping retries and skipping failure auditing.

They also confirm extraction and validation run only once across persistence retries. Good coverage.

I recommend one small logging improvement before the final test run.

### **Step 6.6.1. Improve uncertain-commit diagnostics**

Open:

```
src/pipeline/etl_pipeline.py
```

Find this block inside `run()`:

```
if isinstance(error, CommitOutcomeUnknownError):    logger.critical(        "ETL persistence outcome is unknown for source %s. "        "Skipping failure audit to avoid recording a potentially "        "successful transaction as failed.",        source_system,    )    raise
```

Replace it with:

```
if isinstance(error, CommitOutcomeUnknownError):    logger.critical(        "ETL persistence outcome is unknown for source %s. "        "Skipping failure audit to avoid recording a potentially "        "successful transaction as failed.",        source_system,        exc_info=True,    )    logger.info("\n%s", context.timer.summary())    raise
```

This preserves the safety behaviour while adding:

- The original exception traceback.
- Execution timing information.
- No automatic retry.
- No potentially misleading failure audit.

Save the file.

Then run the focused tests:

```
python -m pytest tests/test_etl_pipeline.py tests/test_database_retry.py -v
```

Share the results before we run the full suite.

---

All 40 focused tests passed.

The retry integration tests confirm:

- Transient failures trigger controlled retries.
- Each retry uses a fresh database session.
- Permanent errors do not trigger retries.
- Retry exhaustion records a failed ETL run.
- Uncertain commit outcomes stop retries and skip failure auditing.

### **Step 6.6.2. Run the full test suite**

Run:

```
python -m pytest -v
```

Then check whitespace and the working tree:

```
git diff --check
git status --short
```

Share all three outputs. If the full suite passes, we'll prepare the retry integration commit, then commit the README separately.

---

Excellent. Both commits are now pushed successfully.

Branch synchronized

Your final Git status confirms:

```
## feat/pipeline-reliability-observability...origin/feat/pipeline-reliability-observability
```

The working tree is clean. Your local branch matches the remote branch.

### **Sprint 31 progress**

Completed and pushed:

1. Failure-stage execution timing.
2. Failure timing logs.
3. Multi-source execution summaries.
4. Data profiler test coverage.
5. Consolidated data quality reports.
6. Database retry configuration.
7. Transient database error classification.
8. Retry with exponential backoff.
9. Fresh database sessions for persistence attempts.
10. Protection against uncertain commit outcomes.
11. Retry exhaustion and failure-audit tests.
12. README documentation updates.

### **Remaining Sprint 31 verification**

Before declaring Sprint 31 complete, I want to verify one acceptance criterion carefully: integration tests for critical database interactions.

The live PostgreSQL run confirms normal end-to-end persistence. Our automated retry tests also cover simulated database failures. We should check whether the automated suite includes tests against a real PostgreSQL database.

Run:

```
Get-ChildItem tests -File | Select-Object Name
```

Share the output. We'll compare the existing tests against the Sprint 31 acceptance criteria and identify the next implementation step without duplicating existing work.

One environment reminder: your PowerShell session still targets `healthcare_dw_migration_test` if the process-level override is still active. Remove it when finished testing:

```
Remove-Item Env:DATABASE_NAME
```

---

Your test suite has 14 test modules. The filenames show strong unit and component-level coverage, but no dedicated integration-test module.

I don't want to conclude integration tests are missing based on filenames alone. Some integration tests might live inside `test_etl_pipeline.py`.

### **Next step: inspect database test coverage**

Run:

```
Get-ChildItem tests -Recurse -File |
    Select-String -Pattern "create_engine|SessionLocal|sessionmaker|postgresql|sqlite|integration|Base.metadata"
```

Also check whether you have shared pytest fixtures:

```
Get-ChildItem -Path . -Filter conftest.py -Recurse
```

Share both outputs.

We'll determine whether your automated tests exercise real database interactions or rely entirely on mocked sessions. Then we'll decide whether Sprint 31 needs a dedicated PostgreSQL integration-test setup.

---

The output confirms an important gap.

Your current automated database tests mock `SessionLocal`. They test transaction and retry behaviour, but they do not exercise SQLAlchemy against a real database.

Your live PostgreSQL run provides useful manual integration evidence. It does not replace repeatable automated integration tests.

I also noticed your `conftest.py` search included `.venv`. The results show no project-level `conftest.py`.

### **Proposed next Sprint 31 step**

Add automated PostgreSQL integration tests for critical persistence behaviour.

I recommend testing:

1. Successful patient persistence.
2. Rejected-record persistence with the correct ETL run relationship.
3. Transaction rollback when persistence fails.
4. Database uniqueness and foreign-key constraints.

Use the existing `healthcare_dw_migration_test` database, never the primary database. Keep integration tests separate from the ordinary unit-test suite so developers control when they run.

Before implementation, let's inspect your database configuration and models. We need a reliable test setup with safeguards against accidental writes to `healthcare_dw`.

Run these commands:

```
Get-Content src/database/connection.py
Get-Content src/database/models.py
Get-Content src/config/settings.py
Get-Content .gitignore
```

Also check your test-related project configuration:

```
Get-ChildItem -Force -File |
    Where-Object { $_.Name -match "pytest|pyproject|tox|setup.cfg" } |
    Select-Object Name
```

Share the outputs. Do not include your `.env` contents or database password.

I'll use the actual implementation to design the integration-test fixtures, database safety checks, and migration setup.

---

Your database design supports the integration tests we discussed.

A few important details:

- `Patient.patient_id` has a unique constraint.
- `RejectedRecord.etl_run_id` references `ETLRun.id`.
- The foreign key uses `ON DELETE SET NULL`.
- Your application uses a global SQLAlchemy engine and session factory.
- Your settings load once when the application imports them.
- You have no project-level pytest configuration or shared fixtures.

We should avoid `Base.metadata.create_all()` in integration tests. Your project uses Alembic as the schema authority. The integration database should receive the same migrations as a deployment database.

### **Step 1. Inspect the persistence workflow**

Before designing fixtures, I want to see how your pipeline writes records and manages transactions.

Run:

```
Get-Content src/pipeline/etl_pipeline.py
Get-Content src/load/loader.py
Get-Content src/load/rejected_repository.py
Get-Content src/load/run_repository.py
```

Also inspect the migration environment:

```
Get-Content alembic/env.py
```

Share the outputs. We'll use them to choose the smallest reliable integration-test design, without changing your existing application architecture unnecessarily.

---

The persistence workflow confirms we should test the complete database transaction, not only individual repositories.

Your pipeline writes three related pieces of data in one transaction:

1. An `ETLRun` record.
2. Any rejected records linked through `etl_run_id`.
3. Valid patient records.

The transaction commits only after all three operations succeed. This gives us a strong integration-test target.

One important design decision: your application engine is created at import time from `settings`. We should avoid changing global settings or rebinding the production session factory during tests. A separate test engine and explicit dependency injection would offer better isolation, but that requires an application change. We should first inspect whether a smaller test-only approach works with your current structure.

### **Recommended test strategy**

We can reuse your existing PostgreSQL migration test database, provided we isolate every test inside an outer transaction and roll it back afterward.

SQLAlchemy supports this through `join_transaction_mode="create_savepoint"`. The pipeline's internal commits then operate through savepoints, while the test fixture retains control of the outer transaction.

This avoids:

- Deleting existing test database records.
- Recreating tables during tests.
- Modifying production database configuration.
- Adding test-only application dependencies.

Before implementing, I want to inspect the existing pipeline test conventions and migration files.

Run:

```
Get-Content tests/test_etl_pipeline.py -TotalCount 100
Get-ChildItem alembic/versions -File | Select-Object Name
Get-Content requirements.txt
```

We'll build the integration tests around your existing patterns and verify the test database name before allowing any writes.

---

We have enough information to define the first integration test.

Your existing test database has both Alembic migrations applied. The current schema includes the patient table, ETL run history, and rejected-record relationship.

We'll add a separate `tests/integration/` directory. The first test will verify a successful database transaction containing:

- One successful ETL run.
- One valid patient.
- One rejected record linked to the ETL run.

We'll keep the test isolated from your existing unit tests.

### **Step 1.1. Confirm the test database and tracker requirements**

Before writing fixtures, let's verify two details.

First, confirm the active database configuration and branch:

```
python -c "from src.config.settings import settings; print('Configured database:', settings.database_name)"
git status -sb
```

The configured database must be:

```
healthcare_dw_migration_test
```

Second, inspect the ETL run tracker:

```
Get-Content src/monitoring/run_tracker.py
Get-Content src/monitoring/timer.py
```

I want to construct realistic validation data and ETL run records using your existing classes.

Our integration tests will use an outer PostgreSQL transaction with SQLAlchemy savepoints. Pipeline commits will remain inside the test transaction, which the fixture rolls back afterward. We won't truncate tables or modify the migration history.

Share those outputs before we implement the first test.

---

<details>
<summary>Next</summary>
Your database configuration is correct. The application currently targets `healthcare_dw_migration_test`, and your branch is synchronized with GitHub.

I also see `src/docs/MM.md` has uncommitted changes. I'll preserve those changes. I won't inspect or overwrite the file. We'll include the existing documentation changes in the relevant commit, as previously agreed.

The tracker gives us everything needed to create realistic ETL run records. We can now start implementation.

### **Step 1.2. Create a safe PostgreSQL integration fixture**

We'll create:

```
tests/
└── integration/
    └── conftest.py
```

The fixture will enforce three safeguards:

1. The configured database name must equal `healthcare_dw_migration_test`.
2. PostgreSQL must confirm the actual connected database name.
3. Alembic must report revision `cb83a997ea91`.

It will then start an outer transaction. Each test will use a SQLAlchemy session with savepoint-based commits. The fixture will roll back the outer transaction after each test.

This preserves existing database records and avoids `create_all()`.

Create the directory:

```
New-Item -ItemType Directory -Force tests/integration
```

Create `tests/integration/conftest.py` with the following complete content:

```
import pytestfrom sqlalchemy import create_engine, textfrom sqlalchemy.orm import Sessionfrom sqlalchemy.pool import NullPoolfrom src.config.settings import settingsfrom src.database.connection import DATABASE_URLEXPECTED_DATABASE = "healthcare_dw_migration_test"EXPECTED_ALEMBIC_REVISION = "cb83a997ea91"@pytest.fixturedef integration_session():    """Provide an isolated PostgreSQL session for integration tests."""    if settings.database_name != EXPECTED_DATABASE:        pytest.fail(            "Integration tests require DATABASE_NAME="            f"{EXPECTED_DATABASE!r}. "            f"Current setting: {settings.database_name!r}"        )    test_engine = create_engine(        DATABASE_URL,        poolclass=NullPool,    )    try:        with test_engine.connect() as connection:            outer_transaction = connection.begin()            session = None            try:
```

### **Why this fixture matters**

- It refuses to run against your primary database.
- It verifies the actual PostgreSQL connection.
- It checks your migration version.
- Internal session commits use savepoints.
- The outer transaction rolls back after every test.

No production application code changes are needed for this fixture.

### **Verify Step 1.2**

Run:

```
python -m pytest tests/integration -v
```

There are no integration tests yet, so pytest might report that no tests were collected. For now, we want to verify the directory and fixture syntax.

Then run:

```
python -m compileall tests/integration
git diff --check
git status --short
```

Share the outputs. We'll create the first actual PostgreSQL integration test after verifying the fixture.

---

Good. The fixture file compiles, and `git diff --check` reports no whitespace errors.

The `0 items` result is expected because we haven't created a test yet. However, the fixture has not executed. Pytest only activates fixtures when a test requests them.

### **Step 1.3. Verify the PostgreSQL fixture**

Let's add a small test to exercise the connection and both safety checks.

Create `tests/integration/test_postgres_connection.py`:

```
from sqlalchemy import textdef test_integration_database_connection(integration_session):    database_name = integration_session.scalar(        text("SELECT current_database()")    )    revision = integration_session.scalar(        text("SELECT version_num FROM alembic_version")    )    assert database_name == "healthcare_dw_migration_test"    assert revision == "cb83a997ea91"
```

Run:

```
python -m pytest tests/integration/test_postgres_connection.py -v
```

Then:

```
git diff --check
git status --short
```

This test verifies a real PostgreSQL connection and the expected migration revision. It also exercises the fixture's rollback and cleanup.

Share the output. Once this passes, we'll test actual ETL persistence through PostgreSQL.

---

PostgreSQL fixture verified

The first integration test passed against your real PostgreSQL test database.

The test confirmed:

- The connection targets `healthcare_dw_migration_test`.
- Alembic revision `cb83a997ea91` is present.
- The fixture successfully manages the database session and transaction cleanup.

No existing database records were intentionally changed.

### **Step 1.4. Prepare the persistence integration test**

Next, we'll test the actual `_persist()` method. This exercises the SQLAlchemy models, repositories, patient loader, rejected-record relationship, and transaction commit against PostgreSQL.

Before writing the test, I want to confirm the validation result structure and JSON conversion.

Run:

```
Get-Content src/validate/validator.py
Get-Content src/validate/report.py
Get-Content src/utils/json.py
Get-Content src/load/repository.py
```

Share the outputs. I'll use the actual data structures to build a realistic test without mocking the database or changing your application code.

---

The persistence layer has the pieces needed for a real PostgreSQL integration test.

The test will exercise:

- PostgreSQL patient upserts through `PatientRepository`.
- ETL run creation and transaction commit.
- Rejected-record storage with JSON-safe payloads.
- The relationship between `ETLRun` and `RejectedRecord`.

Your `row_to_json()` helper also handles pandas timestamps and missing values, so we can test a realistic rejected patient record.

Before writing the test, I need the exact validation and pipeline interfaces. Please run:

```
Get-Content src/validate/result.py
Get-Content src/pipeline/context.py
Get-Content src/pipeline/etl_pipeline.py
```

I’ll use those definitions to build the integration test without changing application code or weakening the database isolation fixture.

---

The pipeline exposes a clean integration-test boundary: `ETLPipeline._persist()` accepts an existing SQLAlchemy session through `PipelineContext`.

We’ll call this method directly. The test will use a real PostgreSQL transaction and the existing repositories. The fixture will roll back the outer transaction after each test, keeping the test database free of test records.

No application-code changes are needed for this test.

I need three more definitions to construct valid test records and assertions. Please run:

```
Get-Content src/validate/issue.py
Get-Content src/database/models.py
Get-Content src/load/loader.py
```

Then I’ll provide the complete `tests/integration/test_persistence.py` file and the exact command to run it against `healthcare_dw_migration_test`.

---

The model and loader definitions confirm the test structure. We’ll test one valid patient and one rejected patient in the same ETL execution.

### **Step 1.5. Create the persistence integration test**

Create:

`tests/integration/test_persistence.py`

Paste the following code:

```
from pathlib import Pathimport pandas as pdfrom sqlalchemy import selectfrom src.database.models import ETLRun, Patient, RejectedRecordfrom src.pipeline.context import PipelineContextfrom src.pipeline.etl_pipeline import ETLPipelinefrom src.validate.issue import ValidationIssuefrom src.validate.result import ValidationResultdef test_persist_saves_patients_rejections_and_etl_run(    integration_session,):    patient_id = "INTEGRATION-TEST-001"    source_system = "integration_hospital"    valid_data = pd.DataFrame(        [            {                "patient_id": patient_id,                "full_name": "Integration Test Patient",                "gender": "Male",                "date_of_birth": pd.Timestamp("1995-04-12"),                "phone_number": "+250788123456",                "district": "Gasabo",            }        ]    )    invalid_data = pd.DataFrame(        [            {                "patient_id": "INVALID-TEST-001",                "full_name": "Rejected Test Patient",                "gender": "Unknown",                "date_of_birth": pd.Timestamp("1990-06-15"),                "phone_number": "+250788654321",                "district": "Kicukiro",            }        ],        index=[1],    )    validation = ValidationResult(        valid_data=valid_data,        invalid_data=invalid_data,        report={"invalid_gender": 1},        issues=[            ValidationIssue(                row_index=1,                rule="gender",                message="Invalid gender value",            )        ],    )    context = PipelineContext(        session=integration_session,
```

### **Step 1.6. Run the integration tests**

Keep your `DATABASE_NAME` override set to `healthcare_dw_migration_test`.

Run:

```
python -m pytest tests/integration -v
```

Share the complete output.

We’ll verify the database writes and relationship assertions before adding rollback or failure-path coverage. Do not commit yet.

---

The fixture provides the isolation we need. We’ll trigger a PostgreSQL constraint violation during commit, after the patient insert and ETL run creation.

The rejected-record reason exceeds the database column limit of 255 characters. PostgreSQL should reject the transaction. We’ll then roll back and verify all three tables contain no records from the failed attempt.

### **Step 1.12. Add the rollback integration test**

Open `tests/integration/test_persistence.py`.

1\. Add these imports:

```
import pytestfrom sqlalchemy.exc import DataError
```

2\. Add this test below the existing successful persistence test:

```
def test_persist_rolls_back_all_records_after_database_error(    integration_session,):    source_system = "integration_failure_hospital"    patient_id = "INTEGRATION-FAILURE-001"    valid_data = pd.DataFrame(        [            {                "patient_id": patient_id,                "full_name": "Rollback Test Patient",                "gender": "Female",                "date_of_birth": pd.Timestamp("1998-08-20"),                "phone_number": "+250788111222",                "district": "Gasabo",            }        ]    )    invalid_data = pd.DataFrame(        [            {                "patient_id": "INVALID-FAILURE-001",                "full_name": "Rejected Patient",                "gender": "Unknown",                "date_of_birth": pd.Timestamp("1990-06-15"),                "phone_number": "+250788333444",                "district": "Kicukiro",            }        ],        index=[1],    )    validation = ValidationResult(        valid_data=valid_data,
```

### **Step 1.13. Run the integration tests**

```
python -m pytest tests/integration -v
```

Expected result:

- Successful persistence test passes.
- Database connection test passes.
- Rollback test passes.
- Total: 3 passed.

Share the output before we proceed.

---

All three PostgreSQL integration tests passed.

The rollback test confirms an important transaction guarantee: when PostgreSQL rejects the rejected-record insert, the patient insert and ETL run are rolled back too. No partial records remain.

One test-suite issue needs attention before we finish. Integration tests require a migrated PostgreSQL database. The normal unit-test command should still work on a machine without PostgreSQL access.

### **Step 1.14. Make PostgreSQL integration tests opt-in**

We’ll use an environment variable to enable integration tests. Without the variable, pytest will skip them and run the unit tests normally.

1\. Create `pytest.ini` in the repository root:

```
[pytest]
markers =
    integration: tests requiring a migrated PostgreSQL test database
```

2\. Update `tests/integration/conftest.py`.

Add this import:

```
import os
```

At the beginning of `integration_session()`, before the database-name check, add:

```
if os.getenv("RUN_POSTGRES_INTEGRATION") != "1":    pytest.skip(        "Set RUN_POSTGRES_INTEGRATION=1 to run PostgreSQL integration tests."    )
```

3\. Add this line near the imports in both files:

`tests/integration/test_persistence.py`

`tests/integration/test_postgres_connection.py`

```
pytestmark = pytest.mark.integration
```

For `test_postgres_connection.py`, also import pytest:

```
import pytest
```

### **Step 1.15. Verify both test modes**

First, run the normal suite with integration tests disabled:

```
Remove-Item Env:RUN_POSTGRES_INTEGRATION -ErrorAction SilentlyContinue
python -m pytest -v
```

Then enable PostgreSQL integration tests:

```
$env:RUN_POSTGRES_INTEGRATION = "1"
python -m pytest tests/integration -v
```

After testing, remove the integration flag:

```
Remove-Item Env:RUN_POSTGRES_INTEGRATION
```

Share both test outputs. We’ll review the final diff and prepare the Conventional Commit after verification.

---

Both test modes passed.



Verified

&#x20;Normal suite: 77 passed, 3 skipped.





Verified

&#x20;PostgreSQL suite: 3 passed.



The integration tests now run independently from the normal unit-test suite. PostgreSQL access requires the explicit `RUN_POSTGRES_INTEGRATION=1` flag.

### **Step 1.16. Final review**

Before committing, run:

```
git diff --check
git status --short

Get-Content pytest.ini
Get-Content tests/integration/conftest.py
Get-Content tests/integration/test_postgres_connection.py

Select-String -Path README.md -Pattern "pytest|Testing|integration" -Context 2,4
```

Share the output.

I’ll check the test configuration, database safety guards, documentation, and pending files. Then we’ll prepare the Conventional Commit for the integration-test work.

---

The final review looks good. The database safety checks are in place, and `git diff --check` returned no errors.

One documentation update is still needed before committing.

Your README currently reports 77 tests. The project now has 77 unit tests and 3 PostgreSQL integration tests, for 80 tests total. The integration tests require explicit opt-in.

### **Step 1.17. Update README testing documentation**

Please display these sections so I can give you exact replacements without disturbing the rest of your README:

```
Get-Content README.md | Select-Object -Skip 860 -First 35
Get-Content README.md | Select-Object -Skip 915 -First 15
Get-Content tests/integration/test_persistence.py -TotalCount 15
```

The README should document both commands:

```
# Unit tests
python -m pytest -v

# PostgreSQL integration tests
$env:RUN_POSTGRES_INTEGRATION = "1"
python -m pytest tests/integration -v
Remove-Item Env:RUN_POSTGRES_INTEGRATION
```

After the documentation update, we’ll rerun both suites, review the complete staged diff, and commit the integration-test work.

</details>

</details>

</details>

</details>

</details>

</details>

</details>

</details>

</details>

</details>

<br/><hr/><br/>
