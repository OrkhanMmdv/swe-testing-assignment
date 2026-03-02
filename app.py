from quick_calc import QuickCalc

def process_input(a, operator, b):
    calc = QuickCalc()
    
    if operator == "+":
        return calc.add(a, b)
    elif operator == "-":
        return calc.subtract(a, b)
    elif operator == "*":
        return calc.multiply(a, b)
    elif operator == "/":
        return calc.divide(a, b)
    else:
        raise ValueError("Invalid operator")