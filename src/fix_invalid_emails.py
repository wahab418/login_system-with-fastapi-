# fix_invalid_emails.py
from src.database import get_db
from src.models.user import User

db = next(get_db())

for user in db.query(User).all():
    if "@" not in user.email:
        user.email = f"{user.username}@example.com"
        db.add(user)
db.commit()
print("Fixed invalid emails in DB")
