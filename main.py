from lexer import lexer
from parser import parser

print("Mini Compiler - Type 'exit' to quit")
while True:
    try:
        data = input(">> ")
        if data == 'exit':
            break
        parser.parse(data, lexer=lexer)
    except EOFError:
        break
