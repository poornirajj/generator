import time
from itertools import cycle

# Example background tasks
def task_a():
    print("Running Task A")

def task_b():
    print("Running Task B")

def task_c():
    print("Running Task C")

# Infinite Task Scheduler Generator
def infinite_task_scheduler(tasks):
    for task in cycle(tasks):
        start_time = time.time()
        task()  # Execute the task
        end_time = time.time()
        
        yield task.__name__, lambda: end_time - start_time

# List of background tasks
task_list = [task_a, task_b, task_c]

# Create the generator
scheduler = infinite_task_scheduler(task_list)


for i in range(10):
    task_name, get_exec_time = next(scheduler)
    print(f"[{i+1}] {task_name} completed")
    
    