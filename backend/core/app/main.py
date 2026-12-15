from fastapi import FastAPI


app = FastAPI(title='Talkin API')

@app.get("/health")
async def get_health():
    return {"status": "ok"}

