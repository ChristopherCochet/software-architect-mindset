# Model
class UserModel:
    def __init__(self) -> None:
        self.users: list[str] = []

    def add_user(self, username: str) -> None:
        self.users.append(username)


# ViewModel
class UserViewModel:
    def __init__(self, model: UserModel) -> None:
        self.model = model

    def add_user(self, username: str) -> str:
        self.model.add_user(username)
        return f"Added username: {username}"


# View
class UserView:
    def __init__(self, viewmodel: UserViewModel) -> None:
        self.viewmodel = viewmodel

    def get_username(self) -> str:
        return input("Enter username: ")

    def run(self) -> None:
        username = self.get_username()
        message = self.viewmodel.add_user(username)
        print(message)


# Main
def main() -> None:
    model = UserModel()
    viewmodel = UserViewModel(model)
    view = UserView(viewmodel)
    view.run()


if __name__ == "__main__":
    main()
