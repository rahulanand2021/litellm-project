import warnings
warnings.filterwarnings("ignore", category=UserWarning, module="pydantic.main")
import re

from dotenv import load_dotenv
import os
from litellm import completion
from typing import List, Dict
import json

prompt_1 ="""
        Add comprehensive documentation including:
         - Function description
         - Parameter descriptions
         - Return value description
         - Example usage
        - Edge cases
    """
prompt_2 ="""
        Add test cases using Python’s unittest framework
            - Tests should cover:
            - Basic functionality
            - Edge cases
            - Error cases
            - Various input scenarios
    """

def loadAPIKeys():
    load_dotenv(override=True)
    openai_api_key = os.getenv('OPENAI_API_KEY')
    if not openai_api_key:  
        raise ValueError("OPENAI_API_KEY is not set")
    return openai_api_key

def generate_response(messages: List[Dict]) -> str:
    """Call LLM to get response"""
    response = completion(
        model="openai/gpt-4o-mini",
        messages=messages,
        max_tokens=1024
    )
    # Convert response to dict to avoid serialization warning
    return response.choices[0].message.content

def callLLM() -> str:
    what_to_help_with = input("What python Function do you want to create ?")

    messages = [
        {"role": "system", "content": "You are an expert software engineer and a master in Python Language."},
        {"role": "user", "content": what_to_help_with }
    ]
    return generate_response(messages)

def extract_text_within_backticks(input_string):
    # This regex pattern matches text between triple backticks
    pattern = r'```python(.*?)```'
    # Find all occurrences of the pattern
    matches = re.findall(pattern, input_string, re.DOTALL)
    return "".join(matches)

def callLLMWithText(code:str, instruction) -> str:

    messages = [
        {"role": "system", "content": "You are an expert software engineer and a master in Python Language."},
        {"role": "assistant", "content": code },
        {"role": "user", "content": instruction },
    ]
    return generate_response(messages)

def saveGeneratedFile(code: str) -> None:
    with open("generated.py", 'w') as f:
      f.write(code)

if __name__ == "__main__" :
     loadAPIKeys()
     response = callLLM()
     
     responseWithDoc = callLLMWithText(response, prompt_1)
     finalResponse = callLLMWithText(response, prompt_2)
     python_code = extract_text_within_backticks(finalResponse)
     saveGeneratedFile(python_code)

