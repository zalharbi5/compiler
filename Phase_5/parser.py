import lexer
from emitter import emit
from symbol import *
from emitter import output_file1

file_input  = open('file.exp', 'r')
#file_output = open('file.obj', 'w')
file_error  = open('file.err', 'w')
input_text0 = file_input.read()

lookahead = ''

def parse():
    initialize()
    while lookahead != 'EOF':
        expr()
        match(';')
        output_file1.write('\n')
        #file_output.write('\n')

def expr():
    term()
    moreterms()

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

def term():
    factor()
    morefactors()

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
    file_error.write('line:' + str(lexer.lineno) + ' syntax error')

def match(token):
    global lookahead
    if lookahead == token:
        lookahead = lexer.lexan()
    else:
        error()