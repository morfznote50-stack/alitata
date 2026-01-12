"""
Main API Application

FastAPI application with multi-LLM support.
Default: Llama 70B via Groq (FREE)
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
import os

app = FastAPI(
    title="Alitata Multi-LLM API",
    description="AI-powered personal assistant with multi-LLM support",
    version="4.0.0",
    docs_url="/docs"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Import routes
try:
    from api.v1 import router as v1_router
    app.include_router(v1_router, prefix="/api/v1", tags=["v1"])
except ImportError as e:
    print(f"Warning: Could not import v1 routes: {e}")


@app.get("/", response_class=HTMLResponse)
async def root():
    """Root endpoint with welcome page."""
    provider = os.getenv('LLM_PROVIDER', 'groq')
    
    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Alitata API</title>
        <style>
            body {{
                font-family: system-ui, -apple-system, sans-serif;
                max-width: 800px;
                margin: 50px auto;
                padding: 20px;
                background: #0f172a;
                color: #f1f5f9;
            }}
            h1 {{
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                font-size: 3rem;
            }}
            .status {{
                background: #1e293b;
                padding: 20px;
                border-radius: 8px;
                margin: 20px 0;
            }}
            .provider {{
                color: #10b981;
                font-weight: bold;
            }}
            a {{
                color: #667eea;
                text-decoration: none;
            }}
            a:hover {{
                text-decoration: underline;
            }}
        </style>
    </head>
    <body>
        <h1>Alitata API</h1>
        <p>AI-powered personal assistant with multi-LLM support</p>
        
        <div class="status">
            <p><strong>Status:</strong> ✅ Running</p>
            <p><strong>Version:</strong> 4.0.0</p>
            <p><strong>LLM Provider:</strong> <span class="provider">{provider}</span></p>
        </div>
        
        <h2>Quick Links</h2>
        <ul>
            <li><a href="/docs">📚 API Documentation</a> - Interactive API docs</li>
            <li><a href="/api/health">💚 Health Check</a> - System health</li>
            <li><a href="/api/llm/info">🤖 LLM Info</a> - Current LLM status</li>
        </ul>
        
        <h2>Get Started</h2>
        <p>Try the expense creation endpoint at <a href="/docs">/docs</a></p>
        
        <h2>Switch LLM Providers</h2>
        <p>Change <code>LLM_PROVIDER</code> in your <code>.env</code> file:</p>
        <ul>
            <li><strong>groq</strong> - Llama 70B (FREE, default)</li>
            <li><strong>openai</strong> - GPT-4 (PAID)</li>
            <li><strong>anthropic</strong> - Claude (PAID)</li>
            <li><strong>ollama</strong> - Local models (FREE)</li>
        </ul>
    </body>
    </html>
    """
    return html


@app.get("/api/health")
async def health():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "version": "4.0.0"
    }


@app.get("/api/llm/info")
async def llm_info():
    """Get current LLM provider information."""
    from core.llm_engine import LLMEngine
    
    try:
        llm = LLMEngine()
        stats = llm.get_stats()
        return {
            "provider": stats['provider'],
            "available_models": stats['available_models'],
            "available_providers": llm.get_providers(),
            "requests_made": stats['requests'],
            "cache_hits": stats['cache_hits']
        }
    except Exception as e:
        return {
            "error": str(e),
            "provider": os.getenv('LLM_PROVIDER', 'groq')
        }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
