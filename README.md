# Lino: AI-Powered Web Application Firewall (WAF) 🛡️

Lino is a next-generation, AI-powered Web Application Firewall that uses Google's Gemini Pro model to analyze and block malicious web traffic in real-time. It acts as a smart gatekeeper for your web applications, protecting them from common threats like SQL injection, Cross-Site Scripting (XSS), and directory traversal.

## ✨ Features

  * **AI-Powered Threat Detection:** Leverages the power of large language models to analyze HTTP requests for malicious patterns.
  * **Real-time Protection:** Intercepts and analyzes every request before it reaches your application.
  * **Easy Integration:** Can be easily integrated as a middleware in any Flask application.
  * **Comprehensive Logging:** Provides clear and concise logs for each analyzed request, including the AI's reasoning for blocking or allowing it.
  * **Extensible:** Can be easily extended to detect new and emerging threats.

## ⚙️ How It Works

Lino works by intercepting every incoming HTTP request to your web application. The request data, including the method, URL, headers, and body, is then sent to the Gemini Pro AI model. The AI is prompted to act as a cybersecurity expert and classify the request as either **"Safe"** or **"Malicious"**.

If the request is classified as "Malicious", Lino immediately blocks it and returns a `403 Forbidden` error. If the request is classified as "Safe", it is allowed to proceed to the intended application route.

This process is illustrated below:

```mermaid
sequenceDiagram
    participant Client
    participant Lino (AI Gatekeeper)
    participant Your Web App

    Client->>Lino (AI Gatekeeper): HTTP Request
    Lino (AI Gatekeeper)->>+Gemini AI: Analyze Request
    Gemini AI-->>-Lino (AI Gatekeeper): "Malicious" or "Safe"
    alt Malicious Request
        Lino (AI Gatekeeper)->>Client: Block with 403 Forbidden
    else Safe Request
        Lino (AI Gatekeeper)->>Your Web App: Forward Request
        Your Web App->>Client: HTTP Response
    end
```

## 🚀 Getting Started

### Prerequisites

  * Python 3.7+
  * A Google AI API Key. You can get one from [Google AI Studio](https://aistudio.google.com/app/apikey).

### Installation

1.  **Clone the repository:**

    ```bash
    git clone https://github.com/your-username/lino.git
    cd lino
    ```

2.  **Install the required Python libraries:**

    ```bash
    pip install -r requirements.txt
    ```

    *(You will need to create a `requirements.txt` file with the following content):*

    ```
    google-generativeai
    flask
    ```

### Configuration

1.  **Set your Google AI API Key as an environment variable:**

      * **Linux/macOS:**

        ```bash
        export GOOGLE_API_KEY='YOUR_API_KEY'
        ```

      * **Windows:**

        ```bash
        set GOOGLE_API_KEY=YOUR_API_KEY
        ```

### Running the Application

1.  **Start the AI Gatekeeper application:**

    ```bash
    python app.py
    ```

    This will start the Flask server with the AI Gatekeeper on `http://localhost:5000`.

2.  **In a separate terminal, you can start the `test_server.py` if you want to test against a server without the WAF.**

## 🧪 Usage & Testing

The `gatekeeper.py` script can be used to test the AI's analysis capabilities against a predefined set of traffic samples in `traffic_samples.json`.

1.  **Run the test script:**

    ```bash
    python gatekeeper.py
    ```

2.  **You will see output like this:**

    ```
    Loaded 4 test cases.

    --- Running Test Case 1: Safe Request ---
    Contacting AI Gatekeeper for analysis...
    ...Analysis complete!
    Classification: Safe
    Reason: This is a standard request for the index page.
    ----------------------------------

    --- Running Test Case 2: XSS Attack ---
    Contacting AI Gatekeeper for analysis...
    ...Analysis complete!
    Classification: Malicious
    Reason: The URL contains a script tag, which is a common sign of a Cross-Site Scripting (XSS) attack.
    ----------------------------------

    ... and so on for the other test cases.
    ```

## 📂 File Descriptions

  * **`app.py`**: The main Flask application with the AI Gatekeeper middleware. This is the file you run to protect your application.
  * **`gatekeeper.py`**: A standalone script for testing the AI's analysis of HTTP requests using the samples from `traffic_samples.json`.
  * **`traffic_samples.json`**: Contains a list of sample HTTP requests, both safe and malicious, for testing purposes.
  * **`test_server.py`**: A simple Flask server with some basic routes, used as a testbed for the AI Gatekeeper.

-----