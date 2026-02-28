import sys

# --------------------- Process Class ---------------------
class Process:
    def __init__(self, pid, arrival, burst, priority=0):
        self.pid = pid
        self.arrival = arrival
        self.burst = burst
        self.priority = priority
        
        self.remaining = burst
        self.completion_time = 0
        self.waiting = 0 # Used for Custom WT
        self.turnaround = 0
        self.start_times = []


def calculate_custom_metrics(processes):
    """
    Calculates Custom WT, Standard TAT, and Standard WT.
    Returns: avg_custom_wt, avg_tat, avg_std_wt
    """
    total_custom_wt = 0
    total_tat = 0
    total_std_wt = 0
    n = len(processes)

    for p in processes:
        
        # 1. Standard TAT Calculation
        p.turnaround = p.completion_time - p.arrival
        total_tat += p.turnaround
        
        # 2. Standard WT Calculation (WT = TAT - Burst)
        std_wt = p.turnaround - p.burst
        total_std_wt += std_wt
        
        # 3. Custom WT Calculation (Professor's Rule)
        sum_start_times = sum(p.start_times)
        repetitions = len(p.start_times)
        
        R_sub = repetitions 
        if repetitions == 1:
            R_sub = 0
            
        p.waiting = sum_start_times - p.arrival - R_sub
        total_custom_wt += p.waiting

    avg_custom_wt = total_custom_wt / n
    avg_tat = total_tat / n
    avg_std_wt = total_std_wt / n
    
    return avg_custom_wt, avg_tat, avg_std_wt


def print_results(processes, gantt=None):
    
    # Calculate all three averages
    avg_custom_wt, avg_tat, avg_std_wt = calculate_custom_metrics(processes)

    
    print("\n" + "="*100)
    print("--- SCHEDULING RESULTS: CUSTOM vs. STANDARD ---")
    print(f"{'PID':<5} {'Burst':<8} {'TAT':<10} {'Custom WT':<12} {'Standard WT':<12} {'Completion':<10} {'Start Times Sum':<16} {'Reps':<5}")
    print("-" * 100)
    
    for p in processes:
        # Recalculate individual WT values for table display
        std_wt = p.turnaround - p.burst
        sum_start = sum(p.start_times)
        repetitions = len(p.start_times)
        custom_wt = p.waiting # p.waiting already holds the custom WT from the calculation function
        
        print(f"{p.pid:<5} {p.burst:<8} {p.turnaround:<10.2f} {custom_wt:<12.2f} {std_wt:<12.2f} {p.completion_time:<10} {sum_start:<16} {repetitions:<5}")
        
    print("-" * 100)
    print(f"Average Turnaround Time: {avg_tat:.2f} ms")
    print(f"Average Custom Waiting Time (Professor's Rule): {avg_custom_wt:.2f} ms")
    print(f"Average Standard Waiting Time (TAT - Burst): {avg_std_wt:.2f} ms")
    print("="*100)

   
    if gantt:
        print("\nGantt Chart:")
        gantt_str = "|"
        time_points_str = "0"
        
        last = None
        for name in gantt:
            if name != last:
                gantt_str += f" {name} |"
                last = name
        
        current_time = 0
        last = None
        for i, name in enumerate(gantt):
            current_time += 1
            if i == len(gantt)-1 or gantt[i+1] != name:
                time_points_str += " " * (len(name) + 2) + str(current_time)
                last = name
                
        print(gantt_str)
        print(time_points_str)
        print("\n")



def sjf_preemptive(processes):
    n = len(processes)
    current_time = 0
    completed = 0
    gantt = []
    
    for p in processes: p.remaining = p.burst
        
    while completed < n:
        ready_queue = [p for p in processes if p.arrival <= current_time and p.remaining > 0]
        
        if not ready_queue:
            gantt.append("IDLE"); current_time += 1; continue
            
        ready_queue.sort(key=lambda x: (x.remaining, x.arrival))
        current_p = ready_queue[0]
        
        if not gantt or gantt[-1] != current_p.pid:
            current_p.start_times.append(current_time)
        
        gantt.append(current_p.pid)
        current_p.remaining -= 1
        current_time += 1
        
        if current_p.remaining == 0:
            current_p.completion_time = current_time
            completed += 1
            
    print_results(processes, gantt)


def priority_preemptive(processes):
    n = len(processes)
    current_time = 0
    completed = 0
    gantt = []
    
    for p in processes: p.remaining = p.burst
        
    while completed < n:
        ready_queue = [p for p in processes if p.arrival <= current_time and p.remaining > 0]
        
        if not ready_queue:
            gantt.append("IDLE"); current_time += 1; continue
            
        ready_queue.sort(key=lambda x: (x.priority, x.arrival))
        current_p = ready_queue[0]
        
        if not gantt or gantt[-1] != current_p.pid:
            current_p.start_times.append(current_time)
        
        gantt.append(current_p.pid)
        current_p.remaining -= 1
        current_time += 1
        
        if current_p.remaining == 0:
            current_p.completion_time = current_time
            completed += 1
            
    print_results(processes, gantt)


