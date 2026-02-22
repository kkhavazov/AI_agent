import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
from prompts import system_prompt
from call_function import available_functions, call_function

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if api_key == None:
    raise Exception("Key not found")



parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
prompt = args.user_prompt

client = genai.Client(api_key=api_key)
response = client.models.generate_content(model = "gemini-2.5-flash", 
                                          contents = messages,
                                          config=types.GenerateContentConfig(tools=[available_functions],system_instruction=system_prompt))
if args.verbose:
    print(f"User prompt: {prompt}")
    print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
    print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
calls = ""
for function_call in response.function_calls:
    function_call_result = call_function(function_call=function_call)
    if function_call_result.parts == None:
        raise Exception("empty function_call_result.lists")
    if function_call_result.parts[0].function_response == None:
        raise Exception("empty function response")
    if function_call_result.parts[0].function_response.response == None:
        raise Exception("empty response")
    calls += f"Calling function: {function_call.name}({function_call.args}), response: {function_call_result.parts[0]}\n"
if calls == "":
    print(response.text)
else:
    print(calls)