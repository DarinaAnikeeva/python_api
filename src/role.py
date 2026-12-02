from fastapi import Depends, HTTPException

from src.models import User, UserRole
from src.security import get_current_user


def require_role(*allowed_roles: UserRole):
    def role_checker(current_user: User = Depends(get_current_user)) -> User:
        if current_user.role not in [r.value for r in allowed_roles]:
            raise HTTPException(status_code=403, detail="Недостаточно прав")
        return current_user
    return role_checker