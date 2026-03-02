# Quick-Calc

Quick-Calc is a simple calculator application that supports addition, subtraction, multiplication, division (with safe handling for division by zero), and a clear/reset operation.

This repository was created for the **Advanced Software Engineering – Software Engineering & Testing** assignment and demonstrates clean code structure, unit testing, integration testing, and professional Git usage.

---

## Features

- Addition  
- Subtraction  
- Multiplication  
- Division (with division-by-zero protection)  
- Clear/reset functionality  

---

## Project Structure

- `quick_calc.py` – Core calculation logic  
- `app.py` – Input-processing layer (used for integration testing)  
- `tests/` – Unit and integration tests  
- `README.md` – Project documentation  
- `TESTING.md` – Testing strategy and lecture concept analysis  

---

## Requirements

- Python 3.10 or higher  

---

## Install Dependencies

```bash
pip install pytest
```

---

## Run Tests

```bash
python -m pytest
```

All tests should pass successfully.

---

## Example Usage

```python
from app import process_input

result = process_input(5, "+", 3)
print(result)  # Output: 8
```

---

## Testing Framework

This project uses **pytest** because it provides:

- Simple function-based tests  
- Clear assertion output  
- Flexible fixtures  
- Clean and readable test structure  

---

## Version

Current release: **v1.0.0**

Includes:
- Full calculator implementation  
- 8 unit tests  
- 2 integration tests  
- Complete documentation  