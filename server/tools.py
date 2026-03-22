def calculator(expression: str) -> str:
    try:
        result = eval(expression)
        return str(result)
    except Exception as e:
        return f"Error: {str(e)}"


def simple_search(query: str) -> str:
    # mock search (later replace with real API)
    data = {
        "india gdp": "India GDP is approx $3.7 trillion",
        "python": "Python is a programming language"
    }
    return data.get(query.lower(), "No results found")