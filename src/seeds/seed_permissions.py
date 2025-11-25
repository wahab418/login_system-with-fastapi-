from src.database import get_db
from src.models.permission import Permission

db = next(get_db())

permissions_list = [
    {"name": "create_tasks", "description": "Can create tasks"},
    {"name": "view_tasks", "description": "Can view tasks"},
    {"name": "edit_tasks", "description": "Can edit tasks"},
    {"name": "delete_tasks", "description": "Can delete tasks"},
    {"name": "manage_users", "description": "Can manage users"},
    {"name": "assign_roles", "description": "Can assign roles"},
]

for perm in permissions_list:
    existing = db.query(Permission).filter(Permission.name == perm["name"]).first()
    if not existing:
        new_perm = Permission(
            name=perm["name"],
            description=perm["description"]
        )
        db.add(new_perm)

db.commit()
print("Permissions seeded successfully!")
