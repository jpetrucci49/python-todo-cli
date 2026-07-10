# Todo List CLI

A lightweight command-line tool for managing daily tasks. Add tasks as they come in, review your list, remove completed items, and persist everything to a local file so nothing is lost between terminal sessions.

## Requirements

- Python 3 installed on your machine

If you need help installing Python, see the [4Geeks Python installation guide](https://4geeks.com/how-to/what-is-pyenv-and-how-to-install-pyenv).

## Getting Started

1. Clone or download this repository.
2. Open a terminal in the project folder.
3. Start the application:

```bash
python3 main.py
```

You will see a welcome message and an interactive menu. If `todos.csv` already exists, your saved tasks are loaded automatically:

```
----------------------------------------
  Welcome to Todo List CLI
----------------------------------------

  Loaded 2 saved task(s) from todos.csv.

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

## Using the App

### Add a task (option 1)

Choose `1`, then enter a task title when prompted. You can add as many tasks as you need in the same session.

Empty titles are rejected with a message. Successful adds are confirmed:

```
  Added: "Call vendor about shipment"
```

### View all tasks (option 3)

Choose `3` to print every pending task with its position number:

```
----------------------------------------
  YOUR TASKS
----------------------------------------
  [1] Call vendor about shipment
  [2] Update delivery schedule
----------------------------------------
  Total: 2 task(s)
```

Use the bracketed numbers when deleting tasks.

### Delete a task (option 2)

Choose `2` to view the current list first, then enter the position number of the task you want to remove.

If the number is invalid, out of range, or the list is empty, the app shows a clear message and returns to the menu instead of crashing. Successful deletes are confirmed:

```
  Deleted: "Update delivery schedule"
```

### Save tasks (option 4)

Choose `4` to manually write the current in-memory task list to `todos.csv`:

```
  Saved 2 task(s) to todos.csv.
```

This is optional during a session because exiting also saves automatically.

### Load tasks (option 5)

Choose `5` to reload tasks from `todos.csv` into memory. This replaces the current in-memory list with whatever is stored in the file:

```
  Loaded 3 task(s) from todos.csv.
```

Use this if you edited `todos.csv` manually or want to discard unsaved in-memory changes and start fresh from the file.

### Exit (option 6)

Choose `6` to save your tasks and close the application:

```
----------------------------------------
  Saved 2 task(s) to todos.csv.
  TODOs saved. Goodbye!
----------------------------------------
```

Your list is written to `todos.csv` automatically on exit, so you do not need to save manually before quitting.

## Example Session

```bash
$ python3 main.py

  Choose an option: 1

  Task title: Call vendor about shipment

  Added: "Call vendor about shipment"

  Choose an option: 1

  Task title: Update delivery schedule

  Added: "Update delivery schedule"

  Choose an option: 3

----------------------------------------
  YOUR TASKS
----------------------------------------
  [1] Call vendor about shipment
  [2] Update delivery schedule
----------------------------------------
  Total: 2 task(s)

  Choose an option: 6

----------------------------------------
  Saved 2 task(s) to todos.csv.
  TODOs saved. Goodbye!
----------------------------------------
```

The next time you open the app, your saved tasks load automatically.

## Running Tests

To verify the core task functions, error handling, and auto-save on exit:

```bash
python3 test.py
```

The suite includes tests for:

- Adding and deleting tasks
- Invalid delete input and out-of-range positions
- Saving and loading from `todos.csv`
- Auto-save when exiting the app

## Data Storage

Tasks are stored in `todos.csv` in the project root. Saved tasks are loaded automatically when the app starts. The file is also updated when you exit, and can be saved manually at any time with option `4`.

## Notes

- There is no edit flow in this version. To change a task, delete it and add a new one.
- Tasks are kept in memory while the app runs. On startup, any existing `todos.csv` file is loaded into memory automatically.
- **Save** is still available if you want to persist changes without exiting.
