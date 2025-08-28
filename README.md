# Week4_Python_Assignment4

# Python File Read & Write Challenge and Error Handling Lab

## Overview

This repository contains two simple Python programs demonstrating fundamental concepts of file handling and error management in Python.

---

## File Read & Write Challenge 🖋️

This script reads the content of an existing file, modifies it, and writes the modified content to a new file.

- **What it does:**
  - Opens and reads all lines from an input file.
  - Modifies each line (e.g., converts text to uppercase and adds line numbers).
  - Writes the modified lines to a new output file.
- **How it works:**
  - The program manually opens and closes files using `open()` and `close()`.
  - Uses a loop with manual indexing to process lines.
  - Prints confirmation once writing is completed.
- **Use case:**
  - This script is useful for understanding basic file reading and writing, text modification, and how to work without advanced Python syntax like `try-except` blocks.

---

## Error Handling Lab 🧪

This script prompts the user to enter a filename, then attempts to read and display its content.

- **What it does:**
  - Checks if the file exists before opening it.
  - If the file exists, it reads and prints the content.
  - If the file does not exist, it prints an error message.
- **How it works:**
  - Uses the `os.path.exists()` function to check file presence.
  - Opens and reads the file using basic `open()` and `close()` functions.
  - Avoids the use of Python's exception handling (`try-except`), relying on conditional checks instead.
