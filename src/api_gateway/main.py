\"\"\"api-gateway main entry point.\"\"\"
from fastapi import FastAPI

app = FastAPI(title="api-gateway", version="0.1.0")

@app.get("/health")
async def health():
    return {"status": "healthy"}
