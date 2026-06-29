from sqlalchemy.orm import Session

from app.models.user import User


# tthis file code actually help to do actual interaction btwn user and db


class UserRepository:

    @staticmethod
    def get_by_email(
        db: Session,
        email: str
    ) -> User | None:
        """
        Fetch user by email.
        """

        return (
            db.query(User)
            .filter(User.email == email)
            .first()
        )

    @staticmethod
    def create_user(
        db: Session,
        user: User
    ) -> User:
        """
        Save a new user.
        """

        db.add(user)
        db.commit()
        db.refresh(user)

        return user


    @staticmethod
    def get_by_id(
        db: Session,
        user_id: str,
    ) -> User | None:
        """
        Fetch user by id.
        """

        return (
            db.query(User)
            .filter(User.id == user_id)
            .first()
        )


