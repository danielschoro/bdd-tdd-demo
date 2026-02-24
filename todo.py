class TodoList:
    def __init__(self) -> None:
        self._items: list[dict[str, str]] = []

    def add(self, item: str) -> None:
        self._items.append({"item": item, "status": "pending"})

    def complete(self, item: str) -> None:
        for entry in self._items:
            if entry["item"] == item:
                entry["status"] = "done"
                return
        raise ValueError(f"Item not found: {item}")

    def delete(self, item: str) -> None:
        self._items = [entry for entry in self._items if entry["item"] != item]

    def list(self) -> list[dict[str, str]]:
        return list(self._items)
