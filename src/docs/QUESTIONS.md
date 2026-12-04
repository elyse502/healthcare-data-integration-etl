<details>
    <summary><b>1. What does this command do in bash scripting?</b></summary>

> cat hello.txt | echo

The command:

```bash
cat hello.txt | echo
```

does **not** do what many people expect.

Here's why:

- `cat hello.txt` reads the contents of `hello.txt` and sends them to **standard output (stdout)**.
- The pipe (`|`) sends that output to the **standard input (stdin)** of the next command.
- `echo`, however, **doesn't read from stdin**. It simply prints the arguments you give it.

Since you didn't give `echo` any arguments, it just prints a newline.

For example, if `hello.txt` contains:

```text
Hello
World
```

then:

```bash
cat hello.txt | echo
```

produces:

```text

```

(just a blank line).

### Why?

`echo` works like this:

```bash
echo Hello
```

Output:

```text
Hello
```

It ignores anything coming through the pipe.

### Commands that _do_ read from stdin

If you replaced `echo` with a command that reads stdin, the pipe would be useful:

```bash
cat hello.txt | wc -l
```

Counts the number of lines.

```bash
cat hello.txt | grep Hello
```

Prints lines containing "Hello".

```bash
cat hello.txt | sort
```

Sorts the lines.

### If your goal was to print the file

Just use:

```bash
cat hello.txt
```

or

```bash
less hello.txt
```

or

```bash
more hello.txt
```

depending on how you want to view it.

In short, `cat hello.txt | echo` is effectively equivalent to just:

```bash
echo
```

because `echo` ignores the piped input.

</details>


<br/><hr/><br/>

<details>
    <summary><b>2. What is data piping and streaming in a technical terms?</b></summary>

# Data Piping vs. Data Streaming

Data **piping** and **data streaming** are related concepts, but they solve different problems. In technical terms:

## Data Piping

A **pipe** is a mechanism for passing data directly from one process, component, or stage to another without manually saving intermediate results.

You can think of it as:

```text
Output of Process A → Input of Process B
```

The receiving process begins consuming data as it becomes available.

### Example in Linux

```bash
cat log.txt | grep ERROR | sort
```

Here's what happens:

```text
log.txt
   │
   ▼
 cat
   │
   ▼
 grep ERROR
   │
   ▼
 sort
```

The `|` operator is a **pipe**. Each command receives data from the previous one.

### In Programming

Pipelines are common in data processing:

```text
Read CSV
    │
    ▼
Validate
    │
    ▼
Transform
    │
    ▼
Store in Database
```

Each stage performs one task before passing data to the next.

---

# Data Streaming

Streaming means **processing data continuously as it is produced**, rather than waiting until all of it is available.

Instead of:

```text
Collect everything
      │
      ▼
Process everything
```

You do:

```text
Receive small chunk
        │
        ▼
Process immediately
        │
        ▼
Receive next chunk
```

### Example

Imagine a security camera.

#### Without Streaming

```text
Record 24 hours
      │
      ▼
Analyze tomorrow
```

#### With Streaming

```text
Camera
   │
Frame 1 → Analyze
Frame 2 → Analyze
Frame 3 → Analyze
...
```

The analysis happens in near real time.

---

# The Difference

| Data Piping | Data Streaming |
|--------------|----------------|
| Connects components together | Describes how data is delivered over time |
| Focuses on moving data between processes | Focuses on continuous processing |
| Often process-to-process communication | Often event-by-event or chunk-by-chunk processing |
| Can use streams internally | Usually relies on pipelines to process data |

---

# How They Work Together

Many modern systems combine both concepts.

For example, in a log processing system:

```text
Application
      │
      ▼
Generate logs (stream)
      │
      ▼
Pipeline
 ┌───────────────┐
 │ Parse         │
 │ Filter        │
 │ Enrich        │
 │ Aggregate     │
 └───────────────┘
      │
      ▼
Dashboard
```

- The logs are **streamed** continuously as events occur.
- Each stage of the processing pipeline is **piped** to the next.

---

# Real-World Technologies

## Streaming Technologies

- Apache Kafka
- Apache Pulsar
- Amazon Kinesis

## Pipeline Technologies

- Unix pipes (`|`)
- ETL (Extract, Transform, Load) pipelines
- CI/CD pipelines
- Data processing frameworks such as **Apache Spark** and **Apache Flink**, which build processing pipelines that can operate on streaming data.

---

# Key Takeaways

A concise way to remember the distinction is:

- **Piping** is **how data flows between components**.
- **Streaming** is **how data arrives and is processed over time**.


</details>

<br/><hr/><br/>