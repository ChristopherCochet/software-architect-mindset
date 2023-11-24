from dataclasses import dataclass
from enum import StrEnum


class Permission(StrEnum):
    READ = "read"
    WRITE = "write"


@dataclass
class Role:
    name: str
    permissions: list[Permission]


@dataclass
class User:
    name: str
    role: Role


# Check if a user has a specific permission
def has_permission(user: User, permission: Permission) -> bool:
    return permission in user.role.permissions


def main() -> None:
    # Create roles
    admin_role = Role("admin", [Permission.READ, Permission.WRITE])
    user_role = Role("user", [Permission.READ])

    # Assign roles to users
    admin = User("Alice", admin_role)
    user = User("Bob", user_role)

    # Example checks
    print(
        f"Does {admin.name} have write permission? {has_permission(admin, Permission.WRITE)}"
    )
    print(
        f"Does {user.name} have write permission? {has_permission(user, Permission.WRITE)}"
    )


if __name__ == "__main__":
    main()
