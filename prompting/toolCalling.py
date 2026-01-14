import warnings
warnings.filterwarnings("ignore", category=UserWarning, module="pydantic.main")

from dotenv import load_dotenv
import os
from litellm import completion
from typing import List, Dict
import json

# Our rules are simplified since we don't have to worry about getting a specific output format
agent_rules = [{
    "role": "system",
    "content": """
You are an AI agent that can perform tasks by using available tools.

If a user asks about files, documents, or content, first list the files before reading them. If a user specifically gives the name of a file,
trust that the file exists and try to read the content of the file
"""
}]

def loadAPIKeys():
    load_dotenv(override=True)
    openai_api_key = os.getenv('OPENAI_API_KEY')
    if not openai_api_key:  
        raise ValueError("OPENAI_API_KEY is not set")
    return openai_api_key

def list_files() -> List[str]:
    """List files in the current directory."""
    return os.listdir(".")

def read_file(file_name: str) -> str:
    """Read a file's contents."""
    try:
        with open(file_name, "r") as file:
            return file.read()
    except FileNotFoundError:
        return f"Error: {file_name} not found."
    except Exception as e:
        return f"Error: {str(e)}"


tool_functions = {
    "list_files": list_files,
    "read_file": read_file
}

tools = [
    {
        "type": "function",
        "function": {
            "name": "list_files",
            "description": "Returns a list of files in the directory.",
            "parameters": {"type": "object", "properties": {}, "required": []}
        }
    },
    {
        "type": "function",
        "function": {
            "name": "read_file",
            "description": "Reads the content of a specified file in the directory.",
            "parameters": {
                "type": "object",
                "properties": {"file_name": {"type": "string"}},
                "required": ["file_name"]
            }
        }
    }
]

def main():
    
    user_task = input("What would you like me to do? ")

    memory = [{"role": "user", "content": user_task}]

    messages = agent_rules + memory

    response = completion(
        model="openai/gpt-4o",
        messages=messages,
        tools=tools,
        max_tokens=1024
    )

    # Extract the tool call from the response, note we don't have to parse now!
    tool = response.choices[0].message.tool_calls[0]
    tool_name = tool.function.name
    tool_args = json.loads(tool.function.arguments)
    result = tool_functions[tool_name](**tool_args)

    print(f"Tool Name: {tool_name}")
    print(f"Tool Arguments: {tool_args}")
    print(f"Result: {result}")

if __name__ == "__main__" :
    main()
