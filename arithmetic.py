"""Evaluate numeric calculator expressions without executing Python code."""

import ast
import math
import operator

_BINARY = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}
_UNARY = {ast.UAdd: operator.pos, ast.USub: operator.neg}
_MAX_LENGTH = 256
_MAX_NODES = 64
_MAX_INT_BITS = 1024
_MAX_EXPONENT = 100


def _checked(value):
    if type(value) is int and value.bit_length() <= _MAX_INT_BITS:
        return value
    if type(value) is float and math.isfinite(value):
        return value
    raise ValueError("Result is not a supported finite number")


def _evaluate(node):
    if isinstance(node, ast.Constant):
        return _checked(node.value)
    if isinstance(node, ast.UnaryOp) and type(node.op) in _UNARY:
        return _checked(_UNARY[type(node.op)](_evaluate(node.operand)))
    if isinstance(node, ast.BinOp) and type(node.op) in _BINARY:
        left, right = _evaluate(node.left), _evaluate(node.right)
        if isinstance(node.op, ast.Pow):
            if abs(right) > _MAX_EXPONENT:
                raise ValueError("Exponent is too large")
            if type(left) is int and type(right) is int and right >= 0:
                if left.bit_length() * right > _MAX_INT_BITS:
                    raise ValueError("Result is too large")
        return _checked(_BINARY[type(node.op)](left, right))
    raise ValueError("Only numeric arithmetic is supported")


def evaluate_expression(expression):
    """Accept finite numbers, parentheses and supported arithmetic operators."""
    expression = expression.strip()
    if not expression or len(expression) > _MAX_LENGTH:
        raise ValueError("Invalid expression length")
    tree = ast.parse(expression, mode="eval")
    if sum(1 for _ in ast.walk(tree)) > _MAX_NODES:
        raise ValueError("Expression is too complex")
    return _evaluate(tree.body)
