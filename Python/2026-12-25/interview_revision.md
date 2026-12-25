# Core Python interview revision | 25 December 2026

Study notes from today's practice, with assisted corrections.

## Unit 01 | Python fundamentals

1. **Why is Python popular?** Python is a high-level, general-purpose language. Readable syntax and extensive libraries make it useful for automation, web development and data analysis.
2. **Compiler vs interpreter.** A compiler translates code into another form. An interpreter executes instructions. CPython compiles source into bytecode and interprets it.
3. **Keywords vs identifiers.** Keywords such as `if` and `for` have reserved meanings. Identifiers name things such as variables and functions. `student_name` is valid. `1name`, `first name` and `class` are invalid.

**Printing practice:** `sep` separates arguments and defaults to one space. `end` follows the last argument and defaults to a newline. A multiline f-string preserves line breaks. Commas inside its quotes appear in the output.

## Unit 02 | Variables and data types

1. **What is a variable?** A name bound to an object. Assignment can bind the same name to another object.
2. **Dynamic and strong typing.** Objects have types at runtime. A name can refer to an integer and later to a string. Python rejects incompatible operations such as `"5" + 5` with TypeError. Compatible numeric types can mix, as in `1000 + 180.0`.
3. **Mutable vs immutable.** Lists, dictionaries and sets can change in place. Strings, integers and tuples cannot. If two names refer to the same list, both see changes made to that list.
4. **Output prediction.** With `x = "10"`, `x + x` gives `"1010"` and `int(x) + int(x)` gives `20`.
5. **Troubleshooting age input.** Input arrives as text. Convert whole-number text with `int()`. Text such as `"abc"` or `"21.5"` raises ValueError. Check whether the resulting age makes sense too.

## Revisit

- Explain strong typing aloud using one valid and one invalid addition.
- GST correction: `bool("180.0")` is True because the string is nonempty. It contributes 1 in addition. Use `float("180.0")` to get the amount.
- Student profile: the basic version expects valid input. Revisit retries and error handling after loops and exceptions.
