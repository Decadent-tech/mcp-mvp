from .tools import calculator, simple_search

TOOLS = {
    "calculator": calculator,
    "search": simple_search
}

def handle_request(tool_name, input_data):
    if tool_name in TOOLS:
        return TOOLS[tool_name](input_data)
    return "Tool not found"