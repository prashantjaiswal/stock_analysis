"""List available Gemini models using google.genai client.

Run this script from the project's venv to see which models and methods
are available for your account and API version. This helps picking a model
that is supported for `generate_content` / `generate` operations.

Usage (PowerShell):
    $env:GEMINI_API_KEY = "<your_api_key>"
    D:\Workspace\agents\stock_analysis\.venv\Scripts\python.exe -m src.stock_analysis.tools.list_gemini_models

Or run with Application Default Credentials if configured.
"""

def main():
    try:
        from google import genai
    except Exception as e:
        print("google.genai client not available. Install crewi[google-genai] or google-genai client.")
        print(str(e))
        return

    try:
        client = genai.GenerativeAPI()
        models = client.models.list()
        print("Available models and supported methods:\n")
        for m in models:
            name = m.get("name") or m.get("id") or str(m)
            methods = m.get("supportedMethods") or m.get("methods") or []
            print(f"- {name}: {methods}")
    except Exception as e:
        print("Error listing models:")
        print(repr(e))


if __name__ == "__main__":
    main()
