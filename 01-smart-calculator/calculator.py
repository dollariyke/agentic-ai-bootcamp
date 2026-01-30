def parse_number(text:str) -> float:
    """
    Convert user input to a float.
    Raises ValueError if not a valid number.
    """
    return float(text)

def calculate(a: float, op: str, b: float) -> float:
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/":
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return a / b
    raise ValueError("Invalid operator. Use one of: + - * /")



def main() -> None:
    print("=== Smart Calculator ===")
    print("Type 'q' at any prompt to quit.\n")

    while True:
        raw_a = input("Enter first number: ").strip()
        if raw_a.lower() == "q":
            break

        raw_op = input("Enter operator (+ - * /): ").strip()
        if raw_op.lower() == "q":
            break

        raw_b = input("Enter second number: ").strip()
        if raw_b.lower() == "q":
            break

        try:
            a = parse_number(raw_a)
            b = parse_number(raw_b)
            result = calculate(a, raw_op, b)
            # Display integers cleanly (e.g., 4.0 -> 4)
            if result.is_integer():
                print(f"Result: {int(result)}\n")
            else:
                print(f"Result: {result}\n")
        except ValueError as e:
            print(f"Input error: {e}\n")
        except ZeroDivisionError as e:
            print(f"Math error: {e}\n")

    print("\nGoodbye!")


if __name__ == "__main__":
    main()    
