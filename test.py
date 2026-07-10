import csv
import io
import os
import subprocess
import sys
import unittest
from contextlib import redirect_stdout

import main
from main import add_one_task, delete_task, get_todos, load_todos, save_todos

TODO_FILE = "todos.csv"


class TodoAppTests(unittest.TestCase):

    def setUp(self):
        main.todos = []
        self._csv_existed = os.path.exists(TODO_FILE)
        self._csv_backup = None
        if self._csv_existed:
            with open(TODO_FILE, "r") as file:
                self._csv_backup = file.read()

    def tearDown(self):
        main.todos = []
        if self._csv_existed:
            with open(TODO_FILE, "w") as file:
                file.write(self._csv_backup)
        elif os.path.exists(TODO_FILE):
            os.remove(TODO_FILE)

    def test_initialize(self):
        self.assertEqual(get_todos(), [])

    def test_add_tasks(self):
        add_one_task("Make the bed")
        add_one_task("Make lunch")
        add_one_task("Clean kitchen")
        self.assertEqual(len(get_todos()), 3)

    def test_delete_valid_task(self):
        add_one_task("Make the bed")
        add_one_task("Make lunch")
        add_one_task("Clean kitchen")

        with redirect_stdout(io.StringIO()):
            result = delete_task(2)

        self.assertTrue(result)
        self.assertEqual(len(get_todos()), 2)
        self.assertEqual(get_todos()[0], "Make the bed")
        self.assertEqual(get_todos()[1], "Clean kitchen")

    def test_delete_out_of_range(self):
        add_one_task("Make the bed")
        add_one_task("Make lunch")

        with redirect_stdout(io.StringIO()):
            result = delete_task(4)

        self.assertFalse(result)
        self.assertEqual(len(get_todos()), 2)

    def test_delete_invalid_input(self):
        add_one_task("Make the bed")

        with redirect_stdout(io.StringIO()):
            result = delete_task("abc")

        self.assertFalse(result)
        self.assertEqual(get_todos(), ["Make the bed"])

    def test_delete_empty_list(self):
        with redirect_stdout(io.StringIO()):
            result = delete_task(1)

        self.assertFalse(result)
        self.assertEqual(get_todos(), [])

    def test_save_todos(self):
        add_one_task("Make the bed")
        add_one_task("Make lunch")
        add_one_task("Clean kitchen")
        save_todos()

        with open(TODO_FILE, "r", newline="") as file:
            saved_todos = [row[0] for row in csv.reader(file)]

        self.assertEqual(get_todos(), saved_todos)

    def test_load_todos(self):
        with open(TODO_FILE, "w") as file:
            file.write("\n".join(["jump", "run", "roll"]))

        self.assertTrue(load_todos())
        self.assertEqual(get_todos(), ["jump", "run", "roll"])

    def test_load_missing_file(self):
        add_one_task("Keep this task")

        if os.path.exists(TODO_FILE):
            os.remove(TODO_FILE)

        with redirect_stdout(io.StringIO()) as output:
            result = load_todos()

        self.assertFalse(result)
        self.assertEqual(get_todos(), ["Keep this task"])
        self.assertIn("todos.csv not found", output.getvalue())

    def test_exit_preserves_existing_todos(self):
        project_dir = os.path.dirname(os.path.abspath(__file__))
        csv_path = os.path.join(project_dir, TODO_FILE)

        with open(csv_path, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Call vendor"])
            writer.writerow(["Update schedule"])

        result = subprocess.run(
            [sys.executable, "main.py"],
            input="6\n",
            text=True,
            capture_output=True,
            cwd=project_dir,
        )

        self.assertEqual(result.returncode, 0)

        with open(csv_path, "r", newline="") as file:
            saved_todos = [row[0] for row in csv.reader(file)]

        self.assertEqual(saved_todos, ["Call vendor", "Update schedule"])

    def test_exit_autosaves(self):
        project_dir = os.path.dirname(os.path.abspath(__file__))
        csv_path = os.path.join(project_dir, TODO_FILE)
        session_input = "1\nCall vendor\n1\nUpdate schedule\n6\n"

        with open(csv_path, "w", newline="") as file:
            file.write("")

        result = subprocess.run(
            [sys.executable, "main.py"],
            input=session_input,
            text=True,
            capture_output=True,
            cwd=project_dir,
        )

        self.assertEqual(result.returncode, 0)
        self.assertIn("Saved 2 task(s) to todos.csv.", result.stdout)
        self.assertIn("Goodbye!", result.stdout)

        csv_path = os.path.join(project_dir, TODO_FILE)
        with open(csv_path, "r", newline="") as file:
            saved_todos = [row[0] for row in csv.reader(file)]

        self.assertEqual(saved_todos, ["Call vendor", "Update schedule"])


if __name__ == "__main__":
    unittest.main()
