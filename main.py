"""To Do - Terminal To- Do list application
Features: Add, delete, Mark as done , priority, dead line , csv storage """

import csv
import os
import sys 
from datetime import datetime

FILE = "todos.csv"
FIELDS = ["id", "task", "priority", "deadline", "done", "created"]

RESET = "\033[0m]"
BOLD= "\033[1m]"
CYAN = "\033[96m]"
YELLOW = "\033[93m]"
GREEN = "\033[92m]"
RED= "\033[91m]"
GRAY = "\033[90m]"
WHITE = "\033[97m]"

PRIORITY_STYLE = {
    "High": (RED, "🔴"),
    "Medium": (YELLOW, "🟡"),
    "Low": (GREEN, "🟢")
}
def load_todos():
    if not os.path.exists(FILE):
        return []
    with open(FILE, newline="", encoding = "utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader)
def save_todos(todos):
    with open(FILE, "w", newline="", encoding = "utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(todos)
def next_id(todos):
    if not todos:
        return 1
    return max(int(t["id"]) for t in todos) +1 

def show_todo(todos):
    if not todos:
        return
        print(f"\n{BOLD}{CYAN}{'-' * 60}{RESET}")
        print(f"{BOLD}{WHITE} 📝 Your To-Do List {RESET}")
        print(f"{CYAN}{'-' * 60}{RESET}")

        Priority_order = {"High": 0, "Medium": 1, "Low": 2}
        sorted_todos = sorted(
                todos,
            key = lambda t :(
            t["done"]=="True",
            Priority_order.get(t["priority"], 99),
            t["deadline"] or "9999"
            )
        )
            
        for t in sorted_todos:
            tid = t["id"]
            task = t["task"]
            priority = t["priority"]   
            deadline = t["deadline"] or "No deadline"
            done = t["done"] == "True"
            color, icon = PRIORITY_STYLE.get(priority, ("WHITE", "⚪"))
            status = f"{GREEN}✅Done{RESET}" if done else f"{RED}⌛ Pending{RESET}"

            deadline_warn = "" 
            if not done and t["deadline"]:
                try:
                    dl = datetime.strptime(t["deadline"], "%Y-%m-%d")
                    if dl < datetime.now():
                        deadline_warn = f" {RED}⚠️ Overdue{RESET}"
                except :
                    pass

        task_display = f"{GRAY}{task}{RESET}" if not done else f"{WHITE}{task}{RESET}"
        
        print(f"{BOLD}#{tid}{RESET}{task_display}")
        print(f"   {icon} {color}{priority}{RESET} | Deadline: {deadline} {deadline_warn} {status}")
        print(f"{GRAY}{'.'}* 60{RESET}\n")

def add_todo(todos):
                print(f"\n{BOLD}{CYAN}➕    Add New To-Do   {RESET}")

                task = input(f"{CYAN} Task name: {RESET}").strip()
                if not task:
                    print(f"{RED}❌Task name cannot be empty!{RESET}")
                    return todos
                
                print(f"\n Priority :")
                print(f"{RED}1{RESET} 🔴High{RESET}")
                print(f"{YELLOW}2{RESET} 🟡Medium{RESET}")
                print(f"{GREEN}3{RESET} 🟢Low{RESET}")

                P = input(f"{CYAN} Choose priority (1-3)[DEFAULT = 2]: {RESET}").strip()
                priority_map = {"1": "High", "2": "Medium", "3": "Low"}
                priority = priority_map.get(P, "Medium")

                deadline= ""
                dl_input = input(f"{CYAN} Deadline (YYYY-MM-DD) or press Enter to skip : {RESET}").strip()
                if dl_input:
                    try:
                        datetime.strptime(dl_input, "%Y-%m-%d")
                        deadline = dl_input
                    except ValueError:
                        print(f"{YELLOW}⚠️ Invalid date format! Deadline will be ignored.{RESET}")
                new_task = {
                    "id": str(next_id(todos)),
                    "task": task,
                    "priority": priority,
                    "deadline": deadline,
                    "done": "False",
                    "created": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }
                todos.append(new_task)
                save_todos(todos)
                print(f"{GREEN}✅ Task added successfully!{RESET}") 
                return todos
def mark_done(todos):
        if not todos:
            print(f"{YELLOW}⚠️ No tasks to mark as done!{RESET}\n")
            return todos
        
        show_todo(todos)
        tid = input(f"{CYAN}Enter the ID of the task to mark as done: {RESET}").strip()
        
        original_len = len(todos)
        todos = [t for t in todos if t["id"] != tid]
        if len(todos) < original_len:
            save_todos(todos)
            print(f"{GREEN}✅ task #{tid} deleted . {RESET}\n")
        else:
            print(f"{RED}❌ Task #{tid} not found {RESET}\n")
        return todos
    
def show_summary(todos):
        total = len(todos)
        done = sum(1 for t in todos if t["done "] == "True")
        pending = total - done
        high = sum(1 for t in todos if t["priority"] == "High" and t["done "] == "False")
        overdue = 0
        for t in todos:
            if t["done "] == "False" and t["deadline"]:
                try:
                    if datetime.strptime(t["deadline"], "%Y-%m-%d") < datetime.now():
                        overdue += 1
                except ValueError:
                    pass

        print(f"\n{BOLD}{CYAN}{'-'*40} {RESET}")
        print(f"{BOLD}{WHITE}  📊 Summary {RESET}")
        print(f"{CYAN}{'-' * 40}{RESET}")
        print(f"{BOLD}Total Tasks: {total}{RESET}")
        print(f"{GREEN}✅ Done: {done}{RESET}")
        print(f"{YELLOW}⏳ Pending: {pending}{RESET}")
        print(f"{RED}⚠️ Overdue: {overdue}{RESET}")
        print(f"{RED}🔴 High Priority: {high}{RESET}")
        print(f"{CYAN}{'-' * 40}{RESET}\n")

def print_banner():
            print(f"""{BOLD}{CYAN}
            ╔═══════════════════════════════════════════════════════╗
            ║                                                       ║  
            ║           📝 Welcome to Your To-Do List!              ║      
            ║                                                       ║
            ╚═══════════════════════════════════════════════════════╝
           {RESET}""") 


def main_menu():
            print_banner()
            todos = load_todos()

            while True:
                print(f"{BOLD} Main Menu{RESET}")
                print(f"{CYAN}1{RESET}  Add New Task")
                print(f"{CYAN}2{RESET}  View All Tasks")
                print(f"{CYAN}3{RESET}  Mark Task as Done")
                print(f"{CYAN}4{RESET}  View Summary")
                print(f"{CYAN}5{RESET}  Exit\n")    

                choice = input(f"{CYAN}Choose an option (1-5): {RESET}").strip()
                if choice == "1":
                    todos= add_todo(todos)

                elif choice == "2":
                   show_todo(todos)
                elif choice == "3":
                    todos = mark_done(todos)
                
                elif choice == "4":
                    show_summary(todos)
                elif choice == "5":
                    print(f"\n{YELLOW}⚠️ Exiting... Goodbye!{RESET}")
                    break

                else:
                    print(f"{RED}❌ Invalid choice! Please try again.{RESET}\n")

if __name__ == "__main__":
    try:
        main_menu()
    except KeyboardInterrupt:
        print("GOOD BYE")
        