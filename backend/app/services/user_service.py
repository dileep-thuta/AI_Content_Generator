from sqlalchemy.orm import Session
from app.models.user import User
from app.auth.security import verify_password

def get_user_by_email(db: Session, email: str):
    return db.query(User).filter(User.email == email).first()


def authenticate_user(db: Session, email: str, password: str):

    # THIS LINE IS MISSING
    user = get_user_by_email(db, email)

    print("Entered Email:", email)
    print("Entered Password:", password)
    print("User Found:", user)

    if not user:
        return None

    print("Stored Hash:", user.password)

    result = verify_password(password, user.password)

    print("Password Match:", result)

    if not result:
        return None

    return user