def round_robin(processes, quantum):
    n = len(processes)
    processes.sort(key=lambda x: x.pid) 
    
    for p in processes: p.remaining = p.burst
        
    current_time = 0
    gantt = []
    queue = list(processes) 
    
    while queue:
        p = queue.pop(0)
        
        p.start_times.append(current_time)
        
        time_slice = min(quantum, p.remaining)
        
        for _ in range(time_slice):
            gantt.append(p.pid)
            current_time += 1
            
        p.remaining -= time_slice
        
        if p.remaining > 0:
            queue.append(p)
        else:
            p.completion_time = current_time
            
    print_results(processes, gantt)


def fcfs(processes):
    print("FCFS is non-preemptive. Outputting standard Gantt.")
    processes.sort(key=lambda x: x.arrival)
    current_time = 0
    gantt = []
    for p in processes:
        if current_time < p.arrival: current_time = p.arrival
        p.start_times.append(current_time)
        current_time += p.burst
        p.completion_time = current_time
    print_results(processes, gantt)
    
def sjf_non_preemptive(processes):
    print("SJF (Non-Preemptive) Scheduling.")
    
    n = len(processes)
    completed = 0
    current_time = 0
    gantt = []

    # Reset remaining burst times
    for p in processes:
        p.remaining = p.burst

    # Loop until all are completed
    while completed < n:
        # Get processes that have arrived and are not yet completed
        ready_queue = [p for p in processes if p.arrival <= current_time and p.remaining == p.burst]

        if not ready_queue:
            gantt.append("IDLE")
            current_time += 1
            continue

        # Select shortest burst
        current_p = min(ready_queue, key=lambda x: (x.burst, x.arrival))

        # Record start time
        current_p.start_times.append(current_time)

        # Execute fully (non-preemptive)
        for _ in range(current_p.burst):
            gantt.append(current_p.pid)
            current_time += 1

        # Mark finished
        current_p.completion_time = current_time
        current_p.remaining = 0
        completed += 1

    print_results(processes, gantt)

def priority_non_preemptive(processes):
    print("Priority (Non-Preemptive) Scheduling.")
    
    n = len(processes)
    completed = 0
    current_time = 0
    gantt = []

    # Reset remaining
    for p in processes:
        p.remaining = p.burst

    while completed < n:
        # ready processes that are not done
        ready_queue = [p for p in processes if p.arrival <= current_time and p.remaining == p.burst]

        if not ready_queue:
            gantt.append("IDLE")
            current_time += 1
            continue

        # Lowest priority number = highest priority
        current_p = min(ready_queue, key=lambda x: (x.priority, x.arrival))

        # Start time
        current_p.start_times.append(current_time)

        # Run full burst
        for _ in range(current_p.burst):
            gantt.append(current_p.pid)
            current_time += 1

        # Complete
        current_p.completion_time = current_time
        current_p.remaining = 0
        completed += 1

    print_results(processes, gantt)
    
def bankers_algorithm():
    print("Banker's Algorithm omitted.")


def cpu_scheduling():
    while True:
        print("\n*** CPU Scheduling Simulator: ***")
        print("1) FCFS")
        print("2) SJF (Non-Preemptive)")
        print("3) SJF (Preemptive / SRTF)")
        print("4) Priority (Non-Preemptive)")
        print("5) Priority (Preemptive)")
        print("6) Round Robin")
        print("0) Back to Main Menu")
        
        choice = input("Select [0-6]: ")
        if choice == "0": return
        
        processes = []
        print("\nData Source:")
        print("1) Default Sample Data")
        print("2) Enter Custom Data")
        d_choice = input("Choice: ")
        
        if d_choice == "1":
            processes = [
                Process("P1", 0, 10, 3),
                Process("P2", 1, 1, 1),
                Process("P3", 2, 2, 4),
                Process("P4", 2, 1, 5),
                Process("P5", 3, 5, 2)
            ]
        else:
            try:
                n = int(input("Enter number of processes: "))
                for i in range(n):
                    name = input(f"Enter name for process {i+1} (e.g., P{i+1}): ")
                    arr = int(input(f"Arrival Time for {name}: "))
                    bur = int(input(f"Burst Time for {name}: "))
                    prio = 0
                    if choice in ["4", "5"]:
                        prio = int(input(f"Priority for {name} "))
                    processes.append(Process(name, arr, bur, prio))
            except ValueError:
                print("Invalid number entered.")
                continue

        if choice == "1": fcfs(processes)
        elif choice == "2": sjf_non_preemptive(processes)
        elif choice == "3": sjf_preemptive(processes)
        elif choice == "4": priority_non_preemptive(processes)
        elif choice == "5": priority_preemptive(processes)
        elif choice == "6":
            try:
                q = int(input("Enter Time Quantum: "))
                round_robin(processes, q)
            except ValueError:
                print("Invalid Quantum.")
                
def main():
    while True:
        print("\n OS Project : Part 1  ")
        print("1) CPU Scheduling Simulation")
        print("0) Exit")
        choice = input("Select 0 or 1: ")
        if choice == "1": cpu_scheduling()
        #elif choice == "2": bankers_algorithm()
        elif choice == "0": sys.exit()

if __name__ == "__main__":
    main()