from sqlalchemy.orm import Session
from app.models.content import ContentHistory

def get_history(db: Session, user_id: int):
    return (
        db.query(ContentHistory)
        .filter(ContentHistory.user_id == user_id)
        .order_by(ContentHistory.created_at.desc())
        .all()
    )