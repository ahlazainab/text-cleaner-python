
# Text Cleaner

A simple Python command-line tool for cleaning text files.

## Features

- Removes extra spaces at the beginning and end of lines.
- Optionally removes empty lines.
- Saves cleaned text into a new output file.
- Uses Python's built-in libraries.
- No external dependencies required.

## Requirements

- Python 3.8 or newer

## Usage

Run the tool:

```bash
python text_cleaner.py input.txt
```

Choose an output file:

```bash
python text_cleaner.py input.txt --output cleaned.txt
```

Remove empty lines:

```bash
python text_cleaner.py input.txt --remove-empty
```

## Example

Input:

```text
   Hello World

   Python Tool
```

Output:

```text
Hello World

Python Tool
```

## License

This project is licensed under the MIT License.
