import parser
from symbol import initialize

def main():
    front_end()
    back_end()


def front_end():
    initialize()
    parser.parse()


def back_end():
    pass

if __name__ == '__main__':
    main()