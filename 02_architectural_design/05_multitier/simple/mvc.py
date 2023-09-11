# Model
class UserModel:
    def __init__(self) -> None:
        self.users: list[str] = []

    def add_user(self, username: str) -> None:
        self.users.append(username)

    @property
    def most_recent_user(self) -> str:
        return self.users[-1]


# View
class UserView:
    def __init__(self, model: UserModel) -> None:
        self.model = model

    def get_username(self) -> str:
        return input("Enter username: ")

    def show_username(self) -> None:
        print(f"Added username: {self.model.most_recent_user}")


# Controller
class UserController:
    def __init__(self, model: UserModel, view: UserView) -> None:
        self.model = model
        self.view = view

    def run(self) -> None:
        username = self.view.get_username()
        self.model.add_user(username)
        self.view.show_username()


def main() -> None:
    model = UserModel()
    view = UserView(model)
    controller = UserController(model, view)
    controller.run()


if __name__ == "__main__":
    main()
