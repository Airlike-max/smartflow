from fastapi import APIRouter, HTTPException, Depends
from app.models.user import User
from app.utils.jwt import create_access_token
from datetime import timedelta
from app.config import settings


router = APIRouter()

#fake user
fake_user_db = {
    "admin":{"username": "admin", "password": "adminpass"}
}
print(settings.SECRET_KEY)
print(settings.DATABASE_URL)


@router.post("/login")
def login(user: User):
    db_user = fake_user_db.get(user.username)
    if not db_user or db_user["password"] != user.password:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    access_token = create_access_token(data={"sub": user.username},
                                       expires_delta=timedelta(minutes=30))
    return {"access_token": access_token,
            "token_type": "bearer"
            }