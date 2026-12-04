from symbol import symbol_table
output_file1 = open('file.obj', 'w')
output_file2 = open('file.il', 'w')

def emit(token, attribute=None):
    match token:
        case '+':
            # Output:
            output_file1.write('+ ')
            # Intermediate:
            output_file2.write('pop r1\npop r2\nadd r2, r1\npush r2\n')

        case '-':
            # Output:
            output_file1.write('- ')
            # Intermediate:
            output_file2.write('pop r1\npop r2\nsub r2, r1\npush r2\n')

        case '*':
            # Output:
            output_file1.write('* ')
            # Intermediate:
            output_file2.write('pop r1\npop r2\nmul r2, r1\npush r2\n')

        case '/':
            # Output:
            output_file1.write('/ ')
            # Intermediate:
            output_file2.write('pop r1\npop r2\ndiv r2, r1\npush r2\n')

        case 'MOD':
            # Output:
            output_file1.write('mod ')
            # Intermediate:
            output_file2.write('pop r1\npop r2\nmod r2, r1\npush r2\n')

        case 'DIV':
            # Output:
            output_file1.write('div ')
            # Intermediate:
            output_file2.write('pop r1\npop r2\ndiv r2, r1\npush r2\n')

        case 'NUM':
            # Output:
            output_file1.write(str(attribute) + ' ')
            # Intermediate:
            output_file2.write('push ' + str(attribute) + '\n')

        case 'ID':
            # Output:
            output_file1.write(symbol_table[attribute].string + ' ')
            # Intermediate:
            output_file2.write('push ' + symbol_table[attribute].string + '\n')

        case 'IF1':
            output_file2.write('pop r2\ncmp r2,0\nbe else\n')

        case 'IF2':
            output_file2.write('else:\n')

        case 'W1':
           output_file2.write('while:\n')

        case 'W2':
           output_file2.write('pop r2\ncmp r2,0\nbe endwhile\n')

        case 'W3':
           output_file2.write('b while\nendwhile:\n')

        case 'ASSIGN':
            output_file2.write('pop ' + symbol_table[attribute].string + '\n')

        case 'FUNC':
            output_file2.write(symbol_table[attribute].string + ':\n')

        case 'RET':
            output_file2.write('ret\n')

        case 'MAIN':
            output_file2.write('main:\n')

        case 'EXIT':
            output_file2.write('exit\n')

        case 'CALL':
            output_file2.write('call ' + symbol_table[attribute].string + '\n')

        case _:
            pass