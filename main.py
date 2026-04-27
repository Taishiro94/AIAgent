import argparse, os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function

def main():
    #loading environmentals like keys.
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key == None:
        raise RuntimeError("API Key not found")
    
    #parse user Arguments to create a prompt
    parser = argparse.ArgumentParser(description="Input User Prompt")
    parser.add_argument("user_prompt", type=str, help="insert the prompt for Gemini to answer.")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    prompt = args.user_prompt
    
    #provide Gemini with a chat history
    messages = [types.Content(role="user", parts=[types.Part(text=prompt)])]
    for_complete = True
    for _ in range(20):
    # call the model, handle responses, etc.    
        #creating api client connection and generating a response
        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=messages,
            config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt, temperature=0),
            )
        for m in response.candidates:
            messages.append(m)
    
        #check if response was successfull
        if response.usage_metadata == None:
            raise RuntimeError("API Request failed")

        #print the output onto the shell.
        #iff verbose flag is set, give more info
        if args.verbose:
            print(f"User prompt: {prompt}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
        if response.function_calls is not None:
            for function in response.function_calls:
                function_call_result = call_function(function)
                if function_call_result.parts:
                    if function_call_result.parts[0].function_response is None:
                        raise Exception("Error during function call 2 - no result")
                    else:
                        if function_call_result.parts[0].function_response.response is None:
                            raise Exception("Error during function call 3 - no result")
                        else:
                            lst_func_results = [function_call_result.parts[0]]
                            messages.append(types.Content(role="user", parts=lst_func_results))
                            if args.verbose:
                                print(f"-> {function_call_result.parts[0].function_response.response}")
                else:
                    raise Exception("Error during function call - no result")
        else:
            print(response.text)
            for_complete = False
            break
    if for_complete:
        print(f"\nError: - couldn't find an answer in 20 iterations")
        exit(-1)
            
 

if __name__ == "__main__":
    main()
