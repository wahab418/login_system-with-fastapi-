# src/seeds/seed_roles_permissions.py

from src.database import get_db
from src.models.role import Role
from src.models.permission import Permission

db = next(get_db())

print("database....................")

# --- Seed Roles ---
roles_list = [
    {"name": "admin", "description": "Administrator role"},
    {"name": "user", "description": "Regular user role"},
]

for role_data in roles_list:
    existing_role = db.query(Role).filter(Role.name == role_data["name"]).first()
    if not existing_role:
        new_role = Role(**role_data)
        db.add(new_role)

db.commit()
print("Roles seeded successfully!")


# --- Seed Permissions ---
permissions_list = [
    {"name": "create_tasks", "description": "Can create tasks"},
    {"name": "view_tasks", "description": "Can view tasks"},
    {"name": "edit_tasks", "description": "Can edit tasks"},
    {"name": "delete_tasks", "description": "Can delete tasks"},
    {"name": "manage_users", "description": "Can manage users"},
    {"name": "assign_roles", "description": "Can assign roles"},
]

for perm_data in permissions_list:
    existing_perm = db.query(Permission).filter(Permission.name == perm_data["name"]).first()
    if not existing_perm:
        new_perm = Permission(**perm_data)
        db.add(new_perm)

db.commit()
print("Permissions seeded successfully!")


# --- Assign all permissions to Admin role ---
admin_role = db.query(Role).filter(Role.name == "admin").first()
if not admin_role:
    raise Exception("Admin role not found!")

all_permissions = db.query(Permission).all()

admin_role.permissions = all_permissions
db.commit()

print("All permissions assigned to admin successfully!")


