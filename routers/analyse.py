from fastapi import APIRouter, UploadFile, File, HTTPException, Request
from domain.parser import parse_file
from domain.analyser import analyse

router = APIRouter()

@router.post("/analyse")
async def analyse_file(request: Request, file: UploadFile = File(...)):
    print("=== HEADERS ===")
    print(dict(request.headers))
    print("=== FILE ===")
    print(f"filename: {file.filename}")
    print(f"content_type: {file.content_type}")
    
    allowed = [".xlsx", ".xls", ".csv"]
    filename = file.filename or ""

    if not any(filename.endswith(ext) for ext in allowed):
        raise HTTPException(status_code=400, detail=f"File type not allowed: {filename}")

    try:
        contents = await file.read()
        print(f"file size: {len(contents)} bytes")
        df = parse_file(contents, filename)
        result = analyse(df)
        return result
    except Exception as e:
        print(f"Error: {e}")
        raise HTTPException(status_code=500, detail=str(e))