# Quick Start Guide

## Option 1: GitHub Codespaces (Recommended)

### 1. Fork/Upload to GitHub

1. Create GitHub account
2. Create new repository: `alitata`
3. Upload all files from `alitata_complete/`

### 2. Launch Codespace

1. Click green "Code" button
2. Click "Codespaces" tab
3. Click "Create codespace on main"
4. Wait 30 seconds for setup

### 3. Get Groq Key (FREE)

1. Visit https://console.groq.com
2. Sign up (no credit card)
3. Create API key
4. Copy key (starts with `gsk_`)

### 4. Configure

In Codespace terminal:
```bash
cp .env.example .env
```

Edit `.env` (click file in sidebar):
```
GROQ_API_KEY=gsk_your_actual_key_here
```

Save file (Ctrl+S or Cmd+S)

### 5. Install & Run

In terminal:
```bash
pip install -r requirements.txt
python api/main.py
```

### 6. Test

When popup appears, click "Open in Browser"

Or manually visit the URL shown in terminal.

Add `/docs` to URL to see interactive API docs!

## Option 2: Local Development

### Prerequisites
- Python 3.9+
- Git

### Steps
```bash
# Clone
git clone https://github.com/yourusername/alitata.git
cd alitata

# Virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install
pip install -r requirements.txt

# Configure
cp .env.example .env
# Edit .env with your Groq key

# Run
python api/main.py
```

Visit http://localhost:8000/docs

## Testing the API

### Create Expense
1. Go to `/docs`
2. Click `POST /api/v1/expenses/`
3. Click "Try it out"
4. Enter:
```json
{
  "amount": 50,
  "description": "Lunch at Whole Foods"
}
```
5. Click "Execute"
6. See AI categorization in response!

### Check LLM Status
Visit `/api/llm/info` to see:
- Current provider
- Available models
- Request stats

## Troubleshooting

### "GROQ_API_KEY not set"
- Make sure `.env` file exists
- Check key is correct (starts with `gsk_`)
- Restart application

### "Module not found"
```bash
pip install -r requirements.txt
```

### Port already in use
```bash
python api/main.py --port 8001
```

## Next Steps

- Read code in `core/llm_engine.py` to understand multi-LLM
- Try switching to OpenAI (if you have key)
- Add database for persistence
- Deploy to production

Happy coding!
