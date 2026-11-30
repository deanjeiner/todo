import sys
import json
from datetime import datetime

#looks for JSON file that contains data
try:
    with open("tasks.json", "r") as f:
        tasks = json.load(f)
except (FileNotFoundError): #handles file not found
    tasks = []
except (json.JSONDecodeError): #handling corrupted json files
    print("Error: tasks.json is corrupted, fix or delete it")
    sys.exit(1)

if len(sys.argv) < 2: #no command error handling
    print("Error: no command given")
    print("Commands: add, update, delete, mark-in-progress, mark-done, list")
    sys.exit(1)

command = sys.argv[1] #define command variable. Used for comparing arguments from the terminal.
now = datetime.now().isoformat(timespec="seconds") #defines now when program is run. 
                
#Define add command. Defines ID on max value of ID in the database. 
if command == "add":
    new_task = {"id": max((i["id"] for i in tasks), default=0)+1, "description": sys.argv[2], "status": "todo", "createdAt": now, "updatedAt": now}
    tasks.append(new_task)
    print("Task added successfully (ID " + str(new_task["id"]) + ")")


elif command == "update": #Define update command. Uses arguments as the variables
    for task in tasks: #loop through tasks database
        if task["id"] == int(sys.argv[2]): #finds the task whose id matches stdin
            task["description"] = sys.argv[3] #updates the content of description key
            task["updatedAt"] = now #updates the update-time
            print("Task updated successfully. New task is: \""+task["description"]+"\"" ) 
            break


elif command == "delete": #define delete command
    kept = []
    ids_to_delete = [] #creates a variable list of ids to be deleted
    for arg in sys.argv[2:]: #checks every item in sys.argv[2:] (stings) one by one. Calls them 'arg' instead of sys.argv[2]
        ids_to_delete.append(int(arg)) #appends the ids to be deleted to the variable, as an interger instead of a (string)
    deleted_text = ", ".join(sys.argv[2:])
    print(f"deleting (IDs: {deleted_text})")
    for task in tasks:
        if task["id"] not in ids_to_delete: #compares task ids to ids to be deleted
            kept.append(task) # indented under the if, so this only runs for tasks whose id is not in ids_to_delete
    print(f"(IDs: {deleted_text}) sucessfully deleted")
    tasks = kept # replace the task list with only the kept tasks


elif command == "mark-in-progress": #Define in-progress command. Uses arguments as the variables
    for task in tasks: #loop through tasks database
        if task["id"] == int(sys.argv[2]): #finds the task whose id matches stdin
            task["status"] = "in-progress" #updates the content of description key
            print("Task updated successfully. New task status is: '"'in-progress'"'") 
            break


elif command in ("mark-in-progress", "mark-done"): #Define in-progress command. Uses arguments as the variables
    new_status = command.replace("mark-", "")   # "in-progress" or "done"
    for task in tasks: #loop through tasks database
        if task["id"] == int(sys.argv[2]): #finds the task whose id matches stdin
            task["status"] = new_status #updates the content of description key
            print(f'Task updated successfully. Task {task["id"]} now marked as {new_status}') 
            break


elif command == "list":
    status_filter = ()
    filtered_tasks = []

    def column_width(tasks, key):
            longest = 0
            for t in tasks:
                length = len(str(t[key]))
                if length > longest:
                    longest = length
            return longest
        
    def print_table(table):
    
        width_tid = max(column_width(table, "id"), len("ID"))
        width_desc = max(column_width(table, "description"),len("DESCRIPTION"))
        width_status = max(column_width(table, "status"), len("STATUS"))
        width_createdAt = max(column_width(table, "createdAt"), len("CREATED-AT"))
        
        print(f'{"ID":<{width_tid+3}}{"DESCRIPTION":<{width_desc+3}}{"STATUS":<{width_status+3}}{"CREATED-AT":<{width_createdAt+3}}{"UPDATED-AT"}')
        for task in table:
            desc, status, tid, created, updated = task["description"], task["status"], task["id"], task["createdAt"].replace("T", " "), task["updatedAt"].replace("T", " ")
            print(f'{tid:<{width_tid+2}} {desc:<{width_desc+2}} {status:<{width_status+2}} {created:<{width_createdAt+2}} {updated}')
    
    if len(sys.argv) > 3:
        print("Error: too many arguments")
    elif len(sys.argv) == 3:
        status_filter = sys.argv[2]
        if status_filter not in ("todo", "in-progress", "done"):
            print(f'Error: unknown status "{status_filter}"')
        else:
            for task in tasks:
                if task["status"] == status_filter:
                    filtered_tasks.append(task)
            print(f'Listing all {status_filter} tasks:\n')
            print_table(filtered_tasks)
    elif len(sys.argv) == 2:
        print("Listing all tasks:")
        print_table(tasks)

else:
    print(f'Error: unknown command "{" ".join(sys.argv[1:])}"')
    print("Commands: add, update, delete, mark-in-progress, mark-done, list")
    
    


#edge cases: delete with no id, delete with invalid value(either id that doesn't exist or with garbage input data), maybe use if for the error codes
#more edge: update with no arg, or invalid arg. 
#more edge: no command at all (python task_cli.py) -> IndexError
# unknown command (task_cli.py hello)
# add with no description, or an empty one ("")
# update/mark with an id that doesn't exist -> currently silent
# mark-in-progress / mark-done: same id checks as update
# list with an invalid status (list banana)
# tasks.json corrupted -> currently starts empty and the next save overwrites it


with open("tasks.json", "w") as f:
    json.dump(tasks, f, indent=4)