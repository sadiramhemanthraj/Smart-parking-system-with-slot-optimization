import tkinter as tk
from tkinter import messagebox
import heapq

class SmartParking:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart Parking System")
        self.root.geometry("800x600")

        self.rows = 6
        self.cols = 6

        # False = free, True = occupied
        self.grid = [[False]*self.cols for _ in range(self.rows)]

        # Min Heap for nearest slots
        self.available_slots = []
        for i in range(self.rows):
            for j in range(self.cols):
                heapq.heappush(self.available_slots, (i+j, i, j))

        # Vehicle -> Slot
        self.vehicle_to_slot = {}

        # Slot -> Vehicle
        self.slot_to_vehicle = {}

        # ===== UI =====
        title = tk.Label(root,
                         text="SMART PARKING SYSTEM",
                         font=("Arial", 20, "bold"))
        title.pack(pady=10)

        tk.Label(root, text="Vehicle Number",
                 font=("Arial", 12)).pack()

        self.vehicle_entry = tk.Entry(root, width=20, font=("Arial", 14))
        self.vehicle_entry.pack(pady=10)

        button_frame = tk.Frame(root)
        button_frame.pack()

        tk.Button(button_frame,
                  text="Park Vehicle",
                  bg="lightgreen",
                  width=15,
                  command=self.park_vehicle).grid(row=0, column=0, padx=10)

        tk.Button(button_frame,
                  text="Exit Vehicle",
                  bg="tomato",
                  width=15,
                  command=self.remove_vehicle).grid(row=0, column=1)

        self.grid_frame = tk.Frame(root)
        self.grid_frame.pack(pady=30)

        self.buttons = []

        for i in range(self.rows):
            row_buttons = []
            for j in range(self.cols):
                btn = tk.Button(self.grid_frame,
                                width=15,
                                height=5,
                                bg="green",
                                text=f"{i},{j}",
                                font=("Arial", 10, "bold"))
                btn.grid(row=i, column=j, padx=5, pady=5)
                row_buttons.append(btn)
            self.buttons.append(row_buttons)

    def update_grid(self):
        for i in range(self.rows):
            for j in range(self.cols):

                if self.grid[i][j]:
                    vehicle = self.slot_to_vehicle[(i, j)]

                    self.buttons[i][j].config(
                        bg="red",
                        fg="white",
                        text=vehicle
                    )

                else:
                    self.buttons[i][j].config(
                        bg="green",
                        fg="black",
                        text=f"{i},{j}"
                    )

    def park_vehicle(self):

        vehicle = self.vehicle_entry.get().strip()

        if vehicle == "":
            messagebox.showwarning("Warning", "Enter vehicle number")
            return

        if vehicle in self.vehicle_to_slot:
            messagebox.showinfo("Info", "Vehicle already parked")
            return

        if len(self.available_slots) == 0:
            messagebox.showerror("Error", "Parking Full")
            return

        distance, i, j = heapq.heappop(self.available_slots)

        self.grid[i][j] = True

        self.vehicle_to_slot[vehicle] = (i, j)
        self.slot_to_vehicle[(i, j)] = vehicle

        self.update_grid()

        messagebox.showinfo(
            "Success",
            f"{vehicle} parked at slot ({i},{j})"
        )

        self.vehicle_entry.delete(0, tk.END)

    def remove_vehicle(self):

        vehicle = self.vehicle_entry.get().strip()

        if vehicle not in self.vehicle_to_slot:
            messagebox.showerror("Error", "Vehicle not found")
            return

        i, j = self.vehicle_to_slot[vehicle]

        self.grid[i][j] = False

        heapq.heappush(self.available_slots, (i+j, i, j))

        del self.vehicle_to_slot[vehicle]
        del self.slot_to_vehicle[(i, j)]

        self.update_grid()

        messagebox.showinfo(
            "Success",
            f"{vehicle} exited from slot ({i},{j})"
        )

        self.vehicle_entry.delete(0, tk.END)


root = tk.Tk()
app = SmartParking(root)
root.mainloop()