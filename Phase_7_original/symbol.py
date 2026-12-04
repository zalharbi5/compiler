class entry:
    def __init__(self, string, token): #Each entry contains a string and token
        self.string = string
        self.token = token

symbol_table = []


def lookup(string):
    """
    param: string
    return: index if found, None otherwise
    """
    for i in range(len(symbol_table)):
        if string == symbol_table[i].string:
            return i
    return None


def insert(string, token):
    symbol_table.append(entry(string, token))
    return len(symbol_table) - 1


keywords = [ entry(string='mod', token='MOD'),
             entry(string='div', token='DIV'),
             entry(string='if', token='IF'),
             entry(string='then', token='THEN'),
             entry(string='while', token='WHILE'),
             entry(string='do', token='DO'),
             entry(string='begin', token='BEGIN'),
             entry(string='end', token='END'),
             entry(string='void', token='VOID'),
             entry(string='main', token='MAIN'),
             ]

def initialize():
    for elm in keywords:
        insert(elm.string, elm.token)