from fastapi import FastAPI, APIRouter, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from models import UserCreate, User
from crud import create_user, get_users

app = FastAPI()
router = APIRouter(prefix="/api")

# Enable CORS for development (frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@router.get("/", tags=["health"])
async def api_root():
    return {"message": "API working"}

@router.post("/users", response_model=User, tags=["users"])
async def api_create_user(payload: UserCreate):
    user = await create_user(payload.name, payload.email)
    return user

@router.get("/users", response_model=list[User], tags=["users"])
async def api_get_users():
    return await get_users()

app.include_router(router)
