# DevTrack CLI

## Overview

DevTrack CLI is a command-line project management tool built with Python. It allows administrators to manage users, projects, and tasks for a software development team.

The application uses object-oriented programming, JSON file persistence, and a command-line interface built with argparse.

---

## Features

- Create users
- View users
- Delete users
- Create projects
- View projects
- View projects assigned to a user
- Delete projects
- Create tasks
- View tasks
- Mark tasks as complete
- Delete tasks
- Save data using JSON
- Display data using Rich tables
- Unit testing using pytest

---

## Technologies Used

- Python 3
- argparse
- JSON
- Rich
- Pytest

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
```

Navigate to the project folder:

```bash
cd devtrack-cli
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Usage

Add a user:

```bash
python main.py add-user --name "Alex"
```

List users:

```bash
python main.py list-users
```

Add a project:

```bash
python main.py add-project --title "School Portal" --user-id 1
```

List projects:

```bash
python main.py list-projects
```

View projects assigned to a user:

```bash
python main.py user-projects --user-id 1
```

Add a task:

```bash
python main.py add-task --title "Build Login Page" --project-id 1
```

List tasks:

```bash
python main.py list-tasks
```

Mark a task as complete:

```bash
python main.py complete-task --id 1
```

Delete a task:

```bash
python main.py delete-task --id 1
```

---

## Running Tests

Run:

```bash
pytest
```

---

## Project Structure

```text
devtrack-cli/
│
├── main.py
│
├── models/
│   ├── user.py
│   ├── project.py
│   └── task.py
│
├── services/
│   ├── data_manager.py
│   └── project_service.py
│
├── data/
│   └── database.json
│
├── tests/
│   ├── test_user.py
│   ├── test_project.py
│   └── test_task.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Author

Edwin Ngengi