import google.generativeai as genai
import os
import json
from flask import Flask, request, render_template_string, abort

# --- Configuration ---
try:
    genai.configure(api_key=os.environ["GOOGLE_API_KEY"])
except KeyError:
    print("ERROR: API Key not found. Please set the GOOGLE_API_KEY environment variable.")
    exit()

# --- AI Analysis Function ---
def analyze_request_for_threats(req):
    """Takes a Flask request object, sends it to Gemini, and returns the classification."""
    model = genai.GenerativeModel('gemini-1.5-flash')
    
    # Extract data from the Flask request object
    request_data = {
        "method": req.method,
        "url": req.url,
        "headers": dict(req.headers),
        "body": req.get_data(as_text=True)
    }

    prompt = f"""
    You are a cybersecurity expert API. Analyze the following HTTP request for threats like SQLi, XSS, or path traversal.
    Your response MUST be ONLY a valid JSON object with two keys: "classification" (either "Safe" or "Malicious") and "reasoning" (a one-sentence explanation).

    Analyze this request:
    ```json
    {json.dumps(request_data, indent=2)}
    ```
    """
    
    response = model.generate_content(prompt)
    
    try:
        raw_text = response.text
        clean_json_str = raw_text.strip().replace("```json", "").replace("```", "")
        result = json.loads(clean_json_str)
        return result
    except (json.JSONDecodeError, Exception) as e:
        print(f"AI parsing error: {e}")
        # If the AI fails, we'll be cautious and assume it's unsafe.
        return {"classification": "Malicious", "reasoning": "AI response parsing failed."}

# --- Flask Application and Middleware ---

app = Flask(__name__)

@app.before_request
def ai_gatekeeper_middleware():
    """This function runs BEFORE every single request to our server."""
    print(f"\n--- Intercepted Request: {request.method} {request.path} ---")
    
    # Send the request to our AI for analysis
    analysis_result = analyze_request_for_threats(request)
    
    classification = analysis_result.get("classification", "Safe")
    reasoning = analysis_result.get("reasoning", "No reasoning provided.")
    
    print(f"AI Decision: {classification}. Reason: {reasoning}")
    
    # THE CRITICAL BLOCKING LOGIC
    if classification == "Malicious":
        # If the AI says it's malicious, block the request with a 403 Forbidden error.
        print("--- ACTION: Request BLOCKED ---")
        abort(403, description=f"Request blocked by AI Gatekeeper. Reason: {reasoning}")
    
    print("--- ACTION: Request ALLOWED ---")
    # If the classification is "Safe", this function finishes and Flask proceeds to the normal page route.


# --- Original Server Routes ---

@app.route("/")
def home():
    return "<h1>Welcome! Your request was allowed by the AI Gatekeeper.</h1>"

@app.route("/login", methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        return f"<h1>Login Successful (Allowed by AI)</h1><p>Username: {username}</p>"
    return "<h1>Login Page</h1>"

@app.route("/search")
def search():
    query = request.args.get('query', 'nothing')
    return f"<h1>Search Results</h1><p>You searched for: {query}</p>"

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=False) # Turn debug off for a cleaner output
