from fastapi import HTTPException, status
from src.models.user import User
from fastapi import Depends

def permission_required(permission_name: str):
    def wrapper(current_user: User = Depends()):
        user_permissions = [p.name for role in current_user.roles for p in role.permissions]
        if permission_name not in user_permissions:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Permission denied")
        return True
    return wrapper
