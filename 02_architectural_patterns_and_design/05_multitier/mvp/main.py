from model import Model
from presenter import Presenter
from view import TodoList


def main() -> None:
    model = Model()
    presenter = Presenter(model)
    view = TodoList(presenter)
    presenter.view = view  # Now that view is initialized, link it back to the presenter
    presenter.run()


if __name__ == "__main__":
    main()
