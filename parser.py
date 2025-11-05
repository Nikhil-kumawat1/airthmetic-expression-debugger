import ply.yacc as yacc
from lexer import tokens

symbol_table = {}

# Assignment rule
def p_statement_assign(p):
    'statement : ID ASSIGN expression SEMICOLON'
    symbol_table[p[1]] = p[3]
    print(f"{p[1]} = {p[3]}")

# Arithmetic expressions
def p_expression_binop(p):
    '''expression : expression PLUS expression
                  | expression MINUS expression
                  | expression TIMES expression
                  | expression DIVIDE expression'''
    if not isinstance(p[1], int) or not isinstance(p[3], int):
        print("Type Error: Operands must be integers")
        p[0] = 0
    else:
        if p[2] == '+':
            p[0] = p[1] + p[3]
        elif p[2] == '-':
            p[0] = p[1] - p[3]
        elif p[2] == '*':
            p[0] = p[1] * p[3]
        elif p[2] == '/':
            p[0] = p[1] // p[3]

# Numbers
def p_expression_number(p):
    'expression : NUMBER'
    p[0] = p[1]

# Variables
def p_expression_id(p):
    'expression : ID'
    if p[1] not in symbol_table:
        print(f"Semantic Error: Undeclared variable '{p[1]}'")
        p[0] = 0
    else:
        p[0] = symbol_table[p[1]]

# Parentheses
def p_expression_group(p):
    'expression : LPAREN expression RPAREN'
    p[0] = p[2]

# Multiple statements (optional)
def p_statement_expr(p):
    'statement : expression SEMICOLON'
    print(f"Result: {p[1]}")

def p_error(p):
    print("Syntax Error")

parser = yacc.yacc()
