# Agentic AI Question-Answer Helper

A smart AI chatbot that helps you with university information and general questions. This project uses advanced AI technology to understand your queries and provide accurate answers.

## What This Project Does

This is an intelligent chatbot that can:
- Answer questions about university information like exam dates, library hours, and registrar email
- Have general conversations with you
- Remember the context of your conversation
- Use special tools to fetch specific information when needed

## Prerequisites (Things You Need Before Starting)

Before running this project, make sure you have:

1. **Python 3.11 or higher** installed on your computer
   - You can check by typing `python --version` in your terminal/command prompt
   - If not installed, download from [python.org](https://www.python.org/downloads/)

2. **Groq API Key**
   - This is required for the AI to work
   - Sign up at [console.groq.com](https://console.groq.com/) to get your free API key
   - Don't worry, Groq offers free API access!

## Installation Steps

### Step 1: Clone or Download the Project

If you have the project folder already, you can skip this step. Otherwise, make sure all project files are in one folder.

### Step 2: Create a Virtual Environment (Recommended)

It's a good practice to create a separate environment for this project. Open your terminal/command prompt in the project folder and run:

**For Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**For Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

You'll see `(venv)` appear in your terminal, which means the virtual environment is active.

### Step 3: Install Required Packages

Install all the necessary libraries by running:

```bash
pip install -r requirements.txt
```

This will install:
- FastAPI (for the web server)
- Uvicorn (to run the server)
- LangChain and LangGraph (for AI agent)
- LangChain Groq (for connecting to Groq AI)
- Python-dotenv (for managing environment variables)

### Step 4: Set Up Your API Key

1. Create a file named `.env` in the project root folder (same folder where `main.py` is located)
2. Open the `.env` file in a text editor
3. Add the following line with your actual Groq API key:

```
GROQ_API_KEY=your_actual_api_key_here
```

**Important:** Replace `your_actual_api_key_here` with your actual Groq API key. Don't share this key with anyone!

**Example:**
```
GROQ_API_KEY=gsk_abc123xyz789
```

## How to Run the Project

### Step 0: Check Your Setup (If You're Having Issues)

If you're getting errors, run this diagnostic script first:

```bash
python check_setup.py
```

This will check if everything is installed correctly and identify any problems.

### Step 1: Activate Virtual Environment (If Not Already Active)

**For Windows:**
```bash
venv\Scripts\activate
```

**For Mac/Linux:**
```bash
source venv/bin/activate
```

### Step 2: Start the Server

**Easiest Method (Recommended for Windows):**

Simply double-click the `run_server.bat` file, or run it from command prompt:
```bash
run_server.bat
```

**OR Use Python Script (Works on All Systems):**

Run this simple Python script:
```bash
python run_server.py
```

**Manual Method (If you prefer command line):**

**Important:** Make sure you are in the project folder (where `main.py` is located) before running this command.

Run this command in your terminal/command prompt:

```bash
python -m uvicorn main:app --reload
```

**Alternative Command (If above doesn't work):**

```bash
uvicorn main:app --reload
```

**Note:** 
- Make sure there are **no spaces** between `main:app` 
- The command should be exactly: `python -m uvicorn main:app --reload` (all on one line)
- Do NOT run `python main.py` - that won't work!
- If you get errors, use `run_server.py` or `run_server.bat` instead

You should see output like:
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

### Step 3: Open the Web Interface

1. Open your web browser (Chrome, Firefox, Edge, etc.)
2. Go to: `http://localhost:8000` or `http://127.0.0.1:8000`
3. You should see the chatbot interface!

## How to Use

1. **Type Your Question**: In the text box at the bottom, type your question
2. **Press Send or Enter**: Click the "Send" button or press Enter on your keyboard
3. **Get Your Answer**: The AI will respond to your question

### Example Questions You Can Ask

**University Information:**
- "When are the exams?"
- "What are the library hours?"
- "What is the registrar email?"

**General Questions:**
- "Hello, how are you?"
- "Tell me a joke"
- "What is Python?"
- "Explain machine learning"

## Project Structure

Here's what each file does:

- **`main.py`**: Main FastAPI application that handles web requests and serves the HTML page
- **`agent.py`**: Contains the AI agent logic using LangGraph
- **`tools.py`**: Defines the lookup tool for university information
- **`index.html`**: The web interface that you see in your browser
- **`requirements.txt`**: List of all Python packages needed for this project
- **`.env`**: Your API key file (you need to create this)

## Troubleshooting (Common Problems and Solutions)

### Problem 1: "GROQ_API_KEY is not set" Error

**Solution:** Make sure you have created the `.env` file in the project root folder with your API key.

### Problem 2: "Module not found" Error

**Solution:** Make sure you have installed all packages:
```bash
pip install -r requirements.txt
```

### Problem 3: Port Already in Use

**Solution:** If port 8000 is already in use, you can run on a different port:
```bash
uvicorn main:app --reload --port 8001
```
Then access it at `http://localhost:8001`

### Problem 4: Virtual Environment Not Activating

**Solution:** Make sure you're in the project folder and try:
- Windows: `.\venv\Scripts\activate`
- Mac/Linux: `source venv/bin/activate`

### Problem 5: "Attribute 'app --reload' not found in module 'main'" Error

This error usually happens when:
- You're running the command incorrectly
- You're in the wrong directory
- There are spaces in the command
- Windows CMD is parsing the command incorrectly
- Missing dependencies or import errors

**First, Run Diagnostic Script:**

```bash
python check_setup.py
```

This will tell you exactly what's wrong.

**Easiest Solution - Use the Helper Script:**

Just double-click `run_server.bat` file or run:
```bash
python run_server.py
```

**Manual Solutions:**
1. **Make sure you're in the correct folder**: Navigate to the project folder where `main.py` is located
   ```bash
   cd "D:\Ai Agent project\que_ans_ai"
   ```

2. **Use Python module syntax** (most reliable):
   ```bash
   python -m uvicorn main:app --reload
   ```

3. **If that doesn't work, try without reload:**
   ```bash
   python -m uvicorn main:app
   ```

4. **Do NOT run** `python main.py` - this won't work for FastAPI applications

5. **Check if uvicorn is installed**:
   ```bash
   pip install uvicorn
   ```

6. **Make sure virtual environment is activated** - you should see `(venv)` in your terminal prompt

7. **If using Windows CMD, try PowerShell instead** - sometimes CMD has issues with colons in commands

8. **Check for import errors** - Run `python check_setup.py` to see if there are any missing modules or import issues

## Stopping the Server

To stop the server, press `Ctrl + C` in your terminal/command prompt.

## API Endpoints

If you want to use the API directly (for developers):

- **GET `/`**: Returns the HTML chat interface
- **POST `/chat`**: Send a message to the AI
  - Request body: `{"message": "your question", "thread_id": "1"}`
  - Response: `{"response": "AI's answer"}`

## Technologies Used

- **FastAPI**: Modern web framework for building APIs
- **LangChain**: Framework for building AI applications
- **LangGraph**: For creating agent workflows
- **Groq**: Fast AI inference API
- **Uvicorn**: ASGI server to run FastAPI

## Notes

- The chatbot maintains conversation context using thread IDs
- University information is stored in a simple database in `tools.py`
- You can modify the university information in `tools.py` if needed
- The AI uses the Groq model "openai/gpt-oss-120b" for responses

## Support

If you face any issues:
1. Check that all dependencies are installed correctly
2. Verify your API key is correct in the `.env` file
3. Make sure Python 3.11+ is installed
4. Check the terminal for any error messages

## License

This project is open source and available for educational purposes.

---

**Happy Chatting! 🚀**
