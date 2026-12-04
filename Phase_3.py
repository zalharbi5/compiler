import re
"""
Phase 3: Processing numbers

1- The token of all numbers is the string NUM
2- The value of each number is put in a common global variable called tokenval
3- As the grammar was modified the parser will be modified accordingly with the lexical analyzer
which should put the value of the number in tokenval and return the token NUM when reading an integer.
4- The first thing that we can do is to split the input in a list of words. Note that we can use several ways to do so.
Here we are using regular expression. The first string is put in input_text() and parsed in input_text.
Put a breakpoint in line following input_text and run with debug and check the list.
The list contains spaces and empty strings. We can remove all of them before starting.

New grammar:
expr -> term rest
rest -> term { print('+') }
rest -> term { print('-') }
rest -> ع
term -> NUM { print(NUM.value) }
"""

input_text0 = '1600' + '\n' + ' +2025  -' + '\t' + '5'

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
    print('Line ' + str(lineno) + ': Syntax Error.')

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
        print('+', end=' ')
        rest()
    elif lookahead == '-':
        match('-')
        term()
        print('-', end=' ')
        rest()

def term():
    # term -> 0 { print('0') }
    # term -> 1 { print('1') }
    # ... to 9
    if lookahead == 'NUM':
        print(tokenval, end=' ')
        match(lookahead)
    else:
        error()

if __name__ == '__main__':
    main()