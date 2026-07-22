\# Python Calculator (CLI)



A simple command-line calculator built with Python.



This project is part of my Python learning roadmap, focusing on:

\- Functions

\- User input handling

\- Conditional statements

\- Loops

\- Dictionary-based function mapping

\- Code refactoring

\- Basic testing



\---



\## Features



\- Addition

\- Subtraction

\- Multiplication

\- Division

\- Continuous calculation until exit

\- Decimal number support

\- Negative number support

\- Dictionary-based operation dispatch

\- Division by zero handling

\- Invalid option handling

\- Clean formatted output



\---



\## Workflow



```mermaid

flowchart TD

&#x20;   A\[Start] --> B\[Display Menu]

&#x20;   B --> C\[Get User Choice]

&#x20;   C --> D{Exit?}



&#x20;   D -->|Yes| E\[Exit Program]

&#x20;   D -->|No| F\[Lookup Operation]



&#x20;   F --> G\[Get Numbers]

&#x20;   G --> H\[Execute Operation]

&#x20;   H --> I{Result is None?}



&#x20;   I -->|Yes| J\[Display Error]

&#x20;   I -->|No| K\[Format Result]



&#x20;   J --> B

&#x20;   K --> L\[Display Result]

&#x20;   L --> B

```



\---



\## How to Run



\### Requirements



\- Python 3.x



\### Run the program



Clone the repository:



```bash

git clone <repository-url>

```



Navigate to the calculator folder:



```bash

cd 01-calculator

```



Run:



```bash

python main.py

```



\---



\## Example Output



```text

==== Calculator ====



1\. Addition

2\. Subtraction

3\. Multiplication

4\. Division

5\. Exit



Choose an option: 1



Enter first number: 5

Enter second number: 4



Result: 9

```



\---



\## Project Structure



```text

01-calculator/

│

├── main.py

└── README.md

```



\---



\## Concepts Practiced



\### Functions



The calculator uses separate functions for each responsibility:



\- `get\_menu\_choice()` - Displays the menu and gets the user's choice.

\- `get\_numbers()` - Gets two numbers from the user.

\- `add()` - Performs addition.

\- `subtract()` - Performs subtraction.

\- `multiply()` - Performs multiplication.

\- `divide()` - Performs division.

\- `format\_result()` - Formats the output before displaying it.



\### Dictionary Function Mapping



Operations are mapped using a dictionary:



```python

operations = {

&#x20;   1: add,

&#x20;   2: subtract,

&#x20;   3: multiply,

&#x20;   4: divide

}

```



This allows the program to select and execute functions dynamically.



\---



\## Testing



Tested scenarios:



\- Positive numbers

\- Negative numbers

\- Decimal numbers

\- Division by zero

\- Invalid menu option

\- Exit option



All tests passed.



\---



\## Future Improvements



Possible improvements:



\- Add automated tests using `pytest`

\- Add more mathematical operations

\- Improve input validation

\- Create GUI version



\---



\## Lessons Learned



During this project I learned:



\- How to refactor repetitive code into reusable functions.

\- How to separate program responsibilities.

\- How to use a dictionary to map menu options to functions.

\- How to document and test a Python project.

