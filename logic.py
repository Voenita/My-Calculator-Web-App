def calculate(expression):
    try:
        expression = expression.replace(" ", "")  

        
        op_index = None
        for i, char in enumerate(expression):
            if char in "+-*/" and i != 0:  
                op_index = i
                op = char
                break

        if op_index is None:
            return "Error"

        
        a_str = expression[:op_index]
        b_str = expression[op_index + 1:]

        a = float(a_str)
        b = float(b_str)

       
        match op:
            case "+":
                result = a + b
            case "-":
                result = a - b
            case "*":
                result = a * b
            case "/":
                if b == 0:
                    return "Error: Division by zero"
                result = a / b

        
        if result.is_integer():
            return int(result)
        return result

    except Exception:
        return "Error"