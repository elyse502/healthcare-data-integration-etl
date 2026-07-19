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
