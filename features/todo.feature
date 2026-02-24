Feature: Todo List
  As a user
  I want to manage a list of todos
  So that I can track what I need to do

  Scenario: Add a todo
    Given an empty todo list
    When I add a todo "Buy groceries"
    Then the todo list should contain "Buy groceries"

  Scenario: Complete a todo
    Given a todo list with item "Write report"
    When I complete "Write report"
    Then "Write report" should be marked as done

  Scenario: List todos with status
    Given a todo list with items:
      | item           |
      | Clean house    |
      | Walk the dog   |
    And I complete "Walk the dog"
    When I list all todos
    Then I should see:
      | item           | status    |
      | Clean house    | pending   |
      | Walk the dog   | done      |

  Scenario: Delete a todo
    Given a todo list with items:
      | item           |
      | Buy milk       |
      | Call dentist   |
    When I delete "Buy milk"
    Then the todo list should not contain "Buy milk"
    And the todo list should contain "Call dentist"
