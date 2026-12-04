import re
"""
Phase 4: separate files.
Input file, output file, and error file:
in this phase  the changes are made only for the input. instead of using the keyboard and the screen,
We add a new function called init() to read from the inputfile and to initialize settings at the start of the compiler
Update term() and rest() to write into outputfile and error to write into errorfile
"""
# Use try to check if a file exist or not.
try:
    file_input = open('file.exp', 'r') # r = reading, if it doesn't exist it will cause an error
except:
    print("the file does not exist")

file_output = open('file.obj', 'w')  # w = write, if it doesn't exist it will be created
file_il = open ('file.il', 'w') # intermediate language file
file_error = open('file.err', 'w')


input_text0 = file_input.read()

input_text = re.split(r'([\W])', input_text0)
#
input_text = [x for x in input_text if (x != '') and (x != '\t') and (x != ' ')]

input_index = 0
lookahead = ''
lineno = 1
tokenval = 0

def lexan():
    global input_index, lineno, tokenval

    while True:
        if input_index < len(input_text):
            t = input_text[input_index]
            if t.isdigit():
                tokenval = int(t)
                input_index += 1
                return 'NUM'
            if (t == ' ') or (t == '\t'):
                input_index += 1
            elif (t == '\n'):
                input_index += 1
                lineno += 1
            else:
                input_index += 1
                return t
        else:
            return 'EOF'

def match(token):
    global lookahead

    if (lookahead == token):
        lookahead = lexan()
    else:
        error()

def error():
    file_error.write('Line ' + str(lineno) + ': Syntax Error.')

def main():
    global lookahead
    lookahead = lexan()
    expr()

def expr():
    # expr -> term rest
    term()
    rest()

def rest():
    # rest -> + term { print('+') } rest
    # rest -> - term { print('-') } rest
    # rest -> ع
    if lookahead == '+':
        match('+')
        term()
        file_output.write('+ ')
        # to inermediate language
        file_il.write('pop r1\npop r2\nadd r2, r1\n push r2\n')

        rest()
    elif lookahead == '-':
        match('-')
        term()
        file_output.write('- ')
        # to intermediate language
        file_il.write('pop r1\npop e2\nsub r2, r1\n push r2\n')
        rest()

def term():
    # term -> 0 { print('0') }
    # term -> 1 { print('1') }
    # ... to 9
    if lookahead == 'NUM':
        file_output.write(str(tokenval) + ' ')
        # to intermediate language
        file_il.write('push ' + str(tokenval) + '\n')
        match(lookahead)
    else:
        error()

if __name__ == '__main__':
    main()