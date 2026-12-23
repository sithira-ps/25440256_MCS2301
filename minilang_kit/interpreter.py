"""Interpreter for MiniLang (Task 4) - TO BE WRITTEN.

scope is 'static' or 'dynamic'. Raise RuntimeErrorML(message) for run-time
errors such as division by zero.

Integer division rounds toward zero, so (0 - 7) / 2 is -3. Python's // rounds
down (-7 // 2 is -4), so do not use it directly for negative operands.
A negative exponent in ^ is a run-time error.
"""

from .ast_nodes import Node, BinOp, Bool, If, Let, Not, Num, Var, Call, FunDef, Max
from .errors import RuntimeErrorML  # noqa: F401  (you will need it)


class Function:
    def __init__(self, param, body, env):
        self.param = param
        self.body = body
        self.env = env


def divide(a: int, b: int) -> int:
    if b == 0:
        raise RuntimeErrorML("division by zero")
    q = abs(a) // abs(b)
    return q if (a < 0) == (b < 0) else -q


def modulo(a: int, b: int) -> int:
    if b == 0:
        raise RuntimeErrorML("modulo by zero")
    return a - b * divide(a, b)


def power(a: int, b: int) -> int:
    if b < 0:
        raise RuntimeErrorML("negative exponent")
    return a**b


def evaluate(node: Node, env: dict, scope: str):
    if isinstance(node, Num):
        return node.value
    if isinstance(node, Bool):
        return node.value
    if isinstance(node, Var):
        return env[node.name]
    if isinstance(node, Not):
        return not evaluate(node.expr, env, scope)
    if isinstance(node, BinOp):
        if node.op == "and":
            return evaluate(node.left, env, scope) and evaluate(node.right, env, scope)
        if node.op == "or":
            return evaluate(node.left, env, scope) or evaluate(node.right, env, scope)
        left = evaluate(node.left, env, scope)
        right = evaluate(node.right, env, scope)
        if node.op == "+":
            return left + right
        if node.op == "-":
            return left - right
        if node.op == "*":
            return left * right
        if node.op == "/":
            return divide(left, right)
        if node.op == "<":
            return left < right
        if node.op == "==":
            return left == right
        if node.op == "%":
            return modulo(left, right)
        if node.op == "^":
            return power(left, right)
    if isinstance(node, If):
        if evaluate(node.cond, env, scope):
            return evaluate(node.then_branch, env, scope)
        return evaluate(node.else_branch, env, scope)
    if isinstance(node, Let):
        value = evaluate(node.value, env, scope)
        return evaluate(node.body, {**env, node.name: value}, scope)
    if isinstance(node, FunDef):
        func = Function(node.param, node.body, env)
        return evaluate(node.rest, {**env, node.name: func}, scope)
    if isinstance(node, Call):
        func = env[node.name]
        arg = evaluate(node.arg, env, scope)
        if scope == "static":
            call_env = {**func.env, func.param: arg}
        else:
            call_env = {**env, func.param: arg}
        return evaluate(func.body, call_env, scope)
    if isinstance(node, Max):
        return max(evaluate(node.left, env, scope), evaluate(node.right, env, scope))

    raise NotImplementedError("interpreter not implemented yet")


def format_value(value) -> str:
    """Print values as required: 7, true or false."""
    if isinstance(value, bool):
        return "true" if value else "false"
    return str(value)
