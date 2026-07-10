# Todo List CLI — Project Specification

This document defines the complete requirements for building the Todo List CLI application. An implementation agent should treat this file as the source of truth for behavior, structure, and acceptance criteria.

---

## 1. Overview

### Purpose

Build a lightweight, interactive command-line application that lets operations coordinators manage daily tasks from the terminal. Tasks must persist across terminal sessions via a local CSV file.

### Out of Scope

- Editing/updating an existing task in place (users delete and re-add instead)
- Web UI, database, or third-party dependencies
- Authentication or multi-user support
- Task completion/status tracking (all tasks are pending)

---

## 2. Technical Constraints

| Constraint | Requirement |
|---|---|
| Language | Python 3 |
| Standard library only | Use `csv`, `os`, `input()` — no third-party packages |
| Entry point | `main.py` |
| Persistence file | `todos.csv` in the project root |

---

## 3. Project Structure

```
root/
├── main.py        # Application logic and interactive CLI loop
├── todos.csv      # Runtime data file (created/updated by the app)
```

---

## 4. Data Model

### In-Memory State

- A module-level list named `todos` stores task titles as strings.
- A module-level boolean `stop` controls the main menu loop.
- Task positions are **1-based** when displayed to the user and when deleting.

### File Format (`todos.csv`)

- One task per row, single column, written with Python's `csv.writer`.
- Each row contains one field: the task title.
- No header row.
- Example:

```csv
Call vendor about shipment
Update delivery schedule
Review warehouse inventory
```

### Startup Behavior

- On launch, if `todos.csv` exists, load it into memory **silently** (no error message).
- If tasks were loaded and the list is non-empty, print:

```
  Loaded N saved task(s) from todos.csv.
```

- If the file does not exist, start with an empty list. Do not print an error on startup.

---

## 5. Required Functions

All functions live in `main.py` and operate on the global `todos` list unless noted.

### `get_todos()`

- Returns the current in-memory `todos` list.

### `add_one_task(title: str) -> None`

- Appends `title` to the end of `todos`.
- Does not validate empty strings at this layer (validation happens in the CLI loop).

### `print_list() -> None`

- Prints all tasks with 1-based numeric positions.
- Format requirements:

```
----------------------------------------
  YOUR TASKS
----------------------------------------
  [1] Task title one
  [2] Task title two
----------------------------------------
  Total: 2 task(s)
```

- If the list is empty:

```
----------------------------------------
  YOUR TASKS
----------------------------------------
  (no pending tasks)
----------------------------------------
```

- Use a divider string of 40 hyphens: `"-" * 40`.

### `delete_task(number_to_delete) -> bool`

- Removes the task at the given **1-based** position.
- Returns `True` on success, `False` on failure.
- Must **never raise an exception** or crash the app.
- Failure cases:

| Condition | Message | Return |
|---|---|---|
| Empty list | `There are no tasks to delete.` | `False` |
| Non-numeric input | `Invalid task number. Please enter a number.` | `False` |
| Out of range (< 1 or > len) | `Invalid task number. Choose a number between 1 and {len(todos)}.` | `False` |

- On success, print:

```
  Deleted: "{removed task title}"
```

- Accept both `int` and string input (CLI passes strings from `input()`).

### `save_todos() -> None`

- Writes the current `todos` list to `todos.csv`, overwriting the file.
- Use `csv.writer` with `newline=""`.
- One task per row, single column.

### `load_todos() -> bool`

- Reads tasks from `todos.csv` into memory, **replacing** the current list.
- Returns `True` on success, `False` if the file does not exist.
- If the file is missing, print:

```
  todos.csv not found. Save tasks first or check the file path.
```

- Do **not** clear the in-memory list if the file is missing.
- Use `csv.reader` with `newline=""`.
- Skip empty rows.

### `print_menu() -> None`

- Prints the interactive menu (see Section 6).

---

## 6. Interactive CLI

### Launch

```bash
python3 main.py
```

### Welcome Screen

```
----------------------------------------
  Welcome to Todo List CLI
----------------------------------------
```

Followed by auto-load message if applicable (see Section 4).

### Menu

Displayed on every loop iteration:

```
----------------------------------------
  TODO LIST
----------------------------------------
  1. Add one task
  2. Delete a task
  3. Print the current list of tasks
  4. Save todo's to todos.csv
  5. Load todo's from todos.csv
  6. Exit
----------------------------------------

  Choose an option:
```

### Menu Actions

| Option | Behavior |
|---|---|
| `1` | Prompt `Task title: `. Strip whitespace. If empty, print `Task title cannot be empty.` Otherwise call `add_one_task()` and print `Added: "{title}"`. |
| `2` | Call `print_list()` first, then prompt `Task number to delete: `. Call `delete_task()`. |
| `3` | Call `print_list()`. |
| `4` | Call `save_todos()`. Print `Saved N task(s) to todos.csv.` |
| `5` | Call `load_todos()`. If successful, print `Loaded N task(s) from todos.csv.` |
| `6` | Call `save_todos()`, then print exit message and stop the loop. |
| Other | Print `Invalid option. Please enter a number from 1 to 6.` and continue. |

### Exit Message

```
----------------------------------------
  Saved N task(s) to todos.csv.
  TODOs saved. Goodbye!
----------------------------------------
```

### Session Rules

- Users can add unlimited tasks in a single run.
- The app runs in a `while` loop until option `6` is chosen.
- All user input should be stripped of leading/trailing whitespace.
- The app must not crash on invalid input; always return to the menu.

---

## 7. Persistence Rules

1. **Auto-load on startup**: If `todos.csv` exists, load it before showing the menu.
2. **Auto-save on exit**: Option `6` always saves before quitting.
3. **Manual save**: Option `4` saves at any time.
4. **Manual reload**: Option `5` reloads from disk, replacing in-memory tasks.
5. **Critical invariant**: Exiting must never wipe an existing file unintentionally. Because the app auto-loads on startup, the in-memory list reflects saved data before exit writes it back.

---

## 8. Error Handling Requirements

| Scenario | Expected Behavior |
|---|---|
| Delete with invalid number | Message + return to menu, list unchanged |
| Delete from empty list | Message + return to menu |
| Load when file missing | Message + return to menu, in-memory list unchanged |
| Empty task title on add | Message + return to menu, no task added |
| Invalid menu option | Message + return to menu |

The application must **never** exit with an unhandled exception during normal interactive use.

---
