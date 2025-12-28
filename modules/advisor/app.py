import queue
import threading
import tkinter as tk
from tkinter import scrolledtext

from kernel import Kernel, capture_fullscreen_base64


class AdvisorApp:
    def __init__(self, root, args):
        self.root = root
        self.kernel = Kernel(
            base_url=args.base_url,
            model=args.model,
            system_prompt=args.system_prompt,
            max_history_chars=args.max_history_chars,
            max_history_messages=args.max_history_messages,
        )
        self.screen_prompt = args.screen_prompt
        self.temperature = args.temperature
        self.max_tokens = args.max_tokens
        self.timeout = args.timeout
        self.interval = args.interval
        self.auto_running = args.auto_start

        self.task_queue = queue.Queue()
        self.ui_queue = queue.Queue()
        self.stop_event = threading.Event()

        self._build_ui()
        self._start_worker()
        self._schedule_tick()
        self._process_ui_queue()

    def _build_ui(self):
        self.root.title("Screen Advisor")

        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_columnconfigure(0, weight=1)

        self.chat = scrolledtext.ScrolledText(
            self.root, wrap=tk.WORD, state="disabled"
        )
        self.chat.grid(row=0, column=0, columnspan=4, sticky="nsew", padx=8, pady=8)

        self.input_var = tk.StringVar()
        self.input_entry = tk.Entry(self.root, textvariable=self.input_var)
        self.input_entry.grid(row=1, column=0, sticky="ew", padx=8, pady=(0, 8))
        self.input_entry.bind("<Return>", self._on_enter)

        self.send_button = tk.Button(self.root, text="Send", command=self.send_message)
        self.send_button.grid(row=1, column=1, padx=(0, 8), pady=(0, 8))

        self.start_button = tk.Button(self.root, text="Start", command=self.start_auto)
        self.start_button.grid(row=1, column=2, padx=(0, 8), pady=(0, 8))

        self.stop_button = tk.Button(self.root, text="Stop", command=self.stop_auto)
        self.stop_button.grid(row=1, column=3, padx=(0, 8), pady=(0, 8))

        self.interval_var = tk.StringVar(value=str(self.interval))
        interval_label = tk.Label(self.root, text="Interval (s):")
        interval_label.grid(row=2, column=0, sticky="w", padx=8)
        interval_entry = tk.Entry(self.root, textvariable=self.interval_var, width=6)
        interval_entry.grid(row=2, column=0, sticky="e", padx=(120, 8))

        self.clear_button = tk.Button(self.root, text="Clear", command=self.clear_chat)
        self.clear_button.grid(row=2, column=1, padx=(0, 8))

        self.status_var = tk.StringVar(value="Idle")
        status_label = tk.Label(self.root, textvariable=self.status_var, anchor="w")
        status_label.grid(row=2, column=2, columnspan=2, sticky="w", padx=(0, 8))

        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

        if self.auto_running:
            self.status_var.set("Auto: on")
        else:
            self.status_var.set("Auto: off")

    def _start_worker(self):
        self.worker_thread = threading.Thread(target=self._worker_loop, daemon=True)
        self.worker_thread.start()

    def _schedule_tick(self):
        interval_ms = int(max(self._read_interval(), 0.5) * 1000)
        self.root.after(interval_ms, self._tick)

    def _tick(self):
        if self.auto_running and not self.stop_event.is_set():
            if self.task_queue.qsize() < 1:
                self.task_queue.put({"kind": "screen"})
        self._schedule_tick()

    def _process_ui_queue(self):
        try:
            while True:
                kind, payload = self.ui_queue.get_nowait()
                if kind == "assistant":
                    self.append_message("Advisor", payload)
                elif kind == "error":
                    self.append_message("Error", payload)
                elif kind == "status":
                    self.status_var.set(payload)
        except queue.Empty:
            pass
        self.root.after(100, self._process_ui_queue)

    def _worker_loop(self):
        while not self.stop_event.is_set():
            try:
                task = self.task_queue.get(timeout=0.1)
            except queue.Empty:
                continue

            if task.get("kind") == "stop":
                self.task_queue.task_done()
                break

            self.ui_queue.put(("status", "Working..."))
            try:
                if task["kind"] == "user":
                    response = self.kernel.ask_text(
                        task["text"],
                        temperature=self.temperature,
                        max_tokens=self.max_tokens,
                        timeout=self.timeout,
                    )
                else:
                    image_b64 = capture_fullscreen_base64()
                    response = self.kernel.ask_with_image(
                        self.screen_prompt,
                        image_b64,
                        temperature=self.temperature,
                        max_tokens=self.max_tokens,
                        timeout=self.timeout,
                        remember_prompt=False,
                    )
                self.ui_queue.put(("assistant", response))
            except Exception as exc:
                self.ui_queue.put(("error", str(exc)))
            finally:
                self.ui_queue.put(("status", self._auto_status_text()))
                self.task_queue.task_done()

    def _auto_status_text(self):
        return "Auto: on" if self.auto_running else "Auto: off"

    def _read_interval(self):
        try:
            return float(self.interval_var.get())
        except ValueError:
            return 5.0

    def append_message(self, sender, text):
        self.chat.configure(state="normal")
        self.chat.insert(tk.END, f"{sender}: {text}\n\n")
        self.chat.configure(state="disabled")
        self.chat.see(tk.END)

    def send_message(self):
        text = self.input_var.get().strip()
        if not text:
            return
        self.input_var.set("")
        self.append_message("You", text)
        self.task_queue.put({"kind": "user", "text": text})

    def start_auto(self):
        self.auto_running = True
        self.status_var.set(self._auto_status_text())

    def stop_auto(self):
        self.auto_running = False
        self.status_var.set(self._auto_status_text())

    def clear_chat(self):
        self.kernel.clear()
        self.chat.configure(state="normal")
        self.chat.delete("1.0", tk.END)
        self.chat.configure(state="disabled")

    def _on_enter(self, event):
        self.send_message()
        return "break"

    def on_close(self):
        self.stop_event.set()
        try:
            self.task_queue.put({"kind": "stop"})
        except Exception:
            pass
        self.root.destroy()


def run(args):
    root = tk.Tk()
    AdvisorApp(root, args)
    root.mainloop()
