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
        

if __name__ == "__main__":
    orders = OrderBook()
    orders.add_order("program webstore", "Adele", 10)
    orders.add_order("program mobile app for workload accounting", "Adele", 25)
    orders.add_order("program app for practising mathematics", "Adele", 100)
    orders.add_order("program the next facebook", "Eric", 1000)

    t = OrderBook()
    print(t.programmers())