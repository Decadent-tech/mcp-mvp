

from server.server import handle_request

def llm_decision(query: str):
    # Simulating LLM tool selection (replace with real LLM later)
    if any(char.isdigit() for char in query):
        return "calculator", query
    else:
        return "search", query


def run():
    while True:
        query = input("Ask: ")

        tool, input_data = llm_decision(query)

        print(f"[LLM decided tool: {tool}]")

        response = handle_request(tool, input_data)

        print("Response:", response)


if __name__ == "__main__":
    run()