# To-Do List Application

## Overview

The To-Do List Application is a Python-based command-line application developed as part of the Python Development Internship at Saiket Systems.

The application allows users to manage their tasks through a simple menu-driven interface.

## Features

- Add new tasks
- View all tasks
- Mark tasks as completed
- Delete tasks
- Menu-driven task management
- Input validation
- Error handling for invalid numeric input

## Technologies Used

- Python
- Lists
- Dictionaries
- Functions
- Conditional Statements
- Loops
- Exception Handling

## How to Run

1. Make sure Python is installed.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run the following command:

```bash
python todo.py
```

## Application Menu

```text
===== TO-DO LIST APPLICATION =====
1. Add Task
2. View Tasks
3. Mark Task Completed
4. Delete Task
5. Exit
```

## How It Works

### Add Task
The user enters a task description and the task is stored in the task list.

### View Tasks
The application displays each task with its task number and status.

### Mark Task Completed
The user selects a task number and the task status is changed from Pending to Completed.

### Delete Task
The user selects a task number and the selected task is removed from the list.

### Input Validation
The application checks whether the selected task number is valid.

### Error Handling
The application handles invalid numeric input using `try-except`.


## Example

```text
===== TO-DO LIST APPLICATION =====
1. Add Task
2. View Tasks
3. Mark Task Completed
4. Delete Task
5. Exit

Enter your choice: 1
Enter your task: Prepare for the interview
Task added successfully!

Enter your choice: 2
1. Prepare for the interview - Pending

Enter your choice: 3
Enter your task number: 1
Task marked as completed successfully!
```


## Learning Outcomes

Through this project, I practiced:

- Python data structures
- Functions
- Loops
- Conditional statements
- List indexing
- Dictionary operations
- Exception handling
- Menu-driven application development


## Future Improvements

- Store tasks permanently using a file or database
- Add task priorities
- Add due dates
- Add a graphical user interfaces