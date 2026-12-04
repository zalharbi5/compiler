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
        stmt()
    match('EOF')

def stmt():
    global lookahead
    if lookahead == 'ID':
        tok = lexer.tokenval
        match('ID')
        match('=')
        expr()
        emit('ASSIGN', tok)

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

def CS():
    global lookahead
    while lookahead != 'END':
        stmt()
        match(';')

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