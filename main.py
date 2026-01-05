def main():
    import os
    from prompts import system_prompt
    from functions.call_function import available_functions, call_function
    from dotenv import load_dotenv
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    
    if api_key is None:
       raise RuntimeError("No key is found. Please enter a API Key")
    
    import argparse
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    
    from google.genai import types
    messages = [types.Content(role="user", parts=[types.Part(text=args.prompt)])]
    
    from google import genai
    client = genai.Client(api_key=api_key)
   
    for runx in range(20): 
   
       response = client.models.generate_content(model="gemini-2.5-flash",contents=messages,config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt),)
       if response.candidates:
          for i in response.candidates:
             messages.append(i.content)
    
       if response.usage_metadata is None:
          raise RuntimeError("Failed API Request. Please check your API is working properly")
    
       if args.verbose == True:
          print(f"User prompt: {args.prompt}")
          print(f"Prompt tokens:  {response.usage_metadata.prompt_token_count}")
          print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
       if response.function_calls is not None:
          function_response = []
          for x in response.function_calls:
             function_call_result = call_function(x, args.verbose) 
             if (
               not function_call_result.parts
               or not function_call_result.parts[0].function_response
               or not function_call_result.parts[0].function_response.response
              ):
               raise RuntimeError(f"Empty function response for {x.name}")
             if args.verbose:
               print(f"-> {function_call_result.parts[0].function_response.response}")
             function_response.append(function_call_result.parts[0])
             messages.append(types.Content(role="user", parts=function_response))
            
       else:
          print(response.text)
          break
    print("Maximum number of iterations reached")
    exit(0)
if __name__ == "__main__":
    main()
