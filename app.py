# Run: pip install fastapi uvicorn httpx  ->  uvicorn app:app
# Set LLM_URL (an OpenAI-compatible chat completions URL), LLM_MODEL, LLM_KEY
import os, json, httpx
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

app = FastAPI()
PROMPT = ('Extract from the weather question, in any Indian language. Reply only with JSON: '
          '{"city": English city name or null, "day": 0 today, 1 tomorrow, '
          '"intent": "forecast", "farm" or "climate"}')

class Query(BaseModel):
    text: str

@app.get("/")
def home():
    return FileResponse("index.html")

@app.post("/api/parse")
async def parse(q: Query):
    try:
        async with httpx.AsyncClient(timeout=15) as c:
            r = await c.post(os.environ["LLM_URL"],
                headers={"Authorization": f"Bearer {os.getenv('LLM_KEY', '')}"},
                json={"model": os.environ["LLM_MODEL"], "messages": [
                    {"role": "system", "content": PROMPT},
                    {"role": "user", "content": q.text[:500]}]})
        r.raise_for_status()
        out = r.json()["choices"][0]["message"]["content"]
        d = json.loads(out[out.index("{"):out.rindex("}") + 1])
        return {"city": d.get("city"), "day": 1 if d.get("day") == 1 else 0, "intent": d.get("intent")}
    except Exception:
        raise HTTPException(503, "LLM unavailable")  # the page falls back to rules
