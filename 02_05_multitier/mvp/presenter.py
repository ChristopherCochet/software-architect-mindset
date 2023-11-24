from __future__ import annotations

from typing import Protocol

from model import Model


class View(Protocol):
    def init_ui(self) -> None:
        ...

    def get_entry_text(self) -> str:
        ...

    def clear_entry(self) -> None:
        ...

    def update_task_list(self, tasks: list[str]) -> None:
        ...

    @property
    def selected_task(self) -> str:
        ...

    def mainloop(self) -> None:
        ...


class Presenter:
    def __init__(self, model: Model) -> None:
        self.model = model
        self.view: View | None = None

    def handle_add_task(self, event=None) -> None:
        if not self.view:
            return
        task = self.view.get_entry_text()
        if not task:
            return
        self.view.clear_entry()
        self.model.add_task(task)
        self.update_task_list()

    def handle_delete_task(self, event=None) -> None:
        if not self.view:
            return
        self.model.delete_task(self.view.selected_task)
        self.update_task_list()

    def update_task_list(self) -> None:
        if not self.view:
            return
        tasks = self.model.get_tasks()
        self.view.update_task_list(tasks)

    def run(self) -> None:
        if not self.view:
            return
        self.view.init_ui()
        self.update_task_list()
        self.view.mainloop()
