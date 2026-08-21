from fastapi import FastAPI, Depends, HTTPException, APIRouter
from utilis.auth_utilis import hash_password
from validations.validations import user_create, standardresponse, login_user
from sqlalchemy.orm import Session
from config.database import engine, get_db
from models.user_model import User
from utilis.auth_utilis import create_access_token, verify_token, verify_api_key,verify_password

user_router = APIRouter()

@user_router.post("/register")
def create_user(user: user_create, db: Session = Depends(get_db)):
    try:
        user_hashed_password = hash_password(user.password)
        # print("User Plain Password: ", user.password )
        # print("User Hash Password: ",user_hashed_password)
        print("Password:", user.password)
        print("Characters:", len(user.password))
        print("Bytes:", len(user.password.encode("utf-8")))
        valid_user_from_db = User(username=user.username, email=user.email, password=user_hashed_password, Created_at=user.created_at)
        db.add(valid_user_from_db)
        db.commit()
        db.refresh(valid_user_from_db)

        db_user = db.query(User).filter(User.email == user.email).first()
        token= create_access_token(data={"user_id": valid_user_from_db.id, "username": valid_user_from_db.username, "email": valid_user_from_db.email})

        return {"data": {"name": valid_user_from_db.username,
                         "email": valid_user_from_db.email,
                          "token": token},
            "message": "User  registered and login successfully", 
                "status": "success"}

    
    except Exception as e:
        return {"message": "Error in registering user",
                "data": str(e),
                "status": "error"}

    

@user_router.get("/users")
def get_users(db: Session = Depends(get_db)):
    try:
        users = db.query(User).all()
        if not users:
            raise HTTPException(status_code=404, detail="No users found")
        return {"message": "Users retrieved successfully", 
                "data": users,
                "status": "success"}
    except Exception as e:
        return {"message": "Error retrieving users",
                "data": str(e),
                "status": "error"}

    
@user_router.get("/users/{user_id}")
def get_user(user_id: int, db: Session = Depends(get_db)):
    try:
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        return {
            "data": user,
            "message": "User fetched successfully",
            "status": "success"
        }
    except Exception as e:
        print('An exception occurred')
        print(e)
        return {
            "message": str(e),
            "status": "error",
            "data": None
        }



@user_router.put("/users/{user_id}")
def update_user(user_id: int, user_update: user_create, db: Session = Depends(get_db)):
    try:
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        for key, value in user_update.dict().items():
            setattr(user, key, value)
        db.commit()
        db.refresh(user)
        return {
            "data": user,
            "message": "User updated successfully",
            "status": "success"
        }
    except Exception as e:
        print('An exception occurred')
        print(e)
        return {
            "message": str(e),
            "status": "error",
            "data": None
        }



@user_router.delete("/users/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    try:
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        db.delete(user)
        db.commit()
        return {
            "message": "User deleted successfully",
            "status": "success"
        }
    except Exception as e:
        print('An exception occurred')
        print(e)
        return {
            "message": str(e),
            "status": "error",
            "data": None
        }

    

@user_router.post("/login", dependencies=[Depends(verify_api_key)])
def Login_user(user: login_user, db: Session = Depends(get_db)):
    try:
        db_user = db.query(User).filter(User.email == user.email).first()
        if not db_user:
            raise HTTPException(status_code=404, detail="User not found")
        is_valid_password = verify_password(user.password, db_user.password)
        if is_valid_password == False:
            raise HTTPException(status_code=401, detail="Invalid password")
        token = create_access_token(data={"email": db_user.email, "name": db_user.username, "user_id": db_user.id})
        user_data = {
            "name": db_user.username,
            "email": db_user.email,
            "token": token
        }

        return {
            "data": user_data,
            "message": "User logged in successfully",
            "status": "success"
        }
    except Exception as e:
        print('An exception occurred')
        print(e)
        return {
            "message": str(e),
            "status": "error",
            "data": None
        }