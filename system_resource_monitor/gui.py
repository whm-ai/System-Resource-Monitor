import threading
import tkinter as tk
from tkinter import ttk, messagebox
import customtkinter as ctk

import config
import monitor

ctk.set_appearance_mode("dark")


class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title(config.APP_TITLE)
        self.geometry(config.WINDOW_SIZE)
        self.minsize(900, 650)
        self.configure(fg_color=config.BG)

        self.history = []
        self.processes = []
        self.tick = 0
        self.fetching = False
        self.new_data = None
        self.sort_col = "cpu"
        self.sort_reverse = True

        self.build_header()
        self.build_cards()
        self.build_graph()
        self.build_table()

        monitor.get_cpu()
        self.update_data()

    # header
    def build_header(self):
        title = ctk.CTkLabel(self, text="System Resource Monitor",
                             font=(config.FONT, 24, "bold"),
                             text_color=config.TEXT)
        title.pack(anchor="w", padx=20, pady=(15, 0))

        sub = ctk.CTkLabel(self, text="Live CPU, RAM, Disk and Processes",
                           font=(config.FONT, 12), text_color=config.MUTED)
        sub.pack(anchor="w", padx=20, pady=(0, 10))

    # cards
    def build_cards(self):
        row = ctk.CTkFrame(self, fg_color="transparent")
        row.pack(fill="x", padx=15)
        row.columnconfigure((0, 1, 2), weight=1, uniform="card")

        self.cpu_card = self.make_card(row, "CPU", 0)
        self.ram_card = self.make_card(row, "RAM", 1)
        self.disk_card = self.make_card(row, "Disk", 2)

    def make_card(self, parent, name, col):
        frame = ctk.CTkFrame(parent, fg_color=config.CARD, corner_radius=12)
        frame.grid(row=0, column=col, padx=5, pady=5, sticky="nsew")

        ctk.CTkLabel(frame, text=name, font=(config.FONT, 13),
                     text_color=config.MUTED).pack(anchor="w", padx=15, pady=(12, 0))

        value = ctk.CTkLabel(frame, text="0%", font=(config.FONT, 32, "bold"),
                             text_color=config.TEXT)
        value.pack(anchor="w", padx=15)

        bar = ctk.CTkProgressBar(frame, height=8, progress_color=config.GOOD,
                                 fg_color=config.GRID)
        bar.set(0)
        bar.pack(fill="x", padx=15, pady=6)

        info = ctk.CTkLabel(frame, text=" ", font=(config.FONT, 12),
                            text_color=config.MUTED)
        info.pack(anchor="w", padx=15, pady=(0, 12))

        return {"value": value, "bar": bar, "info": info}

    def get_color(self, percent):
        if percent >= config.DANGER_LEVEL:
            return config.DANGER
        if percent >= config.WARN_LEVEL:
            return config.WARN
        return config.GOOD
    
    def set_card(self, card, percent, info=" "):
        color = self.get_color(percent)
        text = f"{percent:.0f}%"

        if card["value"].cget("text") != text:
            card["value"].configure(text=text)
        if card.get("color") != color:
            card["value"].configure(text_color=color)
            card["bar"].configure(progress_color=color)
            card["color"] = color
        if card["info"].cget("text") != info:
            card["info"].configure(text=info)
        card["bar"].set(percent / 100)

    # graph
    def build_graph(self):
        box = ctk.CTkFrame(self, fg_color=config.CARD, corner_radius=12)
        box.pack(fill="x", padx=20, pady=5)

        ctk.CTkLabel(box, text="CPU Usage - last 60 seconds",
                     font=(config.FONT, 13), text_color=config.MUTED
                     ).pack(anchor="w", padx=15, pady=(10, 0))

        self.canvas = tk.Canvas(box, height=140, bg=config.CARD,
                                highlightthickness=0)
        self.canvas.pack(fill="x", padx=15, pady=10)
        self.canvas.bind("<Configure>", lambda e: self.draw_graph())

    def draw_graph(self):
        c = self.canvas
        c.delete("all")
        w = c.winfo_width()
        h = c.winfo_height()

        for level in (0, 25, 50, 75, 100):
            y = h - (level / 100 * (h - 10)) - 5
            c.create_line(0, y, w, y, fill=config.GRID)

        if len(self.history) < 2:
            return

        step = w / (config.HISTORY_SIZE - 1)
        points = []
        start = config.HISTORY_SIZE - len(self.history)
        for i, value in enumerate(self.history):
            x = (start + i) * step
            y = h - (value / 100 * (h - 10)) - 5
            points.extend([x, y])

        c.create_line(points, fill=config.ACCENT, width=2, smooth=True)

    # table
    def build_table(self):
        box = ctk.CTkFrame(self, fg_color=config.CARD, corner_radius=12)
        box.pack(fill="both", expand=True, padx=20, pady=(5, 15))

        top = ctk.CTkFrame(box, fg_color="transparent")
        top.pack(fill="x", padx=15, pady=10)

        ctk.CTkLabel(top, text="Processes", font=(config.FONT, 16, "bold"),
                     text_color=config.TEXT).pack(side="left")

        self.kill_btn = ctk.CTkButton(top, text="Kill", width=80,
                                      fg_color=config.DANGER,
                                      hover_color="#b91c1c",
                                      command=self.kill_selected)
        self.kill_btn.pack(side="right")

        self.search_var = tk.StringVar()
        self.search_var.trace_add("write", lambda *a: self.fill_table())
        search = ctk.CTkEntry(top, textvariable=self.search_var, width=200,
                              placeholder_text="Search name or PID...")
        search.pack(side="right", padx=10)

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview", background=config.BG,
                        fieldbackground=config.BG, foreground=config.TEXT,
                        rowheight=26, borderwidth=0, font=(config.FONT, 10))
        style.configure("Treeview.Heading", background=config.GRID,
                        foreground=config.TEXT, relief="flat",
                        font=(config.FONT, 10, "bold"))
        style.map("Treeview", background=[("selected", "#164e63")],
                  foreground=[("selected", "#ffffff")])
        style.map("Treeview.Heading", background=[("active", "#333a47")])

        wrap = ctk.CTkFrame(box, fg_color="transparent")
        wrap.pack(fill="both", expand=True, padx=15, pady=(0, 15))

        columns = ("pid", "name", "cpu", "ram", "status")
        self.tree = ttk.Treeview(wrap, columns=columns, show="headings",
                                 selectmode="browse")

        titles = {"pid": "PID", "name": "Name", "cpu": "CPU %",
                  "ram": "RAM (MB)", "status": "Status"}
        widths = {"pid": 80, "name": 330, "cpu": 100, "ram": 120, "status": 120}

        for col in columns:
            self.tree.heading(col, text=titles[col],
                              command=lambda c=col: self.sort_by(c))
            anchor = "w" if col in ("name", "status") else "e"
            self.tree.column(col, width=widths[col], anchor=anchor)

        scroll = ctk.CTkScrollbar(wrap, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scroll.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")

    def sort_by(self, col):
        if self.sort_col == col:
            self.sort_reverse = not self.sort_reverse
        else:
            self.sort_col = col
            self.sort_reverse = col in ("cpu", "ram")
        self.fill_table()

    def fill_table(self):
        selected = self.tree.selection()
        selected_pid = selected[0] if selected else None

        text = self.search_var.get().lower().strip()
        rows = [p for p in self.processes
                if text in p["name"].lower() or text in str(p["pid"])]

        key = self.sort_col
        if key == "name":
            rows.sort(key=lambda p: p["name"].lower(), reverse=self.sort_reverse)
        else:
            rows.sort(key=lambda p: p[key], reverse=self.sort_reverse)

        self.tree.delete(*self.tree.get_children())
        for p in rows[:config.MAX_ROWS]:
            self.tree.insert("", "end", iid=str(p["pid"]),
                             values=(p["pid"], p["name"], f"{p['cpu']:.1f}",
                                     f"{p['ram']:.1f}", p["status"]))

        if selected_pid and self.tree.exists(selected_pid):
            self.tree.selection_set(selected_pid)

    # kill
    def kill_selected(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showinfo("Kill", "Select a process first.")
            return

        pid = int(selected[0])
        name = self.tree.item(selected[0], "values")[1]

        if monitor.is_protected(pid, name):
            messagebox.showwarning("Protected", f"{name} cannot be terminated.")
            return

        if not messagebox.askyesno("Confirm", f"Terminate {name} (PID {pid})?"):
            return

        ok, msg = monitor.kill_process(pid)
        if ok:
            messagebox.showinfo("Kill", msg)
        else:
            messagebox.showerror("Kill", msg)

        self.processes = monitor.get_processes()
        self.fill_table()

    def fetch_processes(self):
        self.new_data = monitor.get_processes()
        self.fetching = False

    # main loop
    def update_data(self):
        cpu = monitor.get_cpu()
        ram, ram_used, ram_total = monitor.get_ram()
        disk, disk_used, disk_total = monitor.get_disk()

        self.set_card(self.cpu_card, cpu, f"{monitor.CORES} logical cores")
        self.set_card(self.ram_card, ram, f"{ram_used:.1f} / {ram_total:.1f} GB")
        self.set_card(self.disk_card, disk, f"{disk_used:.0f} / {disk_total:.0f} GB")

        self.history.append(cpu)
        if len(self.history) > config.HISTORY_SIZE:
            self.history.pop(0)
        self.draw_graph()

        if self.new_data is not None:
            self.processes = self.new_data
            self.new_data = None
            self.fill_table()

        if self.tick % config.PROCESS_EVERY == 0 and not self.fetching:
            self.fetching = True
            threading.Thread(target=self.fetch_processes, daemon=True).start()
        self.tick += 1

        self.after(config.UPDATE_MS, self.update_data)
