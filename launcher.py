
import customtkinter as ctk
import threading
import queue
import subprocess
import psutil
import socket
import os
import time
import traceback
from pathlib import Path
from tkinter import messagebox

# ==================================================
# MARTIN COMMAND CENTER
# ==================================================

BASE_DIR = Path(__file__).resolve().parent

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

BG = "#080D16"
SIDEBAR = "#0D1522"
CARD = "#101C2B"
ACCENT = "#19CFFF"
GREEN = "#24D98A"
RED = "#FF5555"
YELLOW = "#F0B84B"
MUTED = "#8296AF"


class MartinLauncher(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("MARTIN | Command Center")
        self.geometry("1250x800")
        self.minsize(1000, 680)
        self.configure(fg_color=BG)

        self.brain = None
        self.brain_state = "offline"

        self.event_queue = queue.Queue()

        self.busy = False
        self.closing = False
        self.initialization_started = False

        self.pages = {}
        self.nav_buttons = {}

        self.create_sidebar()

        self.content = ctk.CTkFrame(
            self,
            fg_color=BG,
            corner_radius=0
        )

        self.content.pack(
            side="right",
            fill="both",
            expand=True,
            padx=25,
            pady=22
        )

        self.create_dashboard()
        self.create_chat_page()
        self.create_monitor_page()
        self.create_settings_page()

        self.show_page("Dashboard")

        self.protocol(
            "WM_DELETE_WINDOW",
            self.close_application
        )

        self.update_system_stats()
        self.poll_events()

    # ==================================================
    # SIDEBAR
    # ==================================================

    def create_sidebar(self):

        self.sidebar = ctk.CTkFrame(
            self,
            width=220,
            corner_radius=0,
            fg_color=SIDEBAR
        )

        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        ctk.CTkLabel(
            self.sidebar,
            text="M",
            font=("Arial", 58, "bold"),
            text_color=ACCENT
        ).pack(pady=(35, 0))

        ctk.CTkLabel(
            self.sidebar,
            text="M A R T I N",
            font=("Arial", 19, "bold"),
            text_color="white"
        ).pack(pady=(0, 4))

        ctk.CTkLabel(
            self.sidebar,
            text="COMMAND CENTER",
            font=("Arial", 9, "bold"),
            text_color=MUTED
        ).pack(pady=(0, 45))

        for name, symbol in [
            ("Dashboard", "◆"),
            ("AI Assistant", "▣"),
            ("System Monitor", "◉"),
            ("Settings", "⚙")
        ]:

            button = ctk.CTkButton(
                self.sidebar,
                text=f"{symbol}   {name}",
                height=45,
                anchor="w",
                corner_radius=9,
                fg_color="transparent",
                hover_color="#172A3D",
                text_color="#A4B4C9",
                font=("Arial", 12, "bold"),
                command=lambda p=name: self.show_page(p)
            )

            button.pack(fill="x", padx=15, pady=5)
            self.nav_buttons[name] = button

        ctk.CTkLabel(
            self.sidebar,
            text="MARTIN v0.3.0",
            font=("Arial", 10, "bold"),
            text_color=ACCENT
        ).pack(side="bottom", pady=(0, 25))

        ctk.CTkLabel(
            self.sidebar,
            text="LOCAL AI SYSTEM",
            font=("Arial", 9),
            text_color=MUTED
        ).pack(side="bottom", pady=(0, 8))

    # ==================================================
    # PAGE MANAGEMENT
    # ==================================================

    def create_page(self, name):

        page = ctk.CTkFrame(
            self.content,
            fg_color="transparent"
        )

        self.pages[name] = page
        return page

    def show_page(self, name):

        for page in self.pages.values():
            page.pack_forget()

        self.pages[name].pack(
            fill="both",
            expand=True
        )

        for page_name, button in self.nav_buttons.items():

            button.configure(
                fg_color="#142A3D"
                if page_name == name
                else "transparent",

                text_color=ACCENT
                if page_name == name
                else "#A4B4C9"
            )

        if name == "AI Assistant":
            self.chat_entry.focus_set()

    def page_header(self, parent, title, subtitle):

        ctk.CTkLabel(
            parent,
            text=title,
            font=("Arial", 25, "bold"),
            text_color="white"
        ).pack(anchor="w", pady=(5, 5))

        ctk.CTkLabel(
            parent,
            text=subtitle,
            font=("Arial", 11),
            text_color=MUTED
        ).pack(anchor="w", pady=(0, 22))

    def make_card(self, parent, title, subtitle=None):

        card = ctk.CTkFrame(
            parent,
            fg_color=CARD,
            corner_radius=14
        )

        ctk.CTkLabel(
            card,
            text=title,
            font=("Arial", 13, "bold"),
            text_color="white"
        ).pack(anchor="w", padx=18, pady=(16, 5))

        if subtitle:
            ctk.CTkLabel(
                card,
                text=subtitle,
                font=("Arial", 10),
                text_color=MUTED
            ).pack(anchor="w", padx=18, pady=(0, 14))

        return card

    # ==================================================
    # DASHBOARD
    # ==================================================

    def create_dashboard(self):

        page = self.create_page("Dashboard")

        self.page_header(
            page,
            "SYSTEM OVERVIEW",
            "Welcome to Martin Command Center"
        )

        core = ctk.CTkFrame(
            page,
            fg_color=CARD,
            corner_radius=18,
            border_width=1,
            border_color="#17405A",
            height=230
        )

        core.pack(fill="x", pady=(0, 25))
        core.pack_propagate(False)

        ctk.CTkLabel(
            core,
            text="M",
            font=("Arial", 65, "bold"),
            text_color=ACCENT
        ).pack(pady=(15, 0))

        ctk.CTkLabel(
            core,
            text="MARTIN AI CORE",
            font=("Arial", 19, "bold"),
            text_color="white"
        ).pack()

        self.status_label = ctk.CTkLabel(
            core,
            text="● SYSTEM STANDBY",
            font=("Arial", 11, "bold"),
            text_color=YELLOW
        )

        self.status_label.pack(pady=8)

        self.start_button = ctk.CTkButton(
            core,
            text="▶ INITIALIZE MARTIN",
            width=240,
            height=42,
            fg_color="#087FA8",
            hover_color="#099BCB",
            command=self.initialize_martin
        )

        self.start_button.pack()

        ctk.CTkLabel(
            page,
            text="CONNECTED SERVICES",
            font=("Arial", 13, "bold"),
            text_color=MUTED
        ).pack(anchor="w", pady=(0, 12))

        services = ctk.CTkFrame(
            page,
            fg_color="transparent"
        )

        services.pack(fill="x", pady=(0, 25))

        self.ollama_status = self.service_card(
            services, "OLLAMA"
        )

        self.database_status = self.service_card(
            services, "MYSQL DATABASE"
        )

        performance = self.make_card(
            page,
            "SYSTEM PERFORMANCE"
        )

        performance.pack(fill="x")

        self.dashboard_cpu = ctk.CTkLabel(
            performance,
            text="CPU: Checking...",
            text_color=ACCENT
        )
        self.dashboard_cpu.pack(
            anchor="w", padx=18, pady=8
        )

        self.dashboard_ram = ctk.CTkLabel(
            performance,
            text="RAM: Checking...",
            text_color=ACCENT
        )
        self.dashboard_ram.pack(
            anchor="w", padx=18, pady=8
        )

        self.dashboard_gpu = ctk.CTkLabel(
            performance,
            text="GPU: Checking...",
            text_color=ACCENT
        )
        self.dashboard_gpu.pack(
            anchor="w", padx=18, pady=8
        )

    def service_card(self, parent, title):

        card = self.make_card(parent, title)

        card.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(0, 10)
        )

        label = ctk.CTkLabel(
            card,
            text="● CHECKING",
            font=("Arial", 11, "bold"),
            text_color=YELLOW
        )

        label.pack(anchor="w", padx=18, pady=(0, 15))

        return label

    # ==================================================
    # CHAT PAGE
    # ==================================================

    def create_chat_page(self):

        page = self.create_page("AI Assistant")

        self.page_header(
            page,
            "MARTIN AI",
            "Your personal intelligent assistant"
        )

        status = ctk.CTkFrame(
            page,
            fg_color=CARD,
            corner_radius=10,
            height=48
        )

        status.pack(fill="x", pady=(0, 12))
        status.pack_propagate(False)

        ctk.CTkLabel(
            status,
            text="● QWEN3 8B | LOCAL AI",
            font=("Arial", 11, "bold"),
            text_color=ACCENT
        ).pack(side="left", padx=15)

        self.chat_status = ctk.CTkLabel(
            status,
            text="OFFLINE",
            font=("Arial", 10, "bold"),
            text_color=YELLOW
        )

        self.chat_status.pack(side="right", padx=15)

        self.chat_history = ctk.CTkScrollableFrame(
            page,
            fg_color="#0B1420",
            corner_radius=14
        )

        self.chat_history.pack(
            fill="both",
            expand=True,
            pady=(0, 12)
        )

        self.add_message(
            "Martin",
            "Hello! I'm Martin, your personal AI assistant. How can I help you?"
        )

        self.thinking_label = ctk.CTkLabel(
            page,
            text="",
            text_color=ACCENT
        )

        self.thinking_label.pack(anchor="w")

        input_frame = ctk.CTkFrame(
            page,
            fg_color=CARD,
            corner_radius=12
        )

        input_frame.pack(fill="x")

        self.chat_entry = ctk.CTkEntry(
            input_frame,
            height=48,
            corner_radius=10,
            border_width=0,
            fg_color="#172638",
            text_color="white",
            placeholder_text="Message Martin...",
            font=("Arial", 13)
        )

        self.chat_entry.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(10, 5),
            pady=10
        )

        self.chat_entry.bind(
            "<Return>",
            self.send_message
        )

        self.send_button = ctk.CTkButton(
            input_frame,
            text="SEND  ➤",
            width=100,
            height=43,
            fg_color="#087FA8",
            hover_color="#099BCB",
            command=self.send_message
        )

        self.send_button.pack(
            side="right",
            padx=10,
            pady=10
        )

        ctk.CTkButton(
            page,
            text="CLEAR CHAT DISPLAY",
            width=150,
            height=28,
            fg_color="transparent",
            hover_color="#172A3D",
            text_color=MUTED,
            command=self.clear_chat
        ).pack(anchor="e", pady=5)

    def add_message(self, sender, message):

        is_user = sender == "You"

        container = ctk.CTkFrame(
            self.chat_history,
            fg_color="transparent"
        )

        container.pack(
            fill="x",
            padx=12,
            pady=7
        )

        bubble = ctk.CTkFrame(
            container,
            fg_color="#123B52" if is_user else "#142436",
            corner_radius=12
        )

        bubble.pack(
            anchor="e" if is_user else "w",
            padx=(65, 0) if is_user else (0, 65)
        )

        ctk.CTkLabel(
            bubble,
            text=sender,
            font=("Arial", 10, "bold"),
            text_color=ACCENT if is_user else GREEN
        ).pack(anchor="w", padx=14, pady=(9, 2))

        ctk.CTkLabel(
            bubble,
            text=str(message),
            font=("Arial", 12),
            text_color="#E0EAF5",
            justify="left",
            wraplength=680
        ).pack(
            anchor="w",
            padx=14,
            pady=(2, 10)
        )

        self.after(50, self.scroll_chat_bottom)

    def scroll_chat_bottom(self):

        try:
            self.chat_history._parent_canvas.yview_moveto(1.0)
        except Exception:
            pass

    def clear_chat(self):

        if self.busy:
            return

        for widget in self.chat_history.winfo_children():
            widget.destroy()

        self.add_message(
            "Martin",
            "Chat display cleared. Saved memories remain intact."
        )

    # ==================================================
    # BACKEND INITIALIZATION
    # ==================================================

    def initialize_martin(self):

        if self.brain_state == "ready":
            self.show_page("AI Assistant")
            return

        if self.brain_state == "initializing":
            return

        self.brain_state = "initializing"
        self.initialization_started = True

        self.start_button.configure(
            text="INITIALIZING...",
            state="disabled"
        )

        self.set_status("STARTING BACKEND", YELLOW)

        self.show_page("AI Assistant")

        self.chat_status.configure(
            text="STARTING BACKEND...",
            text_color=YELLOW
        )

        self.add_message(
            "System",
            "Initializing Martin. This may take a moment..."
        )

        threading.Thread(
            target=self.initialize_worker,
            daemon=True
        ).start()

    def initialize_worker(self):

        start = time.perf_counter()

        def report(stage):
            self.event_queue.put(("progress", stage))

        try:
            report("Importing memory system...")

            from src.memory.manager import MemoryManager

            report("Connecting to persistent memory...")

            memory = MemoryManager()

            report("Importing AI brain...")

            from src.brain.brain import Brain

            report("Initializing AI components...")

            brain = Brain(memory)

            elapsed = time.perf_counter() - start

            self.event_queue.put(
                ("initialized", (brain, elapsed))
            )

        except Exception:
            self.event_queue.put(
                ("initialization_error", traceback.format_exc())
            )

    # ==================================================
    # CHAT REQUESTS
    # ==================================================

    def send_message(self, event=None):

        if self.busy:
            return "break"

        message = self.chat_entry.get().strip()

        if not message:
            return "break"

        if self.brain_state != "ready":
            self.add_message(
                "System",
                "Martin is still initializing. Please wait."
            )

            if self.brain_state == "offline":
                self.initialize_martin()

            return "break"

        self.chat_entry.delete(0, "end")

        self.add_message("You", message)

        self.busy = True

        self.send_button.configure(
            state="disabled",
            text="WAIT..."
        )

        self.thinking_label.configure(
            text="Martin is thinking..."
        )

        threading.Thread(
            target=self.response_worker,
            args=(message,),
            daemon=True
        ).start()

        return "break"

    def response_worker(self, message):

        try:
            response = self.brain.think(message)

            self.event_queue.put(
                ("response", str(response))
            )

        except Exception:
            self.event_queue.put(
                ("response_error", traceback.format_exc())
            )

    # ==================================================
    # EVENT HANDLING
    # ==================================================

    def poll_events(self):

        if self.closing:
            return

        try:
            while True:

                event, data = self.event_queue.get_nowait()

                if event == "progress":

                    self.chat_status.configure(
                        text=str(data).upper(),
                        text_color=ACCENT
                    )

                    self.status_label.configure(
                        text=f"● {str(data).upper()}",
                        text_color=YELLOW
                    )

                elif event == "initialized":

                    self.brain, elapsed = data

                    self.brain_state = "ready"

                    self.set_status(
                        f"MARTIN ONLINE · {elapsed:.1f}s",
                        GREEN
                    )

                    self.chat_status.configure(
                        text="● ONLINE",
                        text_color=GREEN
                    )

                    self.start_button.configure(
                        text="OPEN AI CHAT",
                        state="normal"
                    )

                    self.add_message(
                        "System",
                        f"Martin initialized successfully in {elapsed:.2f} seconds."
                    )

                elif event == "initialization_error":

                    self.brain_state = "error"

                    self.set_status(
                        "INITIALIZATION FAILED",
                        RED
                    )

                    self.chat_status.configure(
                        text="INITIALIZATION FAILED",
                        text_color=RED
                    )

                    self.start_button.configure(
                        text="RETRY INITIALIZATION",
                        state="normal"
                    )

                    self.add_message(
                        "System",
                        f"Initialization failed:\n{data}"
                    )

                elif event == "response":

                    self.add_message(
                        "Martin",
                        data
                    )

                    self.finish_response()

                elif event == "response_error":

                    self.add_message(
                        "System",
                        f"Response error:\n{data}"
                    )

                    self.finish_response()

        except queue.Empty:
            pass

        self.after(100, self.poll_events)

    def finish_response(self):

        self.busy = False

        self.send_button.configure(
            state="normal",
            text="SEND  ➤"
        )

        self.thinking_label.configure(text="")
        self.chat_entry.focus_set()

    def set_status(self, text, color):

        self.status_label.configure(
            text=f"● {text}",
            text_color=color
        )

    # ==================================================
    # SYSTEM MONITOR
    # ==================================================

    def create_monitor_page(self):

        page = self.create_page("System Monitor")

        self.page_header(
            page,
            "SYSTEM MONITOR",
            "Live hardware performance"
        )

        card = self.make_card(
            page,
            "HARDWARE PERFORMANCE"
        )

        card.pack(fill="x")

        self.cpu_label, self.cpu_bar = self.metric(
            card, "CPU USAGE"
        )

        self.ram_label, self.ram_bar = self.metric(
            card, "RAM USAGE"
        )

        self.gpu_label = ctk.CTkLabel(
            card,
            text="GPU: Checking...",
            text_color=ACCENT
        )

        self.gpu_label.pack(
            anchor="w",
            padx=18,
            pady=18
        )

        self.monitor_ollama = ctk.CTkLabel(
            page,
            text="OLLAMA: Checking...",
            text_color=YELLOW
        )

        self.monitor_ollama.pack(anchor="w", pady=12)

        self.monitor_mysql = ctk.CTkLabel(
            page,
            text="MYSQL: Checking...",
            text_color=YELLOW
        )

        self.monitor_mysql.pack(anchor="w", pady=12)

    def metric(self, parent, title):

        row = ctk.CTkFrame(
            parent,
            fg_color="transparent"
        )

        row.pack(fill="x", padx=18, pady=12)

        label = ctk.CTkLabel(
            row,
            text=title + ": 0%",
            text_color="#D4E0EF"
        )

        label.pack(anchor="w", pady=5)

        bar = ctk.CTkProgressBar(
            row,
            progress_color=ACCENT,
            fg_color="#243347"
        )

        bar.pack(fill="x")
        bar.set(0)

        return label, bar

    # ==================================================
    # SETTINGS
    # ==================================================

    def create_settings_page(self):

        page = self.create_page("Settings")

        self.page_header(
            page,
            "SETTINGS",
            "Martin Command Center configuration"
        )

        project = self.make_card(
            page,
            "PROJECT CONFIGURATION",
            "Local installation"
        )

        project.pack(fill="x", pady=(0, 18))

        ctk.CTkLabel(
            project,
            text=str(BASE_DIR),
            text_color="#C5D4E5",
            wraplength=650
        ).pack(anchor="w", padx=18, pady=12)

        ctk.CTkButton(
            project,
            text="OPEN PROJECT FOLDER",
            command=self.open_project
        ).pack(fill="x", padx=18, pady=(0, 18))

        about = self.make_card(
            page,
            "ABOUT MARTIN",
            "Personal AI Assistant"
        )

        about.pack(fill="x")

        ctk.CTkLabel(
            about,
            text=(
                "Version: 0.3.0\n"
                "Launcher: 1.3\n"
                "Creator: Anubhav\n"
                "Model: Qwen3 8B\n"
                "Inference: Ollama\n"
                "Memory: MySQL"
            ),
            text_color="#C5D4E5",
            justify="left"
        ).pack(anchor="w", padx=18, pady=15)

    def open_project(self):

        try:
            os.startfile(str(BASE_DIR))
        except Exception as error:
            messagebox.showerror("Error", str(error))

    # ==================================================
    # SERVICE CHECKS
    # ==================================================

    def check_port(self, port):

        try:
            connection = socket.create_connection(
                ("127.0.0.1", port),
                timeout=0.3
            )
            connection.close()
            return True
        except OSError:
            return False

    
    def get_gpu_usage(self):

        try:
            result = subprocess.run(
                [
                    "nvidia-smi",
                    "--query-gpu=utilization.gpu",
                    "--format=csv,noheader,nounits"
                ],
                capture_output=True,
                text=True,
                timeout=2,
                creationflags=subprocess.CREATE_NO_WINDOW
            )

            if result.returncode == 0:
                return result.stdout.strip().splitlines()[0] + "%"

        except Exception:
            pass

        return "Unavailable"


    # ==================================================
    # LIVE SYSTEM UPDATES
    # ==================================================

    def update_system_stats(self):

        if self.closing:
            return

        cpu = psutil.cpu_percent()
        ram = psutil.virtual_memory().percent
        gpu = self.get_gpu_usage()

        self.cpu_label.configure(
            text=f"CPU USAGE: {cpu:.1f}%"
        )

        self.cpu_bar.set(cpu / 100)

        self.ram_label.configure(
            text=f"RAM USAGE: {ram:.1f}%"
        )

        self.ram_bar.set(ram / 100)

        self.gpu_label.configure(
            text=f"GPU USAGE: {gpu}"
        )

        self.dashboard_cpu.configure(
            text=f"CPU USAGE: {cpu:.1f}%"
        )

        self.dashboard_ram.configure(
            text=f"RAM USAGE: {ram:.1f}%"
        )

        self.dashboard_gpu.configure(
            text=f"GPU USAGE: {gpu}"
        )

        ollama = self.check_port(11434)
        mysql = self.check_port(3306)

        self.ollama_status.configure(
            text="● ONLINE" if ollama else "● OFFLINE",
            text_color=GREEN if ollama else RED
        )

        self.database_status.configure(
            text="● ONLINE" if mysql else "● OFFLINE",
            text_color=GREEN if mysql else RED
        )

        self.monitor_ollama.configure(
            text="OLLAMA: ONLINE" if ollama else "OLLAMA: OFFLINE",
            text_color=GREEN if ollama else RED
        )

        self.monitor_mysql.configure(
            text="MYSQL: ONLINE" if mysql else "MYSQL: OFFLINE",
            text_color=GREEN if mysql else RED
        )

        self.after(2000, self.update_system_stats)

    # ==================================================
    # CLOSE APPLICATION
    # ==================================================

    def close_application(self):

        self.closing = True
        self.destroy()


# ==================================================
# START
# ==================================================

if __name__ == "__main__":

    app = MartinLauncher()
    app.mainloop()
