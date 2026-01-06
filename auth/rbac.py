# auth/rbac.py
from enum import Enum
from functools import wraps

class UserRole(Enum):
    OPERATOR = "operator"
    SUPERVISOR = "supervisor"
    ADMIN = "admin"

class Permission(Enum):
    WEIGH_TRUCK = "weigh_truck"
    MODIFY_WEIGHT = "modify_weight"
    DELETE_RECORD = "delete_record"
    MANAGE_USERS = "manage_users"
    VIEW_REPORTS = "view_reports"
    SYSTEM_CONFIG = "system_config"

ROLE_PERMISSIONS = {
    UserRole.OPERATOR: [
        Permission.WEIGH_TRUCK,
        Permission.VIEW_REPORTS
    ],
    UserRole.SUPERVISOR: [
        Permission.WEIGH_TRUCK,
        Permission.MODIFY_WEIGHT,
        Permission.VIEW_REPORTS
    ],
    UserRole.ADMIN: [
        Permission.WEIGH_TRUCK,
        Permission.MODIFY_WEIGHT,
        Permission.DELETE_RECORD,
        Permission.MANAGE_USERS,
        Permission.VIEW_REPORTS,
        Permission.SYSTEM_CONFIG
    ]
}

def require_permission(permission: Permission):
    """Decorator to check user permission"""
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            user_role = kwargs.get('user_role')
            
            if not user_role:
                raise PermissionError("No user role provided")
            
            user_role_enum = UserRole(user_role)
            
            if permission not in ROLE_PERMISSIONS.get(user_role_enum, []):
                raise PermissionError(
                    f"User role {user_role} does not have permission: {permission.value}"
                )
            
            return await func(*args, **kwargs)
        return wrapper
    return decorator

class AccessControl:
    def __init__(self, user_manager):
        self.user_manager = user_manager
    
    def check_permission(self, user_id: int, permission: Permission) -> bool:
        """Check if user has specific permission"""
        cursor = self.user_manager.db.execute(
            "SELECT role FROM users WHERE id = ?",
            (user_id,)
        )
        result = cursor.fetchone()
        
        if not result:
            return False
        
        user_role = UserRole(result[0])
        return permission in ROLE_PERMISSIONS.get(user_role, [])
    
    async def log_unauthorized_attempt(self, user_id: int, permission: str):
        """Log unauthorized access attempts"""
        await self.user_manager.log_user_action(
            user_id,
            'unauthorized_access',
            f'Attempted to access: {permission}'
        )