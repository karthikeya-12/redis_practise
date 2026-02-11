from fastapi import APIRouter
from fastapi.responses import JSONResponse

router = APIRouter()


@router.get("/")
async def get_home():
    return JSONResponse(content={"Status": "Up and running"}, status_code=200)


@router.post("/")
async def get_homes():
    return JSONResponse(content={"Status": "Up and running"}, status_code=200)
