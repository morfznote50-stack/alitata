# Alitata - Multi-LLM Personal Assistant

AI-powered personal assistant with **multi-LLM support**. Optimized for **Llama 70B via Groq** (FREE), with easy switching to OpenAI, Claude, or local models.

## Features

- 🤖 **Multi-LLM Support** - Switch between Llama 70B, GPT-4, Claude, Ollama
- 💰 **Expense Tracking** - AI-powered auto-categorization
- 🚀 **Fast & Free** - Llama 70B via Groq (no credit card needed)
- 📊 **REST API** - Complete FastAPI backend
- 📚 **Interactive Docs** - Built-in API documentation
- 🔄 **Easy Switching** - Change LLM provider in one line

## Quick Start (GitHub Codespaces)

### 1. Get Groq API Key (FREE)

1. Visit https://console.groq.com
2. Sign up (no credit card needed)
3. Create API key
4. Copy the key (starts with `gsk_`)

### 2. Configure

Create `.env` file:
```bash
cp .env.example .env
```

Edit `.env` and add your Groq key:
```
GROQ_API_KEY=gsk_your_actual_key_here
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run
```bash
python api/main.py
```

### 5. Test

Visit:
- http://localhost:8000 - Welcome page
- http://localhost:8000/docs - Interactive API docs
- http://localhost:8000/api/llm/info - LLM status

## Try It Out

Go to `/docs` and try the expense creation:
```json
{
  "amount": 50,
  "description": "Lunch at Whole Foods"
}
```

Watch it auto-categorize using Llama 70B!

## Switch LLM Providers

Just edit `.env`:
```bash
# Use Llama 70B (FREE)
LLM_PROVIDER=groq
GROQ_API_KEY=your-key

# Use GPT-4 (PAID)
LLM_PROVIDER=openai
OPENAI_API_KEY=your-key

# Use Claude (PAID)
LLM_PROVIDER=anthropic
ANTHROPIC_API_KEY=your-key

# Use Local Ollama (FREE)
LLM_PROVIDER=ollama
```

No code changes needed!

## API Endpoints

### Create Expense
```
POST /api/v1/expenses/
{
  "amount": 50.00,
  "description": "Lunch at restaurant"
}
```

### Get LLM Info
```
GET /api/llm/info
```

### Health Check
```
GET /api/health
```

## Project Structure
```
alitata/
├── api/
│   ├── main.py              # FastAPI application
│   └── v1/
│       └── routes/
│           └── expenses.py  # Expense endpoints
├── core/
│   ├── llm_engine.py        # Multi-LLM engine
│   └── modules/
│       └── v1/
│           └── expense_manager.py
├── requirements.txt         # Dependencies
├── .env.example            # Config template
└── README.md               # This file
```

## LLM Provider Comparison

| Provider | Cost | Speed | Quality | Setup |
|----------|------|-------|---------|-------|
| **Groq (Llama 70B)** | FREE | Very Fast | Excellent | Easy |
| OpenAI (GPT-4) | $0.03/1K tokens | Fast | Excellent | Easy |
| Claude | Similar to GPT-4 | Fast | Excellent | Easy |
| Ollama (Local) | FREE | Medium | Good | Medium |

**Recommendation:** Start with Groq (FREE, fast, no credit card)

## Get API Keys

- **Groq (FREE):** https://console.groq.com
- **OpenAI:** https://platform.openai.com
- **Anthropic:** https://console.anthropic.com
- **Ollama:** https://ollama.ai (local installation)

## License

MIT License

## Support

Issues? Questions? Open an issue on GitHub!

---

Built with FastAPI, Llama 70B, and love ❤️
