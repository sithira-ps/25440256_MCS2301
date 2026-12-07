"""Type checker for MiniLang (Task 3) - TO BE WRITTEN.

Follow your attribute grammar: the environment `env` is the inherited
attribute (variable name -> type) and the returned type is the synthesised
attribute. Raise TypeCheckError(message) for type errors.
"""
from .ast_nodes import Bool, Node, Num, Var
from .errors import TypeCheckError  # noqa: F401  (you will need it)

INT, BOOL, FUN = "int", "bool", "int -> int"


def type_of(node: Node, env: dict[str, str]) -> str:
    if isinstance(node, Num):
        return INT
    if isinstance(node, Bool):
        return BOOL
    if isinstance(node, Var):
        if node.name not in env:
            raise TypeCheckError(f"undeclared variable '{node.name}'")
        return env[node.name]
    raise NotImplementedError("type checker not implemented yet")


def check(node: Node) -> str:
    return type_of(node, {})
