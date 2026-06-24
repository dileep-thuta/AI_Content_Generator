from app.database.database import Base, engine
from app.models.content import ContentHistory

# Import all models
from app.models.user import User

Base.metadata.create_all(bind=engine)

print("Tables Created Successfully")