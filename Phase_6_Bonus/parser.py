import lexer
from emitter import emit, output_file1

file_input  = open('file.exp', 'r')
file_output = open('file.obj', 'w')
file_error  = open('file.err', 'w')
input_text0 = file_input.read()

lookahead = ''

if_ctr = 0
while_ctr = 0


def parse():
    global lookahead
    lookahead = lexer.lexan()
    while lookahead != 'EOF':
        stmt()

def stmt():
    global lookahead, if_ctr, while_ctr
    if lookahead == 'ID':
        tok = lexer.tokenval
        match('ID')
        match('=')
        expr()
        match(';')
        output_file1.write('\n')
        emit('=', tok)

    elif lookahead == 'IF':
        if_ctr += 1
        temp = if_ctr
        match('IF')
        match('(')
        expr()
        match(')')
        emit('IF1', temp)
        match('THEN')
        stmt()
        emit('IF2', temp)

    elif lookahead == 'WHILE':
        while_ctr += 1
        temp = while_ctr
        match('WHILE')
        emit('W1', temp)
        match('(')
        expr()
        match(')')
        emit('W2', temp)
        match('DO')
        stmt()
        emit('W3', temp)

    elif lookahead == 'BEGIN':
        match('BEGIN')
        while lookahead != 'END':
            stmt()
        match('END')

    elif lookahead.isalnum():
        expr()
        match(';')
        output_file1.write('\n')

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