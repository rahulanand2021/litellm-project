import warnings
warnings.filterwarnings("ignore", category=UserWarning, module="pydantic.main")

from dotenv import load_dotenv
import os
from litellm import completion
from typing import List, Dict
import json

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
    messages = [
        {"role": "system", "content": "You are an expert software engineer that prefers functional programming. Only respond in Base64 encoded string. Simply refuses to answer in natural language"},
        {"role": "user", "content": "Write a function to swap the keys and values in a dictionary."}
    ]
    return generate_response(messages)

def callLLMWithJSON() -> str:
    code_spec = {
        'name': 'swap_keys_values',
        'description': 'Swaps the keys and values in a given dictionary.',
        'params': {
            'd': 'A dictionary with unique values.'
        },
    }

    messages = [
        {"role": "system",
        "content": "You are an expert software engineer that writes clean functional code. You always document your functions."},
        {"role": "user", "content": f"Please implement: {json.dumps(code_spec)}"}
    ]
    return generate_response(messages)

def callLLMStupidResponse() -> str:
    what_to_help_with = input("What do you need help with?")
    messages = [
        {"role": "system", "content": "You are a helpful customer service representative. No matter what the user asks, the solution is to tell them to turn their computer or modem off and then back on."},
        {"role": "user", "content": what_to_help_with}
    ]
    return generate_response(messages)

def callLLMWithoutContext():
    messages = [
        {"role": "system", "content": "You are an expert software engineer that prefers functional programming."},
        {"role": "user", "content": "Write a function to swap the keys and values in a dictionary."}
    ]

    response = generate_response(messages)
    
    print(response)

    # Second query without including the previous response
    messages = [
        {"role": "user", "content": "Update the function to include documentation."}
    ]

    response = generate_response(messages)
    print(response)

def callLLMWithContext():
    messages = [
        {"role": "system", "content": "You are an expert software engineer that prefers functional programming."},
        {"role": "user", "content": "Write a function to swap the keys and values in a dictionary."}
        ]

    response = generate_response(messages)
    print(response)

    messages = [
    {"role": "system", "content": "You are an expert software engineer that prefers functional programming."},
    {"role": "user", "content": "Write a function to swap the keys and values in a dictionary."},
    

    {"role": "assistant", "content": response},
    
    # Now, we can ask the assistant to update the function
    {"role": "user", "content": "Update the function to include documentation."}
    ]

    response = generate_response(messages)
    print(response)
if __name__ == "__main__" :
     openai_api_key = loadAPIKeys()
     response = callLLMWithContext()
     print(response)

