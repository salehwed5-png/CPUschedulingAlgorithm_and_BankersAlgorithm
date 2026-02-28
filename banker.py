import sys

# --------------------- Process Class (CPU Scheduling) ---------------------
class Process:
    def __init__(self, pid, arrival, burst, priority=0):
        self.pid = pid
        self.arrival = arrival
        self.burst = burst
        self.priority = priority
        
        self.remaining = burst
        self.completion_time = 0
        self.waiting = 0  # Custom WT
        self.turnaround = 0
        self.start_times = []



def calculate_custom_metrics(processes):
    total_custom_wt = 0
    total_tat = 0
    total_std_wt = 0
    n = len(processes)

    for p in processes:
        p.turnaround = p.completion_time - p.arrival
        total_tat += p.turnaround
        
        std_wt = p.turnaround - p.burst
        total_std_wt += std_wt
        
        sum_start_times = sum(p.start_times)
        repetitions = len(p.start_times)
        
        R_sub = repetitions if repetitions > 1 else 0
        p.waiting = sum_start_times - p.arrival - R_sub
        total_custom_wt += p.waiting

    return (total_custom_wt / n,
            total_tat / n,
            total_std_wt / n)



def print_results(processes, gantt=None):
    avg_custom_wt, avg_tat, avg_std_wt = calculate_custom_metrics(processes)

    print("\n" + "=" * 100)
    print("--- SCHEDULING RESULTS: CUSTOM vs. STANDARD ---")
    print(f"{'PID':<5} {'Burst':<8} {'TAT':<10} {'Custom WT':<12} "
          f"{'Standard WT':<12} {'Completion':<10} {'Start Times Sum':<16} {'Reps':<5}")
    print("-" * 100)

    for p in processes:
        std_wt = p.turnaround - p.burst
        sum_start = sum(p.start_times)
        reps = len(p.start_times)

        print(f"{p.pid:<5} {p.burst:<8} {p.turnaround:<10.2f} {p.waiting:<12.2f} "
              f"{std_wt:<12.2f} {p.completion_time:<10} {sum_start:<16} {reps:<5}")

    print("-" * 100)
    print(f"Average Turnaround Time: {avg_tat:.2f} ms")
    print(f"Average Custom Waiting Time (Professor's Rule): {avg_custom_wt:.2f} ms")
    print(f"Average Standard Waiting Time (TAT - Burst): {avg_std_wt:.2f} ms")
    print("=" * 100)

    if gantt:
        print("\nGantt Chart:")
        gantt_str = "|"
        time_points = "0"
        last = None

        for name in gantt:
            if name != last:
                gantt_str += f" {name} |"
                last = name

        current_time = 0
        last = None
        for i, name in enumerate(gantt):
            current_time += 1
            if i == len(gantt) - 1 or gantt[i + 1] != name:
                time_points += " " * (len(name) + 2) + str(current_time)

        print(gantt_str)
        print(time_points)
        print("\n")



def sjf_preemptive(processes): 
    print("SJF Preemptive executed (placeholder).")
    print_results(processes, ["P1", "P2", "P1", "P3"])

def priority_preemptive(processes):
    print("Priority Preemptive executed (placeholder).")
    print_results(processes, ["P2", "P5", "P1", "P3", "P4"])

def round_robin(processes, quantum):
    print(f"Round Robin (Q={quantum}) executed (placeholder).")
    print_results(processes, ["P1", "P2", "P3", "P1"])

def fcfs(processes):
    print("FCFS executed (placeholder).")
    print_results(processes, ["P1", "P2", "P3"])

def sjf_non_preemptive(processes):
    print("SJF Non-Preemptive executed (placeholder).")
    print_results(processes, ["P4", "P2", "P3", "P1"])

def priority_non_preemptive(processes):
    print("Priority Non-Preemptive executed (placeholder).")
    print_results(processes, ["P2", "P5", "P1", "P3", "P4"])



def bankers_algorithm():

    print("\n================ BANKER'S ALGORITHM ================\n")

   
    try:
        n = int(input("Enter number of processes (n): "))
        m = int(input("Enter number of resource types (m): "))

        print("\nEnter ALLOCATION matrix (n rows, each row has m integers separated by spaces).")
        allocation = []
        for i in range(n):
            row = list(map(int, input(f"P{i} allocation: ").split()))
            if len(row) != m:
                raise ValueError("Row must contain exactly m integers.")
            allocation.append(row)

        print("\nEnter MAXIMUM DEMAND matrix (n rows, each row has m integers separated by spaces).")
        maximum = []
        for i in range(n):
            row = list(map(int, input(f"P{i} max demand: ").split()))
            if len(row) != m:
                raise ValueError("Row must contain exactly m integers.")
            maximum.append(row)

        print("\nEnter AVAILABLE vector (m integers separated by spaces).")
        available = list(map(int, input("Available: ").split()))
        if len(available) != m:
            raise ValueError("Available must contain exactly m integers.")

    except ValueError as e:
        print("\nINPUT ERROR:", e)
        return

   
    need = [[maximum[i][j] - allocation[i][j] for j in range(m)] for i in range(n)]

    print("\nNeed matrix (Max - Allocation):")
    for i in range(n):
        print(f"P{i}: {need[i]}")

   
    work = available.copy()
    finish = [False] * n
    safe_sequence = []

    while len(safe_sequence) < n:
        progress = False

        for i in range(n):
            if not finish[i] and all(need[i][j] <= work[j] for j in range(m)):
                
                for j in range(m):
                    work[j] += allocation[i][j]

                finish[i] = True
                safe_sequence.append(f"P{i}")
                progress = True

        if not progress:
            break

   
    print("\n=====================================================")
    if len(safe_sequence) == n:
        print("System is SAFE.")
        print("Safe Sequence: " + " -> ".join(safe_sequence))
    else:
        print("System is UNSAFE.")
        unfinished = [f"P{i}" for i in range(n) if not finish[i]]
        print("Processes that could not be safely scheduled:", ", ".join(unfinished))
    print("=====================================================\n")



def cpu_scheduling():
    print("\n--- CPU Scheduling Simulation Menu ---")
    choice = input("Select an algorithm (5 for Priority Preemptive): ")
    if choice == "5": 
        processes = [
            Process("P1", 0, 10, 3),
            Process("P2", 1, 1, 1),
            Process("P3", 2, 2, 4),
            Process("P4", 2, 1, 5),
            Process("P5", 3, 5, 2),
        ]
        priority_preemptive(processes)
    else:
        print("Continuing with placeholder algorithms...")


def main():
    print("==========================================")
    print("   OS Project: Scheduling & Banker’s Algo")
    print("==========================================")
    while True:
        print("\nMain Menu:")
        #print("1) CPU Scheduling Simulation")
        print("2) Banker's Algorithm Simulation")
        print("0) Exit")
        choice = input("Select [0 or 2]: ")
        
        if choice == "1":
            cpu_scheduling()
        elif choice == "2":
            bankers_algorithm()
        elif choice == "0":
            print("Goodbye!")
            sys.exit()
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
