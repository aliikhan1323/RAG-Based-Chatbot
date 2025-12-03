# Quick Setup Guide for LMC Hospital Chatbot

## Step-by-Step Setup Instructions

### Step 1: Open Terminal/PowerShell
Navigate to the project directory:
```powershell
cd "F:\AI_ML Course\Deep Learning\Chatbot Hospital"
```

### Step 2: Create Virtual Environment

**Windows (PowerShell):**
```powershell
python -m venv venv
```

**Windows (Command Prompt):**
```cmd
python -m venv venv
```

**macOS/Linux:**
```bash
python3 -m venv venv
```

### Step 3: Activate Virtual Environment

**Windows (PowerShell):**
```powershell
.\venv\Scripts\Activate.ps1
```

If you get an execution policy error, run:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

**Windows (Command Prompt):**
```cmd
venv\Scripts\activate.bat
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

You should see `(venv)` at the beginning of your command prompt.

### Step 4: Upgrade Pip
```bash
python -m pip install --upgrade pip
```

### Step 5: Install Dependencies
```bash
pip install -r requirements.txt
```

This will install:
- sentence-transformers (for embeddings)
- faiss-cpu (vector database)
- torch (PyTorch)
- transformers
- numpy
- pandas

**Note:** The first installation may take a few minutes as it downloads PyTorch and other large packages.

### Step 6: Run the Chatbot
```bash
python chatbot.py
```

On first run, the model will be downloaded (approximately 80MB). This only happens once.

### Step 7: Test the Chatbot
Try asking questions like:
- "What are the visiting hours?"
- "How can I book an appointment?"
- "What departments are available?"
- "Do you have emergency services?"

Type `quit` or `exit` to end the conversation.

## Troubleshooting

### Problem: "python is not recognized"
**Solution:** Use `python3` instead of `python`, or ensure Python is added to your PATH.

### Problem: Virtual environment activation fails
**Solution:** 
- Make sure you're in the project directory
- Try using the full path: `.\venv\Scripts\python.exe`

### Problem: pip install fails
**Solution:**
- Make sure your virtual environment is activated
- Try: `python -m pip install -r requirements.txt`
- Check your internet connection (packages need to be downloaded)

### Problem: Model download is slow
**Solution:** This is normal on first run. The model is ~80MB and only downloads once.

### Problem: Import errors after installation
**Solution:**
- Deactivate and reactivate your virtual environment
- Reinstall: `pip install --force-reinstall -r requirements.txt`

## Verifying Installation

To verify everything is installed correctly, run:
```bash
python -c "import sentence_transformers; import faiss; print('All packages installed successfully!')"
```

## Deactivating Virtual Environment

When you're done working, deactivate the virtual environment:
```bash
deactivate
```

## Next Steps

1. Read `README.md` for detailed documentation
2. Customize `faq_data.json` with your own FAQs
3. Modify `chatbot.py` to add new features
4. Experiment with different models (see README.md)

