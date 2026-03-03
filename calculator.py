
#
def calculate(equation):
    try:
        result = eval(equation) # Error
    except Exception as e:
        return None
    return result



while True: 
    equation = input('> ')
    if equation.strip() in ('q', 'exit'):
        break
    else:
        result = calculate(equation) # None
        if result:
            print(result)
        else:
            print('Formula was in the wrong format. Try again.')

