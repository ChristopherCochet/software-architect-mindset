from abc import ABC, abstractmethod
from dataclasses import dataclass
from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel
import uvicorn


# Core Domain Model (Innermost)
@dataclass
class User:
    id: str
    name: str


# Port (Interface in Core)
class UserRepository(ABC):
    @abstractmethod
    def add_user(self, user: User) -> User:
        pass

    @abstractmethod
    def get_user(self, user_id: str) -> User | None:
        pass


# Core Application Service (Inner Circle)
class UserService:
    def __init__(self, repository: UserRepository) -> None:
        self.repository = repository

    def create_user(self, user_id: str, name: str) -> User:
        user = User(user_id, name)
        return self.repository.add_user(user)

    def find_user(self, user_id: str) -> User | None:
        return self.repository.get_user(user_id)


# Adapter for Repository (Outer Circle)
class InMemoryUserRepository(UserRepository):
    def __init__(self):
        self.users: dict[str, User] = {}

    def add_user(self, user: User) -> User:
        self.users[user.id] = user
        return user

    def get_user(self, user_id: str) -> User | None:
        return self.users.get(user_id)


# Dependency Injection of the repository. Note: I use a global variable here.
# Normally, you would connect to a database.
REPOSITORY = InMemoryUserRepository()


def get_repository():
    return REPOSITORY


# Adapter for FastAPI (Outermost Circle)
app = FastAPI()


class UserCreate(BaseModel):
    id: str
    name: str


@app.post("/user")
def create_user(user: UserCreate, repo: UserRepository = Depends(get_repository)):
    service = UserService(repo)
    created_user = service.create_user(user.id, user.name)
    return created_user


@app.get("/user/{user_id}")
def read_user(user_id: str, repo: UserRepository = Depends(get_repository)):
    service = UserService(repo)
    user = service.find_user(user_id)
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user


def main():
    uvicorn.run(app, host="0.0.0.0", port=8000)


if __name__ == "__main__":
    main()
