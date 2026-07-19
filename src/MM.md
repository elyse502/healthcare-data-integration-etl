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
