"""
Phase 1: Implement simple grammar
expr -> term rest
rest -> + term rest { print('+') }
rest -> - term rest { print('-') }
rest -> ع
term -> 0 { print('0') }
term -> 1 { print('1') }
... to 9
"""

input_text = '11 + 2 - 5'
input_index = 0
lookahead = ''

def lexan():
    global input_index
    if input_index < len(input_text):
        t = input_text[input_index]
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
    print('Syntax Error.')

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
