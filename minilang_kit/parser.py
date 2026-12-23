"""Recursive-descent parser for MiniLang (Task 2) - TO BE WRITTEN.

The helper methods below handle the token stream and produce parse errors
in the required format. Write one parse_... method per nonterminal of your
grammar (grammar.ebnf), and rewrite left-recursive rules as loops
(left-associative) or right recursion (right-associative).
"""

from .ast_nodes import Bool, Node, Num, Var, BinOp, Not, If, Let, FunDef, Call, Max
from .errors import ParseError
from .lexer import Token, tokenize


class Parser:
    def __init__(self, tokens: list[Token]):
        self.tokens = tokens
        self.pos = 0

    # ---- helpers ----

    def peek(self) -> Token:
        return self.tokens[self.pos]

    def advance(self) -> Token:
        tok = self.tokens[self.pos]
        if tok.kind != "EOF":
            self.pos += 1
        return tok

    def check(self, kind: str, value: str | None = None) -> bool:
        tok = self.peek()
        return tok.kind == kind and (value is None or tok.value == value)

    def match(self, kind: str, value: str | None = None) -> bool:
        """Consume the next token if it matches; return whether it did."""
        if self.check(kind, value):
            self.advance()
            return True
        return False

    def expect(self, kind: str, value: str | None = None) -> Token:
        """Consume the next token, or raise a parse error at its position."""
        if self.check(kind, value):
            return self.advance()
        tok = self.peek()
        wanted = value if value is not None else kind.lower()
        raise ParseError(tok.line, tok.col, wanted)

    # ---- grammar ----

    def parse_program(self) -> Node:
        node = self.parse_expr()
        self.expect("EOF")  # the whole input must be one expression
        return node

    def parse_expr(self) -> Node:
        if self.check("KEYWORD", "let"):
            return self.parse_let()
        if self.check("KEYWORD", "if"):
            return self.parse_if()
        return self.parse_or()

    def parse_let(self) -> Node:
        self.expect("KEYWORD", "let")  # let
        if self.match("KEYWORD", "fun"):  # let fun
            name = self.expect(
                "IDENT"
            ).value  # the next token must be a name. Consume it. eg: let fun f(x). f(x) is four tokens, not one
            self.expect("OP", "(")
            param = self.expect("IDENT").value
            self.expect("OP", ")")
            self.expect("OP", "=")
            body = self.parse_expr()
            self.expect("KEYWORD", "in")
            rest = self.parse_expr()
            return FunDef(name, param, body, rest)
        name = self.expect("IDENT").value
        self.expect("OP", "=")
        value = self.parse_expr()
        self.expect("KEYWORD", "in")
        body = self.parse_expr()
        return Let(name, value, body)

    def parse_if(self) -> Node:
        self.expect("KEYWORD", "if")
        cond = self.parse_expr()
        self.expect("KEYWORD", "then")
        then_branch = self.parse_expr()
        self.expect("KEYWORD", "else")
        else_branch = self.parse_expr()
        return If(cond, then_branch, else_branch)

    def parse_or(self) -> Node:
        left = self.parse_and()
        while self.check("KEYWORD", "or"):
            op = self.advance().value
            right = self.parse_and()
            left = BinOp(op, left, right)
        return left

    def parse_and(self) -> Node:
        left = self.parse_not()
        while self.check("KEYWORD", "and"):
            op = self.advance().value
            right = self.parse_not()
            left = BinOp(op, left, right)
        return left

    def parse_not(self) -> Node:
        if self.match("KEYWORD", "not"):
            return Not(self.parse_not())
        return self.parse_comparison()

    def parse_comparison(self) -> Node:
        left = self.parse_additive()
        if self.check("OP", "<") or self.check("OP", "=="):
            op = self.advance().value
            right = self.parse_additive()
            left = BinOp(op, left, right)
        return left

    def parse_additive(self) -> Node:
        left = self.parse_multiplicative()
        while self.check("OP", "+") or self.check(
            "OP", "-"
        ):  # asks "is the token at pos of this kind?" without moving.
            op = self.advance().value
            right = self.parse_multiplicative()
            left = BinOp(op, left, right)
        return left

    def parse_multiplicative(self) -> Node:
        left = self.parse_power()
        # asks "is the token at pos of this kind?" without moving.
        while self.check("OP", "*") or self.check("OP", "/") or self.check("OP", "%"):
            op = self.advance().value
            right = self.parse_power()
            left = BinOp(op, left, right)
        return left

    def parse_power(self) -> Node:
        base = self.parse_primary()
        if self.check("OP", "^"):
            op = self.advance().value
            exponent = self.parse_power()
            return BinOp(op, base, exponent)
        return base

    def parse_primary(self) -> Node:
        if self.check("INT"):
            token = (
                self.advance()
            )  # returns the token at pos and moves the bookmark forward by one.
            return Num(int(token.value))
        if self.check("KEYWORD", "true"):
            self.advance()
            return Bool(True)
        if self.check("KEYWORD", "false"):
            self.advance()
            return Bool(False)
        if self.match("KEYWORD", "max"):
            self.expect("OP", "(")
            first = self.parse_expr()
            self.expect("OP", ",")
            second = self.parse_expr()
            self.expect("OP", ")")
            return Max(first, second)
        if self.check("IDENT"):
            token = self.advance()
            if self.match("OP", "("):
                arg = self.parse_expr()
                self.expect("OP", ")")
                return Call(token.value, arg)
            return Var(token.value)
        if self.match("OP", "("):
            inner = self.parse_expr()
            self.expect("OP", ")")
            return inner
        token = self.peek()
        raise ParseError(token.line, token.col, "an expression")


def parse(source: str) -> Node:
    return Parser(tokenize(source)).parse_program()
