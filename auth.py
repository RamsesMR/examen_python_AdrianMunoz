from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from security import hash_password, verify_password, create_token

router = APIRouter(tags=["auth"])

#un unico usuario sin persistencia
FAKE_USER = {
    "username": "admin",
    "password_hash": hash_password("admin")
}

@router.post("/login")
def login(form: OAuth2PasswordRequestForm = Depends()):
    if form.username != FAKE_USER["username"]:
        raise HTTPException(status_code=401, detail="Problemas con el usuario")

    if not verify_password(form.password, FAKE_USER["password_hash"]):
        raise HTTPException(status_code=401, detail="Problemas con el usuario")

    token = create_token(form.username)
    return {"access_token": token, "token_type": "bearer"}