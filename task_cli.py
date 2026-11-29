import sys
import json

#looks for JSON file that contains data
try:
    with open("tasks.json", "r") as f:
        tasks = json.load(f)
except (FileNotFoundError, json.JSONDecodeError):
    tasks = []

#define command variable. Used for comparing arguments from the terminal.
command = sys.argv[1]
                
#Define add command. Defines ID on max value of ID in the database. 
if command == "add":
    print("you want to add:", '"'+sys.argv[2]+'"')
    new_task = {"id": max((i["id"] for i in tasks), default=0)+1, "description": sys.argv[2], "status": "todo"}
    tasks.append(new_task)
    print("Task added successfully (ID " + str(new_task["id"]) + ")")
elif command == "update": #Define update command. Uses arguments as the variables
    for task in tasks: #loop through tasks database
        if task["id"] == int(sys.argv[2]): #finds the task whose id matches stdin
            task["description"] = sys.argv[3] #updates the content of description key
            print("Task updated successfully. New task is: \""+task["description"]+"\"" ) #print message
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