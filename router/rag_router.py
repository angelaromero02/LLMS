from fastapi import APIRouter, UploadFile
# rag_router.py
from fastapi import APIRouter, UploadFile, Form, HTTPException
from services import rag_service


router = APIRouter()

@router.post("/rag-chat")
async def rag_chat(file: UploadFile = Form(...), message: str = Form(...)):
    try:
        content = await file.read()
        text = content.decode("utf-8")
        response = rag_service.get_chat_response(text, message)
        return {"response": response}

    except HTTPException:
        raise
    except Exception as e:
        print(f"Error en /rag-chat: {e}")
        raise HTTPException(status_code=500, detail="No se pudo procesar la solicitud.")
