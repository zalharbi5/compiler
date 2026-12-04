from lexer import lexan
import parser


def main():
    front_end()
    back_end()


def front_end():
    parser.lookahead = lexan()
    parser.parse()


def back_end():
    pass

if __name__ == '__main__':
    main()
