# Model
from typing import Protocol


class UserModel:
    def __init__(self) -> None:
        self.users: list[str] = []

    def add_user(self, username: str) -> None:
        self.users.append(username)


# Abstraction for the View
class View(Protocol):
    def get_username(self) -> None:
        ...

    def show_username(self, username: str) -> None:
        ...


# Presenter
class UserPresenter:
    def __init__(self, model: UserModel) -> None:
        self.model = model
        self.view: View | None = None

    def add_user(self, username: str) -> None:
        if not self.view:
            return
        self.model.add_user(username)
        self.view.show_username(username)

    def run(self) -> None:
        if not self.view:
            return
        self.view.get_username()


# View
class UserView:
    def __init__(self, presenter: UserPresenter) -> None:
        self.presenter = presenter

    def get_username(self) -> None:
        username = input("Enter username: ")
        self.presenter.add_user(username)

    def show_username(self, username: str) -> None:
        print(f"Added username: {username}")


def main() -> None:
    model = UserModel()
    presenter = UserPresenter(model)
    view = UserView(presenter)
    presenter.view = view  # Now that view is initialized, link it back to the presenter
    presenter.run()


if __name__ == "__main__":
    main()
