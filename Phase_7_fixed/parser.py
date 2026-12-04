import lexer
from emitter import emit

file_input  = open('file.exp', 'r')
file_output = open('file.obj', 'w')
file_error  = open('file.err', 'w')
input_text0 = file_input.read()

lookahead = ''

def parse():
    global lookahead
    lookahead = lexer.lexan()
    while lookahead != 'EOF':
        if lookahead == 'VOID':
            match('VOID')
            FuncDec()
        else:
            stmt()
    # match('EOF')

def FuncDec():
    if lookahead == 'MAIN':
        match('MAIN')
        emit('MAIN')
        match('(')
        match(')')
        match('BEGIN')
        CS()
        match('END')
        match('.')
        emit('EXIT')

    elif lookahead == 'ID':
        emit('FUNC', lexer.tokenval)
        match('ID')
        match('(')
        match(')')
        match('BEGIN')
        CS()
        match('END')
        match(';')
        emit('RET')

tok = None
def stmt():
    global tok
    if lookahead == 'ID':
        tok = lexer.tokenval
        match('ID')
        restID()

    elif lookahead == 'IF':
        match('IF')
        match('(')
        expr()
        match(')')
        emit('IF1')
        match('THEN')
        stmt()
        emit('IF2')

    elif lookahead == 'WHILE':
        match('WHILE')
        emit('W1')
        match('(')
        expr()
        match(')')
        emit('W2')
        match('DO')
        stmt()
        emit('W3')

    elif lookahead == 'BEGIN':
        match('BEGIN')
        CS()
        match('END')

    else :
        error()

def restID():
    if lookahead == '=':
        match('=')
        expr()
        emit('ASSIGN', tok)

    elif lookahead == '(':
        match('(')
        match(')')
        emit('CALL', tok)
    match(';')

def CS():
    while lookahead != 'END':
        stmt()
        # match(';')

def expr():
    term()
    moreterms()

def term():
    factor()
    morefactors()

def moreterms():
    if lookahead == '+':
        match('+')
        term()
        emit('+')
        moreterms()

    elif lookahead == '-':
        match('-')
        term()
        emit('-')
        moreterms()

def factor():
    if lookahead == '(':
        match('(')
        expr()
        match(')')

    elif lookahead == 'ID':
        emit('ID', lexer.tokenval)
        match('ID')

    elif lookahead == 'NUM':
        emit('NUM', lexer.tokenval)
        match('NUM')

def morefactors():
    if lookahead == '*':
        match('*')
        factor()
        emit('*')
        morefactors()

    elif lookahead == '/':
        match('/')
        factor()
        emit('/')
        morefactors()

    elif lookahead == 'DIV':
        match('DIV')
        factor()
        emit('DIV')
        morefactors()

    elif lookahead == 'MOD':
        match('MOD')
        factor()
        emit('MOD')
        morefactors()

def error():
    file_error.write('Line ' + str(lexer.lineno) + ': Syntax Error\n')

def match(token):
    global lookahead
    if lookahead == token:
        lookahead = lexer.lexan()
    else:
        error()