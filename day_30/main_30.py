"""
PYTHON ERRORS CHEAT SHEET
--------------------------------------------------
| Error Type           | Trigger Cause                                     |
|----------------------|---------------------------------------------------|
| SyntaxError          | Code structure is wrong (missing colons, etc.)    |
| IndentationError     | Spaces or tabs are inconsistent                   |
| NameError            | Variable or function name is not defined          |
| TypeError            | Wrong data type for an operation (str + int)      |
| ValueError           | Right type, but inappropriate value (int('abc'))  |
| AttributeError       | Object doesn't have the method you called         |
| KeyError             | Dictionary key does not exist                     |
| IndexError           | List index is out of range                        |
| FileNotFoundError    | The file path provided does not exist             |
| ModuleNotFoundError  | Package is not installed or misspelled            |
| ZeroDivisionError    | Attempted to divide by zero                       |
| PermissionError      | System lacks rights to access/write a file        |
| KeyboardInterrupt    | User stopped the script (Ctrl+C)                  |
| RecursionError       | Function called itself too many times             |
| MemoryError          | The operation exhausted the available RAM         |
--------------------------------------------------
--------------------------------------------------

# Example of how to handle these in code:
try:
    # Potentially "dangerous" code goes here
    result = 10 / 0
except ZeroDivisionError:
    print("Oops! You tried to divide by zero.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
"""
''' go to the project NATO'''