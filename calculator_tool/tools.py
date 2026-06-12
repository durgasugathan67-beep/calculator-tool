"""Simple, safe calculator tool for a LangChain agent."""
import ast
import operator as op
from typing import Any

# Supported operators
operators = {
    ast.Add: op.add,
    ast.Sub: op.sub,
    ast.Mult: op.mul,
    ast.Div: op.truediv,
    ast.Pow: op.pow,
    ast.Mod: op.mod,
    ast.USub: op.neg,
}


def _safe_eval(node: ast.AST) -> Any:
    if isinstance(node, ast.Constant):
        if isinstance(node.value, (int, float)):
            return node.value
        raise ValueError("Only numeric constants are allowed")
    if hasattr(ast, 'Num') and isinstance(node, ast.Num):
        return node.n
    if isinstance(node, ast.BinOp):
        if type(node.op) not in operators:
            raise ValueError(f"Operator {type(node.op)} not allowed")
        left = _safe_eval(node.left)
        right = _safe_eval(node.right)
        return operators[type(node.op)](left, right)
    if isinstance(node, ast.UnaryOp):
        if type(node.op) not in operators:
            raise ValueError(f"Operator {type(node.op)} not allowed")
        return operators[type(node.op)](_safe_eval(node.operand))
    raise ValueError("Unsupported expression")


def safe_eval(expr: str) -> Any:
    """Evaluate a math expression safely (only numbers and basic operators)."""
    expr = expr.strip()
    if not expr:
        raise ValueError("Empty expression")
    parsed = ast.parse(expr, mode="eval")
    return _safe_eval(parsed.body)


def calculator(input: str) -> str:
    """Calculator function suitable for use as a LangChain tool.

    Returns a string result or an error message.
    """
    try:
        result = safe_eval(input)
        return str(result)
    except Exception as e:
        return f"Error: {e}"
