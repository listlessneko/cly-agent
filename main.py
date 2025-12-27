import os, sys, argparse
from dotenv import load_dotenv
from config import (
    MAX_CHARS,
    MAX_GENERATE_CONTENT_ITERATIONS
)
from prompts import system_prompt
from google import genai
from google.genai import types
from call_function import available_functions, call_function

def main():
    print("Hello from Cly Bot!")

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    if api_key is None:
        raise RuntimeError("No api key")

    parser = argparse.ArgumentParser(description="Cly Agent")
    parser.add_argument("user_prompt", type=str, help="user prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    for iteration in range(MAX_GENERATE_CONTENT_ITERATIONS):
        try:
            client = genai.Client(api_key=api_key)
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=messages,
                config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt)
            )

            if response.usage_metadata is None:
                raise RuntimeError('No usage metadata')

            if args.verbose:
                print(f"User prompt: {args.user_prompt}")
                print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
                print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

            if response.candidates:
                for candidate in response.candidates:
                    if candidate.content:
                        messages.append(candidate.content)

            if response.function_calls:
                function_results = []

                for function_call in response.function_calls:
                    function_call_result = call_function(function_call, verbose=args.verbose)

                    if not function_call_result.parts:
                        raise RuntimeError("Function call result has no parts")

                    if function_call_result.parts[0].function_response is None:
                        raise RuntimeError("Function response is None")

                    if function_call_result.parts[0].function_response.response is None:
                        raise RuntimeError("Function response.response is None")

                    function_results.append(function_call_result.parts[0])

                    if args.verbose:
                        print(f"-> {function_call_result.parts[0].function_response.response}")

                messages.append(types.Content(role="user", parts=function_results))

            has_function_calls = bool(response.function_calls)

            if not has_function_calls and response.text:
                print(response.text)
                break

        except Exception as e:
            print(f"Error during iteration {iteration + 1}: {e}")
            break

    else:
        print(f"Reached maximum iteration ({MAX_GENERATE_CONTENT_ITERATIONS}) without completion")

if __name__ == "__main__":
    main()
