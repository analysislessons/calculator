
#
def calculate(equation):
    try:
        result = eval(equation) # Error
    except Exception as e:
        return None
    return result

def _print_ops_list():
    print('\nOperators:')
    print('* - multiplication')
    print('/ - division')
    print('- - subtraction')
    print('+ - addition')
    print('** or ^ - power')
_print_ops_list()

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

