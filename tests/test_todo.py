from todo import TodoList


def test_add_todo():
    todo_list = TodoList()
    todo_list.add("Buy groceries")
    items = [entry["item"] for entry in todo_list.list()]
    assert "Buy groceries" in items


def test_complete_todo():
    todo_list = TodoList()
    todo_list.add("Write report")
    todo_list.complete("Write report")
    entry = next(e for e in todo_list.list() if e["item"] == "Write report")
    assert entry["status"] == "done"


def test_list_todos_with_status():
    todo_list = TodoList()
    todo_list.add("Clean house")
    todo_list.add("Walk the dog")
    todo_list.complete("Walk the dog")
    result = todo_list.list()
    assert result == [
        {"item": "Clean house", "status": "pending"},
        {"item": "Walk the dog", "status": "done"},
    ]


def test_delete_todo():
    todo_list = TodoList()
    todo_list.add("Buy milk")
    todo_list.add("Call dentist")
    todo_list.delete("Buy milk")
    items = [entry["item"] for entry in todo_list.list()]
    assert "Buy milk" not in items
    assert "Call dentist" in items
