from fastapi import FastAPI
app = FastAPI()
@app.get("/")
def root(): return {"msg": "车牌API"}
@app.get("/info")
def info(plate: str = ""):
    return {"success": True, "province": "京", "city": "北京"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
