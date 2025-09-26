import google.generativeai as genai
import os
import json
import time # We'll import time to avoid hitting API rate limits

# --- Configuration (No change here) ---
try:
    genai.configure(api_key=os.environ["GOOGLE_API_KEY"])
except KeyError:
    print("ERROR: API Key not found.")
    exit()

# --- Function to call the AI (This makes our code cleaner) ---
def analyze_request(request_data):
    """Sends a single request to Gemini and returns the parsed JSON response."""
    
    model = genai.GenerativeModel('gemini-1.5-flash')
    
    prompt = f"""
    You are a cybersecurity expert API. Analyze the following HTTP request.
    Your response MUST be ONLY a valid JSON object with two keys: "classification" (either "Safe" or "Malicious") and "reasoning" (a one-sentence explanation).

    Analyze this request:
    ```json
    {json.dumps(request_data, indent=2)}
    ```
    """
    
    print("Contacting AI Gatekeeper for analysis...")
    response = model.generate_content(prompt)
    
    try:
        raw_text = response.text
        clean_json_str = raw_text.strip().replace("```json", "").replace("```", "")
        result = json.loads(clean_json_str)
        return result
    except json.JSONDecodeError:
        print("Error: Could not parse AI response.")
        print(f"Raw Response: {raw_text}")
        return None

# --- Main script execution ---
if __name__ == "__main__":
    try:
        # Load all test cases from our JSON file
        with open('traffic_samples.json', 'r') as f:
            test_cases = json.load(f)
        
        print(f"Loaded {len(test_cases)} test cases.\n")

        # Loop through each test case and analyze it
        for case in test_cases:
            print(f"--- Running {case['name']} ---")
            
            # Get the analysis from our function
            analysis_result = analyze_request(case['request_data'])
            
            if analysis_result:
                print("...Analysis complete!")
                print(f"Classification: {analysis_result.get('classification')}")
                print(f"Reason: {analysis_result.get('reasoning')}")
            
            print("----------------------------------\n")
            time.sleep(1) # Wait 1 second to be nice to the API

    except FileNotFoundError:
        print("Error: `traffic_samples.json` not found. Please create it.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")