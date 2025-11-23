class Task:
    def __init__(self, name, burst_time):
        self.name = name
        self.burst_time = burst_time
        self.start_time = None
        self.finish_time = None


def fcfs(tasks):
    print("FCFS Scheduling:")
    current_time = 0 
    
    for task in tasks:
       
        task.start_time = current_time
       
        current_time+= task.burst_time
      
        task.finish_time = current_time
        
        print(f"{task.name}: start at, {task.start_time} finish at {task.finish_time}")


tasks = [
    Task("Task1", burst_time=5),
    Task("Task2", burst_time=3),
    Task("Task3", burst_time=8),
]

fcfs(tasks)  