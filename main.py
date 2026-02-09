import argparse
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

from agent_loop import agent_call
from call_function import available_functions, call_function
from functions import get_files_info

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if not api_key:
    raise RuntimeError("Failed to the GEMINI_API_KEY environnement variable")


def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbosity")
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    client = genai.Client(api_key=api_key)

    call_count = 0
    for _ in range(20):  # max range of 20 to prevent token consuption
        call_count += 1
        if not agent_call(client, messages, args.verbose):
            break

        if call_count == 20:
            print("Reach max number of iteration")
            exit(1)

    print({messages[-1].parts[0].text})


if __name__ == "__main__":
    main()
