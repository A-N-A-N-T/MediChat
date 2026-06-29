from sqlalchemy.orm import Session

from app.core.security import hash_password
from app.models.user import User
from app.repositories.user_repository import UserRepository
from app.schemas.auth_schema import UserRegister


from app.core.security import (
    create_access_token,
    verify_password,
)

from app.schemas.auth_schema import (
    Token,
    UserLogin,
)



class AuthService:
    """
    Service class responsible for authentication-related
    business logic.
    """

    @staticmethod
    def register_user(
        db: Session,
        user_data: UserRegister
    ) -> User:
        """
        Register a new user.

        Args:
            db: Database session.
            user_data: Registration request data.

        Returns:
            User: Newly created user.

        Raises:
            ValueError: If email already exists.
        """

        existing_user = UserRepository.get_by_email(
            db=db,
            email=user_data.email,
        )

        if existing_user:
            raise ValueError("Email is already registered.")

        user = User(
            name=user_data.name,
            email=user_data.email,
            hashed_password=hash_password(
                user_data.password
            ),
        )

        return UserRepository.create_user(
            db=db,
            user=user,
        )


    @staticmethod
    def login_user(
        db: Session,
        email: str,
        password: str,
    ) -> Token:
        """
        Authenticate user and return JWT token.
        """

        user = UserRepository.get_by_email(
            db=db,
            email=email,
        )

        if user is None:
            raise ValueError("Invalid email or password.")

        if not verify_password(
            password,
            user.hashed_password,
        ):
            raise ValueError("Invalid email or password.")

        access_token = create_access_token(
            subject=user.id,
        )

        return Token(
            access_token=access_token,
            token_type="bearer",
        )