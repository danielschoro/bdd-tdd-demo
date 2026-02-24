from behave import given, when, then

from todo import TodoList


@given("an empty todo list")
def step_empty_todo_list(context):
    context.todo_list = TodoList()


@given('a todo list with item "{item}"')
def step_todo_list_with_item(context, item):
    context.todo_list = TodoList()
    context.todo_list.add(item)


@given("a todo list with items:")
def step_todo_list_with_items(context):
    context.todo_list = TodoList()
    for row in context.table:
        context.todo_list.add(row["item"])


@when('I add a todo "{item}"')
def step_add_todo(context, item):
    context.todo_list.add(item)


@when('I complete "{item}"')
@given('I complete "{item}"')
def step_complete_todo(context, item):
    context.todo_list.complete(item)


@when("I list all todos")
def step_list_todos(context):
    context.result = context.todo_list.list()


@when('I delete "{item}"')
def step_delete_todo(context, item):
    context.todo_list.delete(item)


@then('the todo list should not contain "{item}"')
def step_todo_list_should_not_contain(context, item):
    items = [entry["item"] for entry in context.todo_list.list()]
    assert item not in items, f"'{item}' unexpectedly found in {items}"


@then('the todo list should contain "{item}"')
def step_todo_list_should_contain(context, item):
    items = [entry["item"] for entry in context.todo_list.list()]
    assert item in items, f"'{item}' not found in {items}"


@then('"{item}" should be marked as done')
def step_item_should_be_done(context, item):
    for entry in context.todo_list.list():
        if entry["item"] == item:
            assert entry["status"] == "done", f"'{item}' is not done"
            return
    raise AssertionError(f"'{item}' not found")


@then("I should see:")
def step_should_see(context):
    result = context.result
    for row in context.table:
        match = next((e for e in result if e["item"] == row["item"]), None)
        assert match is not None, f"'{row['item']}' not found"
        assert match["status"] == row["status"], (
            f"Expected '{row['item']}' to be {row['status']}, got {match['status']}"
        )
