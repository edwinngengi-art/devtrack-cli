import argparse

from rich.console import Console
from rich.table import Table

from services.project_service import ProjectService

console = Console()

parser = argparse.ArgumentParser(
    description="DevTrack CLI Project Management Tool"
)

subparsers = parser.add_subparsers(dest="command")


# user commands

add_user = subparsers.add_parser("add-user")
add_user.add_argument("--name", required=True)

subparsers.add_parser("list-users")

delete_user = subparsers.add_parser("delete-user")
delete_user.add_argument("--id", type=int, required=True)


# project commands

add_project = subparsers.add_parser("add-project")
add_project.add_argument("--title", required=True)
add_project.add_argument("--user-id", type=int, required=True)

subparsers.add_parser("list-projects")

user_projects = subparsers.add_parser("user-projects")
user_projects.add_argument("--user-id", type=int, required=True)

delete_project = subparsers.add_parser("delete-project")
delete_project.add_argument("--id", type=int, required=True)


# Task commands

add_task = subparsers.add_parser("add-task")
add_task.add_argument("--title", required=True)
add_task.add_argument("--project-id", type=int, required=True)

subparsers.add_parser("list-tasks")

complete_task = subparsers.add_parser("complete-task")
complete_task.add_argument("--id", type=int, required=True)

delete_task = subparsers.add_parser("delete-task")
delete_task.add_argument("--id", type=int, required=True)


args = parser.parse_args()


# Users

if args.command == "add-user":
    user = ProjectService.add_user(args.name)
    console.print(f"User '{user['name']}' added successfully")

elif args.command == "list-users":
    users = ProjectService.list_users()

    table = Table(title="Users")

    table.add_column("ID")
    table.add_column("Name")

    for user in users:
        table.add_row(
            str(user["id"]),
            user["name"]
        )

    console.print(table)

elif args.command == "delete-user":
    ProjectService.delete_user(args.id)
    console.print("User deleted")


# Projects

elif args.command == "add-project":
    project = ProjectService.add_project(
        args.title,
        args.user_id
    )

    console.print(
        f"Project '{project['title']}' added successfully"
    )

elif args.command == "list-projects":
    projects = ProjectService.list_projects()

    table = Table(title="Projects")

    table.add_column("ID")
    table.add_column("Title")
    table.add_column("Owner ID")

    for project in projects:
        table.add_row(
            str(project["id"]),
            project["title"],
            str(project["owner_id"])
        )

    console.print(table)

elif args.command == "user-projects":
    projects = ProjectService.get_user_projects(
        args.user_id
    )

    table = Table(title="User Projects")

    table.add_column("ID")
    table.add_column("Title")

    for project in projects:
        table.add_row(
            str(project["id"]),
            project["title"]
        )

    console.print(table)

elif args.command == "delete-project":
    ProjectService.delete_project(args.id)
    console.print("Project deleted")


# Tasks

elif args.command == "add-task":
    task = ProjectService.add_task(
        args.title,
        args.project_id
    )

    if task:
        console.print(
            f"Task '{task['title']}' added successfully"
        )
    else:
        console.print("Project not found")

elif args.command == "list-tasks":
    tasks = ProjectService.list_tasks()

    table = Table(title="Tasks")

    table.add_column("ID")
    table.add_column("Title")
    table.add_column("Project ID")
    table.add_column("Completed")

    for task in tasks:
        table.add_row(
            str(task["id"]),
            task["title"],
            str(task["project_id"]),
            str(task["completed"])
        )

    console.print(table)

elif args.command == "complete-task":
    ProjectService.complete_task(args.id)
    console.print("Task marked complete")

elif args.command == "delete-task":
    ProjectService.delete_task(args.id)
    console.print("Task deleted")

else:
    parser.print_help()