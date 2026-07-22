# Python Calculator (CLI)

A simple command-line calculator built with Python.

This project is part of my Python learning roadmap and focuses on practicing:

- Functions
- User input handling
- Conditional statements
- Loops
- Dictionary-based function mapping
- Code refactoring
- Basic testing

## Features

- Addition
- Subtraction
- Multiplication
- Division
- Continuous calculations until exit
- Decimal number support
- Negative number support
- Dictionary-based operation dispatch
- Division by zero handling
- Invalid menu option handling
- Clean and formatted output

## Workflow

```mermaid
flowchart TD
    A[Start] --> B[Display Menu]
    B --> C[Get User Choice]
    C --> D{Exit?}

    D -->|Yes| E[Exit Program]
    D -->|No| F[Lookup Operation]

    F --> G[Get Numbers]
    G --> H[Execute Operation]
    H --> I{Result is None?}

    I -->|Yes| J[Display Error]
    I -->|No| K[Format Result]

    J --> B
    K --> L[Display Result]
    L --> B
```

## Getting Started

### Requirements

- Python 3.x

### Clone the repository

```bash
git clone https://github.com/p-erdaje/python-roadmap.git
```

### Navigate to the project

```bash
cd 01-calculator
```

### Run the application

```bash
python main.py
```

## Example Output

```text
==== Calculator ====

1. Addition
2. Subtraction
3. Multiplication
4. Division
5. Exit

Choose an option: 1

Enter first number: 5
Enter second number: 4

Result: 9
```

## Project Structure

```text
01-calculator/
├── main.py
└── README.md
```

## Concepts Practiced

### Functions

The calculator separates each responsibility into its own function:

- `get_menu_choice()` – Displays the menu and gets the user's choice.
- `get_numbers()` – Reads two numbers from the user.
- `add()` – Returns the sum.
- `subtract()` – Returns the difference.
- `multiply()` – Returns the product.
- `divide()` – Returns the quotient.
- `format_result()` – Formats the output before displaying it.

### Dictionary Function Mapping

Instead of using multiple `if` statements, operations are mapped to functions:

```python
operations = {
    1: add,
    2: subtract,
    3: multiply,
    4: divide,
}
```

This makes the program easier to extend and maintain.

## Testing

The following scenarios were tested:

- [x] Positive numbers
- [x] Negative numbers
- [x] Decimal numbers
- [x] Division by zero
- [x] Invalid menu option
- [x] Exit option

All tests passed successfully.

## Future Improvements

- [ ] Add automated tests using `pytest`
- [ ] Add more mathematical operations
- [ ] Improve input validation
- [ ] Create a GUI version

## Lessons Learned

During this project I learned:

- How to refactor repetitive code into reusable functions.
- How to separate program responsibilities.
- How to use a dictionary to map menu options to functions.
- How to document and test a Python project.