import difflib

def get_text_diff(old_code: str, new_code: str):
    """Return unified diff between two code versions."""
    old_lines = old_code.splitlines()
    new_lines = new_code.splitlines()
    diff = difflib.unified_diff(old_lines, new_lines, fromfile='old', tofile='new', lineterm='')
    return "\n".join(diff)

if __name__ == "__main__":
    old = """def add(x, y):\n    return x + y"""
    new = """def add(x, y):\n    return x + y + 1"""
    print(get_text_diff(old, new))
