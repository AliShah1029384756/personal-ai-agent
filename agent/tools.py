from datetime import datetime
from zoneinfo import ZoneInfo
from langchain_core.tools import tool
from langchain_community.tools import DuckDuckGoSearchRun, WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper
import ast
import operator
import math

# ---------- Web Search ----------
search = DuckDuckGoSearchRun()

@tool
def web_search(query: str) -> str:
    """Search the web for current information, news, facts, or anything that needs up-to-date data."""
    try:
        result = search.invoke(query)
        return result if result else "No results found."
    except Exception as e:
        return f"Search error: {str(e)}"

# ---------- Wikipedia ----------
wikipedia = WikipediaQueryRun(api_wrapper=WikipediaAPIWrapper(top_k_results=2, doc_content_chars_max=2000))

@tool
def wikipedia_search(query: str) -> str:
    """Search Wikipedia for reliable background knowledge, definitions, history, and summaries of topics."""
    try:
        result = wikipedia.invoke(query)
        return result if result else "No Wikipedia results found."
    except Exception as e:
        return f"Wikipedia error: {str(e)}"

# ---------- Calculator ----------
SAFE_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.Mod: operator.mod,
}

SAFE_FUNCTIONS = {
    "sqrt": math.sqrt,
    "sin": math.sin,
    "cos": math.cos,
    "tan": math.tan,
    "log": math.log,
    "log10": math.log10,
    "exp": math.exp,
    "abs": abs,
    "round": round,
}

def _safe_eval(node):
    if isinstance(node, ast.Expression):
        return _safe_eval(node.body)
    elif isinstance(node, ast.Constant):
        return node.value
    elif isinstance(node, ast.Num):  # for older Python
        return node.n
    elif isinstance(node, ast.BinOp):
        left = _safe_eval(node.left)
        right = _safe_eval(node.right)
        op = SAFE_OPERATORS.get(type(node.op))
        if op is None:
            raise ValueError(f"Unsupported operator: {type(node.op)}")
        return op(left, right)
    elif isinstance(node, ast.UnaryOp):
        operand = _safe_eval(node.operand)
        op = SAFE_OPERATORS.get(type(node.op))
        if op is None:
            raise ValueError(f"Unsupported unary operator")
        return op(operand)
    elif isinstance(node, ast.Call):
        if isinstance(node.func, ast.Name) and node.func.id in SAFE_FUNCTIONS:
            args = [_safe_eval(arg) for arg in node.args]
            return SAFE_FUNCTIONS[node.func.id](*args)
        raise ValueError("Function not allowed")
    else:
        raise ValueError(f"Unsupported expression: {type(node)}")

@tool
def calculator(expression: str) -> str:
    """Evaluate a mathematical expression. Supports +, -, *, /, **, %, sqrt, sin, cos, tan, log, etc.
    Example: '25 * 48 + 17' or 'sqrt(144) + 10'
    """
    try:
        tree = ast.parse(expression, mode="eval")
        result = _safe_eval(tree)
        return str(result)
    except Exception as e:
        return f"Calculation error: {str(e)}"

# ---------- Current Time ----------
@tool
def get_current_time(timezone: str = "Asia/Karachi") -> str:
    """Get the current date and time. Default timezone is Asia/Karachi (Pakistan).
    You can pass other timezones like 'UTC', 'America/New_York', 'Europe/London'.
    """
    try:
        tz = ZoneInfo(timezone)
        now = datetime.now(tz)
        return now.strftime("%Y-%m-%d %H:%M:%S %Z (Timezone: %z)")
    except Exception as e:
        return f"Time error: {str(e)}. Try a valid timezone like 'Asia/Karachi' or 'UTC'."

# ---------- Safe Python Executor ----------
@tool
def run_python_code(code: str) -> str:
    """Execute a short Python code snippet and return the output.
    Use this for testing small functions, calculations, or simple scripts.
    Do NOT use for long-running or dangerous code.
    """
    allowed_builtins = {
        "print": print,
        "len": len,
        "range": range,
        "str": str,
        "int": int,
        "float": float,
        "list": list,
        "dict": dict,
        "sum": sum,
        "min": min,
        "max": max,
        "abs": abs,
        "round": round,
        "sorted": sorted,
        "enumerate": enumerate,
        "zip": zip,
        "True": True,
        "False": False,
        "None": None,
    }

    local_vars = {}
    try:
        from io import StringIO
        import sys

        old_stdout = sys.stdout
        sys.stdout = mystdout = StringIO()

        exec(code, {"__builtins__": allowed_builtins}, local_vars)

        sys.stdout = old_stdout
        output = mystdout.getvalue()

        result_parts = []
        if output.strip():
            result_parts.append(f"Output:\n{output.strip()}")

        if local_vars:
            clean = {k: v for k, v in local_vars.items() if not k.startswith("_")}
            if clean:
                result_parts.append(f"Variables: {clean}")

        return "\n".join(result_parts) if result_parts else "Code executed successfully (no output)."
    except Exception as e:
        return f"Execution error: {type(e).__name__}: {str(e)}"

# Collect all tools
TOOLS = [web_search, wikipedia_search, calculator, get_current_time, run_python_code]
