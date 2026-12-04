"""
Phase 2: Ignore spaces
Ex:
1    + 5 -
4
"""

input_text = '1 + \t 5 - 4'
input_index = 0
lookahead = ''
lineno = 1

def lexan():
    global input_index, lineno

    while True:
        if input_index < len(input_text):
            t = input_text[input_index]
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
    if lookahead.isdigit():
        print(lookahead, end=' ')
        match(lookahead)
    else:
        error()

if __name__ == '__main__':
    main()
