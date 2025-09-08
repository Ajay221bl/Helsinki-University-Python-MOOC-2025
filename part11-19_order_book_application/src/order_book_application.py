# Write your solution here
# If you use the classes made in the previous exercise, copy them here


# Write your solution here:


class Task:
    count = 0
    def __init__(self, description, programmer, workload):
        self.description = description
        self.programmer = programmer
        self.workload = workload
        self.finished = "NOT FINISHED"
        Task.count += 1
        self.id = Task.count
    
    def __str__(self):
        return(f"{self.id}: {self.description} ({self.workload} hours), programmer {self.programmer} {self.finished}")

    def mark_finished(self):
        self.finished = "FINISHED"

    def mark_unfinished(self):
        self.finished = "NOT FINISHED"

    def is_finished(self):
        if self.finished == "FINISHED":
            return True
        elif self.finished == "NOT FINISHED":
            return False
        

class OrderBook():
    def __init__(self):
        self.all_orders_list = []
        self.programmers_list = []

    def add_order(self, description, programmer, workload):
        task = Task(description, programmer, workload)
        self.all_orders_list.append(task)
        if programmer not in self.programmers_list:
            self.programmers_list.append(programmer)
    

    
    def programmers(self):
        return self.programmers_list
    
    def all_orders(self):
        return self.all_orders_list

    def mark_finished(self, id: int):
        task_found = False

        for task in self.all_orders_list:
            if task.id == id:
                task_found =True
                task.finished = "FINISHED"

        if not task_found:
            raise ValueError(f"Error: Task with id {id} not found.")
            
        
    def finished_orders(self):
        finished_orders = []
        for order in self.all_orders_list:
            if order.finished == "FINISHED":
    
                finished_orders.append(order)
        return finished_orders

    def unfinished_orders(self):
        unfinished_orders = []
        for order in self.all_orders_list:
            if order.finished == "NOT FINISHED":
             
                unfinished_orders.append(order)
        return unfinished_orders
    
    def status_of_programmer(self, programmer: str):
        """this function should return a tuple.
            The tuple contains the following stats:
            1. The number of finished tasks by this programmer
            2. The number of unfinished tasks by this programmer
            3. The workload of finished tasks
            4. The workload of unfinished tasks """
        finished_tasks = 0
        unfinished_tasks = 0
        finished_workload = 0
        unfinished_workload = 0
        found_programmer = False
        for order in self.all_orders_list:
            if order.programmer == programmer:
                found_programmer =True
                if order.finished == "FINISHED":
                    finished_tasks += 1
                    finished_workload += order.workload
                elif order.finished == "NOT FINISHED":
                    unfinished_tasks += 1
                    unfinished_workload += order.workload
        if not found_programmer:
            raise ValueError(f"programmer {programmer} was not found")
        else:
            return (finished_tasks, unfinished_tasks, finished_workload, unfinished_workload)
        
def print_instructions():
    print("commands:")
    print("0 exit")
    print("1 add order")
    print("2 list finished tasks")
    print("3 list unfinished tasks")
    print("4 mark task as finished")
    print("5 programmers")
    print("6 status of programmer")

print_instructions()
def main():

    book= OrderBook()
    while True:
        print()
        command = int(input("command: "))
        if command == 0:
            break
        try:
            if command == 1:
                description = input("description: ")
                programmer_and_load = input("progammer and workload estimate: ")
                p_l = programmer_and_load.split(" ")
                
                programmer_name = p_l[0]
                workload = int(p_l[1])
            
                book.add_order(description, programmer_name, workload)
                print("added!")
        
            

        
            if command == 2:
                if book.finished_orders():
                    for order in book.finished_orders():
                        print(order)
                elif not book.finished_orders():
                    print("no finished tasks")
            
            if command == 3:
                if book.unfinished_orders():
                    for order in book.unfinished_orders():
                        print(order)
                elif not book.unfinished_orders():
                    print("no unfinished tasks")
            
            if command == 4:
                id_input = int(input("id: "))
                book.mark_finished(id_input)
                print("marked as finished")
            
            if command == 5:
                for programmer in book.programmers():
                    print(programmer)

            if command == 6:
                usr_input = input("programmer: ")
                info = list(book.status_of_programmer(usr_input))
                print(f"tasks: finished {info[0]} not finished {info[1]}, hours: done {info[2]} scheduled {info[3]}")
        except ValueError:
            print("erroneous input")
        
        except IndexError:
            print("erroneous input")




main()



