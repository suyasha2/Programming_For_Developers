import tkinter as tk
from tkinter import messagebox, ttk
import threading
import requests
import time
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# 1. API CONFIGURATION
API_KEY = "5b3dab04ac5632b298cc439ce30d0c8c"  # open weather api key
CITIES = ["Kathmandu", "Pokhara", "Lalitpur", "Biratnagar", "Bharatpur"]

class WeatherApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Multi-threaded Weather Collector")
        self.root.geometry("600x750") 

        # 2. GUI DESIGN
        tk.Label(root, text="Nepal City Weather Monitor", font=("Arial", 16, "bold")).pack(pady=10)

        self.fetch_btn = tk.Button(root, text="Fetch Weather (Multi-threaded)", 
                                  command=self.start_threads, bg="blue", fg="white")
        self.fetch_btn.pack(pady=5)

        self.tree = ttk.Treeview(root, columns=("City", "Temp", "Desc"), show='headings', height=5)
        self.tree.heading("City", text="City Name")
        self.tree.heading("Temp", text="Temp (°C)")
        self.tree.heading("Desc", text="Condition")
        self.tree.pack(pady=20, padx=10)

        self.status_label = tk.Label(root, text="Status: Ready", fg="green")
        self.status_label.pack()

        # --- Graph Section ---
        self.fig, self.ax = plt.subplots(figsize=(5, 3), dpi=100)
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.root)
        self.canvas.get_tk_widget().pack(pady=10)
        self.update_graph(0, 0) 

    # 3. WORKER FUNCTION (API Fetching)
    def fetch_weather(self, city, update_ui=True):
        try:
            url = f"http://api.openweathermap.org/data/2.5/weather?q={city},NP&appid={API_KEY}&units=metric"
            response = requests.get(url, timeout=5)
            data = response.json()

            if response.status_code == 200:
                temp = data['main']['temp']
                desc = data['weather'][0]['description']
                # 4. SHARED DATA MANAGEMENT: Update GUI safely
                if update_ui:
                    self.root.after(0, self.update_table, city, temp, desc)
                return True
            return False
        except Exception as e:
            if update_ui:
                self.root.after(0, lambda: messagebox.showerror("Network Error", f"Failed to reach API for {city}"))
            return False

    def update_table(self, city, temp, desc):
        self.tree.insert("", tk.END, values=(city, f"{temp}°C", desc.capitalize()))

    def update_graph(self, seq_time, thread_time):
        self.ax.clear()
        labels = ['Sequential', 'Threaded']
        times = [seq_time, thread_time]
        colors = ['#FF6347', '#32CD32'] # Tomato and LimeGreen
        
        self.ax.bar(labels, times, color=colors)
        self.ax.set_ylabel('Time (seconds)')
        self.ax.set_title('Latency Comparison')
        self.canvas.draw()

    # 3. MULTI-THREADING IMPLEMENTATION
    def start_threads(self):
        self.tree.delete(*self.tree.get_children())
        self.status_label.config(text="Status: Calculating Comparison...", fg="orange")
        self.fetch_btn.config(state="disabled")

        def run_comparison():
            # --- Sequential Fetching (Timing only) ---
            start_seq = time.time()
            for city in CITIES:
                self.fetch_weather(city, update_ui=False)
            end_seq = time.time()
            seq_duration = end_seq - start_seq

            # --- Threaded Fetching (Updates UI) ---
            start_thread = time.time()
            threads = []
            for city in CITIES:
                t = threading.Thread(target=self.fetch_weather, args=(city, True))
                threads.append(t)
                t.start()

            for t in threads:
                t.join()
            
            end_thread = time.time()
            thread_duration = end_thread - start_thread

            # Update Graph and Status
            self.root.after(0, lambda: self.update_graph(seq_duration, thread_duration))
            self.root.after(0, lambda: self.status_label.config(text=f"Status: Done (Threaded is {seq_duration/thread_duration:.1f}x faster)", fg="green"))
            self.root.after(0, lambda: self.fetch_btn.config(state="normal"))

        threading.Thread(target=run_comparison).start()

if __name__ == "__main__":
    root = tk.Tk()
    app = WeatherApp(root)
    root.mainloop()