# ast_diff.py
import ast
from typing import Set, Tuple

def extract_defs_and_calls(source: str):
    """
    Extract top-level function/class names and simple operations from AST.
    Returns a tuple: (set of func names, set of class names, set of node types present)
    """
    tree = ast.parse(source)
    funcs, classes, nodes = set(), set(), set()
    for node in ast.walk(tree):
        nodes.add(type(node).__name__)
        if isinstance(node, ast.FunctionDef):
            funcs.add(node.name)
        if isinstance(node, ast.ClassDef):
            classes.add(node.name)
    return funcs, classes, nodes

def ast_summary_diff(old_src: str, new_src: str):
    old_funcs, old_classes, old_nodes = extract_defs_and_calls(old_src)
    new_funcs, new_classes, new_nodes = extract_defs_and_calls(new_src)

    added_funcs = new_funcs - old_funcs
    removed_funcs = old_funcs - new_funcs
    added_classes = new_classes - old_classes
    removed_classes = old_classes - new_classes
    added_node_types = new_nodes - old_nodes
    removed_node_types = old_nodes - new_nodes

    summary = {
        "added_functions": list(added_funcs),
        "removed_functions": list(removed_funcs),
        "added_classes": list(added_classes),
        "removed_classes": list(removed_classes),
        "added_ast_node_types": list(added_node_types)[:20],
        "removed_ast_node_types": list(removed_node_types)[:20]
    }
    return summary

if __name__ == "__main__":
    old = """
def add(x, y):
    return x + y
"""
    new = """
def add(x, y):
    # changed to handle ints
    return int(x) + int(y)

def sub(x, y):
    return x - y
"""
    import json
    print(json.dumps(ast_summary_diff(old, new), indent=2))
