
import tkinter as tk
from tkinter import ttk, messagebox
import random


class Queue:
    def __init__(self):
        self.items = []

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        if not self.is_empty():
            return self.items.pop(0)
        return None

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)


class PrintTask:
    def __init__(self, task_id, pages, arrival_time):
        if pages <= 0:
            raise ValueError("Las páginas deben ser mayores a 0")

        self.task_id = task_id
        self.pages = pages
        self.arrival_time = arrival_time
        self.wait_time = 0


class Printer:
    def __init__(self, pages_per_minute):
        self.pages_per_minute = pages_per_minute
        self.current_task = None
        self.time_remaining = 0

    def tick(self):
        if self.current_task:
            self.time_remaining -= 1

            if self.time_remaining <= 0:
                self.current_task = None

    def busy(self):
        return self.current_task is not None

    def start_next(self, task):
        self.current_task = task
        self.time_remaining = task.pages * 60 // self.pages_per_minute


class Simulation:
    def __init__(self, total_time, ppm):
        self.total_time = total_time
        self.printer = Printer(ppm)
        self.queue = Queue()

        self.processed_tasks = 0
        self.wait_times = []
        self.max_queue_size = 0
        self.longest_wait_task = None
        self.longest_wait_time = 0

    def run(self):
        task_id = 1

        for current_second in range(self.total_time):

            if random.randint(1, 10) <= 3:
                pages = random.randint(1, 20)
                task = PrintTask(task_id, pages, current_second)
                self.queue.enqueue(task)
                task_id += 1

            if self.queue.size() > self.max_queue_size:
                self.max_queue_size = self.queue.size()

            if (not self.printer.busy()) and (not self.queue.is_empty()):
                next_task = self.queue.dequeue()

                wait = current_second - next_task.arrival_time
                next_task.wait_time = wait

                self.wait_times.append(wait)

                if wait > self.longest_wait_time:
                    self.longest_wait_time = wait
                    self.longest_wait_task = next_task.task_id

                self.printer.start_next(next_task)
                self.processed_tasks += 1

            self.printer.tick()

        average_wait = (
            sum(self.wait_times) / len(self.wait_times)
            if self.wait_times
            else 0
        )

        return {
            "processed_tasks": self.processed_tasks,
            "average_wait": round(average_wait, 2),
            "longest_wait_task": self.longest_wait_task,
            "longest_wait_time": self.longest_wait_time,
            "max_queue_size": self.max_queue_size
        }


class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Simulación Cola de Impresión")

        frame = ttk.Frame(root, padding=20)
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text="Tiempo de simulación (segundos):").grid(row=0, column=0, sticky="w")
        self.time_entry = ttk.Entry(frame)
        self.time_entry.insert(0, "300")
        self.time_entry.grid(row=0, column=1)

        ttk.Label(frame, text="Páginas por minuto:").grid(row=1, column=0, sticky="w")
        self.ppm_entry = ttk.Entry(frame)
        self.ppm_entry.insert(0, "10")
        self.ppm_entry.grid(row=1, column=1)

        run_button = ttk.Button(frame, text="Ejecutar Simulación", command=self.run_simulation)
        run_button.grid(row=2, column=0, columnspan=2, pady=10)

        self.result_text = tk.Text(frame, height=12, width=55)
        self.result_text.grid(row=3, column=0, columnspan=2)

    def run_simulation(self):
        try:
            total_time = int(self.time_entry.get())
            ppm = int(self.ppm_entry.get())

            if total_time <= 0 or ppm <= 0:
                raise ValueError

            sim = Simulation(total_time, ppm)
            result = sim.run()

            output = (
                f"Trabajos procesados: {result['processed_tasks']}\n"
                f"Tiempo promedio de espera: {result['average_wait']} segundos\n"
                f"Trabajo con mayor espera: {result['longest_wait_task']}\n"
                f"Mayor tiempo de espera: {result['longest_wait_time']} segundos\n"
                f"Tamaño máximo de la cola: {result['max_queue_size']}\n"
            )

            self.result_text.delete(1.0, tk.END)
            self.result_text.insert(tk.END, output)

        except ValueError:
            messagebox.showerror("Error", "Ingrese valores válidos mayores a 0")


if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()
