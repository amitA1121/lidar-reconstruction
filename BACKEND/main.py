from fastapi import FastAPI, UploadFile, File, HTTPException

app = FastAPI()


@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/upload")
async def upload(file: UploadFile = File(...)):
    name = file.filename
    
    if name is None:
        raise HTTPException(status_code=400, detail="File has no name")
        
    if not name.lower().endswith((".las", ".laz")):
        raise HTTPException(status_code=400, detail="Only .las or .laz files are allowed")
    
    return {"filename": file.filename}