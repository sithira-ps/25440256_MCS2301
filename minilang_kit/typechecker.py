"""Type checker for MiniLang (Task 3) - TO BE WRITTEN.

Follow your attribute grammar: the environment `env` is the inherited
attribute (variable name -> type) and the returned type is the synthesised
attribute. Raise TypeCheckError(message) for type errors.
"""

from .ast_nodes import Bool, Node, Num, Var, BinOp, Not, Bool, If, Let, Call, FunDef, Max
from .errors import TypeCheckError  # noqa: F401  (you will need it)

INT, BOOL, FUN = "int", "bool", "int -> int"

ARITH = {"+", "-", "*", "/", "^", "%"}
COMPARE = {"<", "=="}
LOGIC = {"and", "or"}

def type_of(node: Node, env: dict[str, str]) -> str:
    if isinstance(node, Num):
        return INT

    if isinstance(node, Bool):
        return BOOL

    if isinstance(node, Var):
        if node.name not in env:
            raise TypeCheckError(f"undeclared variable '{node.name}'")
        t = env[node.name]
        if t == FUN:
            raise TypeCheckError(f"function '{node.name}' cannot be used as a value")
        return t

    if isinstance(node, BinOp):
        left = type_of(node.left, env)
        right = type_of(node.right, env)
        if node.op in ARITH or node.op in COMPARE:
            if left != INT or right != INT:
                raise TypeCheckError(
                    f"operator '{node.op}' needs two ints, got {left} and {right}"
                )
            return INT if node.op in ARITH else BOOL
        if node.op in LOGIC:
            if left != BOOL or right != BOOL:
                raise TypeCheckError(
                    f"operator '{node.op}' needs two bools, got {left} and {right}"
                )
            return BOOL

    if isinstance(node, Not):
        t = type_of(node.expr, env)
        if t != BOOL:
            raise TypeCheckError(f"'not' needs a bool, got {t}")
        return BOOL

    if isinstance(node, If):
        cond = type_of(node.cond, env)
        if cond != BOOL:
            raise TypeCheckError(f"'if' condition must be bool, got {cond}")
        then_t = type_of(node.then_branch, env)
        else_t = type_of(node.else_branch, env)
        if then_t != else_t:
            raise TypeCheckError(
                f"'if' branches have different types: {then_t} and {else_t}")
        return then_t

    if isinstance(node, Let):
        value_t = type_of(node.value, env)
        new_env = {**env, node.name: value_t}
        return type_of(node.body, new_env)

    if isinstance(node, FunDef):
        body_t = type_of(node.body, {**env, node.param: INT})
        if body_t != INT:
            raise TypeCheckError(
                f"function '{node.name}' must return int, got {body_t}")
        return type_of(node.rest, {**env, node.name: FUN})

    if isinstance(node, Call):
        if node.name not in env:
            raise TypeCheckError(f"undeclared function '{node.name}'")
        if env[node.name] != FUN:
            raise TypeCheckError(f"'{node.name}' is not a function")
        arg_t = type_of(node.arg, env)
        if arg_t != INT:
            raise TypeCheckError(
                f"argument of '{node.name}' must be int, got {arg_t}")
        return INT

    if isinstance(node, Max):
        left = type_of(node.left, env)
        right = type_of(node.right, env)
        if left != INT or right != INT:
            raise TypeCheckError(f"'max' needs two ints, got {left} and {right}")
        return INT
    
    raise NotImplementedError("type checker not implemented yet")

def check(node: Node) -> str:
    return type_of(node, {})
