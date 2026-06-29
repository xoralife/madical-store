from app.database import Base, engine
import app.models.user
import app.models.role

Base.metadata.create_all(engine)
print("Tables ban gayi! Ab PostgreSQL mein check karein.")