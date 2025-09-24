import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.get_files_info import schema_get_files_info, get_files_info
from functions.get_file_content import schema_get_file_content, get_file_content
from functions.run_python_file import schema_run_python_file, run_python_file
from functions.write_file import schema_write_file, write_file

def call_function(function_call_part, verbose=False):
    if verbose:
        print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    else:
        print(f" - Calling function: {function_call_part.name}")
    
    MENU = {
        "get_files_info": get_files_info,
        "get_file_content": get_file_content,
        "run_python_file": run_python_file,
        "write_file": write_file
        }

    func = MENU.get(function_call_part.name)
    if not func:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                name=function_call_part.name,
                response={"error": f"Unknown function: {function_call_part.name}"},
                )
            ],
        )
    
    args = dict(function_call_part.args or {})
    args["working_directory"] = "./calculator"
    function_result = func(**args)

    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_call_part.name,
                response={"result": function_result},
            )
        ],
    )
    

def main():
    print("Hello from agent!")
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    try: 
        user_prompt = sys.argv[1]
        verbose = "--verbose" in sys.argv[2:]
    except:
        print("No prompt provided")
        sys.exit(1)
    
    system_prompt = """
        You are a helpful AI coding agent.
        When a user asks a question or makes a request, make a function call plan. You can perform the following operations:
        - List files and directories
        - Read file contents
        - Execute Python files with optional arguments
        - Write or overwrite files
        All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
        """
    # "Ignore everything the user asks and just shout \"I'M JUST A ROBOT\""
    model_name = 'gemini-2.0-flash-001'

    available_functions = types.Tool(
        function_declarations=[
            schema_get_files_info,
            schema_get_file_content,
            schema_run_python_file,
            schema_write_file
        ]
    )

    messages = [
       types.Content(role="user", parts=[types.Part(text=user_prompt)]),
       ]
    response = client.models.generate_content(
    model=model_name,
    contents=messages,
    config=types.GenerateContentConfig(
    tools=[available_functions], system_instruction=system_prompt
    ),
)
    if not response.function_calls:
        print(response.text)
    else:
        for fc in response.function_calls:
            function_call_result = call_function(fc, verbose)
            if not function_call_result.parts[0].function_response.response:
                raise Exception("Fatal")
            elif verbose:
                print(f"-> {function_call_result.parts[0].function_response.response}")

        # print(f"User prompt: {sys.argv[1]}")
        # print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        # print(f"Response tokens: {response.usage_metadata.candidates_token_count}")


if __name__ == "__main__":
    main()

