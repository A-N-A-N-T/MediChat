from fastapi import APIRouter , Depends , HTTPException , status
from sqlalchemy.orm import Session

from app.database.dependencies import get_db
from app.services.auth_service import AuthService
from app.schemas.auth_schema import UserResponse , UserRegister
from fastapi.security import OAuth2PasswordRequestForm
from app.api.dependencies.auth import get_current_user
from app.models.user import User
from app.schemas.auth_schema import (
    Token,
    UserLogin,
)

router = APIRouter(
    prefix="/auth",
    tags = ["Authentication"],
)


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
)
def register_user(
   user_data : UserRegister,
   db: Session = Depends(get_db),
):
   """
    Register a new user.
   """
   try: 
      return AuthService.register_user(
        db=db,
        user_data=user_data,
      )

   except ValueError as error : 
     raise HTTPException(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail=str(error),
     )


@router.post(
    "/login",
    response_model=Token,
)
def login_user(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db),
):
    """
    Authenticate user and return JWT token.
    """

    try:
        return AuthService.login_user(
            db=db,
            email=form_data.username,
            password=form_data.password,
        )

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(error),
        )
        

@router.get(
    "/me",
    response_model=UserResponse,
)
def get_me(
    current_user: User = Depends(get_current_user),
):
    """
    Return the currently authenticated user.
    """

    return current_user