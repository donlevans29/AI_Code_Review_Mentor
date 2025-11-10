# AI Code Review Mentor

This app uses Streamlit and OpenAI to provide AI-powered code reviews for Python code.

## Installation

1. **Install Python**
   - Make sure you have Python 3.9 or newer installed. You can download it from [python.org](https://www.python.org/downloads/).

2. **Clone or Download the Repository**
   - Download this project folder to your computer.

3. **Install Required Packages**
   - Open a terminal in the project directory and run:
     ```powershell
     pip install streamlit openai
     ```

## Usage

1. **Set Your OpenAI API Key**
   - You need an OpenAI API key to use the code review feature.
   - Get your API key from [OpenAI](https://platform.openai.com/account/api-keys).
   - Set it as an environment variable:
     ```powershell
     $env:OPENAI_API_KEY="your-api-key-here"
     ```

2. **Run the App**
   - In the terminal, run:
     ```powershell
     streamlit run main.py
     ```
   - The app will open in your browser.

3. **Paste Your Python Code**
   - Enter your code in the text area and click "Review My Code" to get feedback.

## Troubleshooting
- If you see errors about missing packages, re-run the install command above.
- If `streamlit` is not recognized, make sure your Python Scripts folder is in your PATH.

## License
MIT
