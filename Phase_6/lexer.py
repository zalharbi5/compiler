import re #Python regular expression library
from symbol import lookup, insert, symbol_table

input_file = open("file.exp", "r")
input_text0 = input_file.read()

# Suppose input text = "1 + 2 \t ;"
input_text = re.split(r'([\W])', input_text0)
# => List of tokens after above line = ['1' , ' ', '', '+', ' ', '', '2', ' ', '' '\t', '', ' ', '', ';', '']

input_text = [x for x in input_text if x != '' and x != '\t' and x != ' ']
# => List of tokens after above line = ['1', '+', '2', ';']
# Each entry in input_text represented with 0-based index.

input_index = 0
lineno = 1
tokenval = 0

# ==================== HW1 Bonus ===================
# => Scan through the tokens
while input_index < len(input_text):
    # => Ignoring 1-line comments:
    if input_text[input_index] == '#':
        while input_index < len(input_text) and input_text[input_index] != '\n':
            input_text.pop(input_index)

        if input_index < len(input_text) and input_text[input_index] == '\n':
            input_text.pop(input_index)
            lineno += 1

    # => Ignoring multi-line comments:
    if input_index < len(input_text) and input_text[input_index] == '%':
        while True:
            input_text.pop(input_index)
            if input_text[input_index] == '\n':
                input_text.pop(input_index)
                lineno += 1
            if input_text[input_index] == '%':
                break
        input_text.pop(input_index)

    input_index += 1
# ====================  End HW1  ===================
input_index = 0 # Reset input_index

def lexan():
    global input_index, lineno, tokenval

    if input_index < len(input_text):
        t = input_text[input_index]
        input_index += 1

        if t.isdigit():
            tokenval = int(t)
            return 'NUM'

        if (t == '\n') or (t == '\t') or (t == ' '):
            if t == '\n':
                lineno += 1
            return lexan()

        elif t.isalnum():
            p = lookup(t)
            if p is None:
                p = insert(t, 'ID')
            tokenval = p
            return symbol_table[p].token
        else:
            return t
    else:
        return 'EOF'
