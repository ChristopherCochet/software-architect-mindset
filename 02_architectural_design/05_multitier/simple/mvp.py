# Model
from typing import Protocol


class UserModel:
    def __init__(self) -> None:
        self.users: list[str] = []

    def add_user(self, username: str) -> None:
        self.users.append(username)


# Abstraction for the View
class View(Protocol):
    def get_username(self) -> str:
        ...

    def show_username(self, username: str) -> None:
        ...


# Presenter
class UserPresenter:
    def __init__(self, model: UserModel) -> None:
        self.model = model
        self.view: View | None = None

    def add_user(self, username: str) -> None:
        self.model.add_user(username)
        if self.view:
            self.view.show_username(username)


# View
class UserView:
    def __init__(self, presenter: UserPresenter) -> None:
        self.presenter = presenter

    def get_username(self) -> str:
        return input("Enter username: ")

    def show_username(self, username: str) -> None:
        print(f"Added username: {username}")

    def run(self) -> None:
        username = self.get_username()
        self.presenter.add_user(username)


def main() -> None:
    model = UserModel()
    presenter = UserPresenter(model)
    view = UserView(presenter)
    presenter.view = view  # Now that view is initialized, link it back to the presenter
    view.run()


if __name__ == "__main__":
    main()
