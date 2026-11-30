"""Cute Calculator - command line version"""
def calc(expr: str) -> float:
    allowed=set("0123456789+-*/.() ")
    if not set(expr) <= allowed: raise ValueError("Only numbers and +-*/.() allowed")
    return eval(expr, {"__builtins__": {}}, {})
if __name__=="__main__":
    print("2 + 3 * 4 =", calc("2 + 3 * 4"))
    print("Calculator ready. Use calc('10 / 2') in your code.")
