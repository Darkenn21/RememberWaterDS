"""Prosta aplikacja przypominająca o regularnym piciu wody."""

from __future__ import annotations

import tkinter as tk
from tkinter import messagebox, ttk


DEFAULT_INTERVAL_MINUTES = 60
MIN_INTERVAL_MINUTES = 1
MAX_INTERVAL_MINUTES = 240


class WaterReminderApp:
    """Graficzny przypominacz o piciu wody."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.reminder_job: str | None = None
        self.interval_var = tk.IntVar(value=DEFAULT_INTERVAL_MINUTES)
        self.status_var = tk.StringVar(value="Przypomnienia są wyłączone.")

        self._configure_window()
        self._build_layout()

    def _configure_window(self) -> None:
        self.root.title("Przypominacz o wodzie")
        self.root.geometry("420x300")
        self.root.minsize(380, 280)
        self.root.resizable(False, False)

        style = ttk.Style(self.root)
        style.theme_use("clam")
        style.configure("TFrame", background="#f5f7fb")
        style.configure("Card.TFrame", background="#ffffff", relief="flat")
        style.configure("Title.TLabel", background="#ffffff", font=("Arial", 18, "bold"))
        style.configure("Body.TLabel", background="#ffffff", font=("Arial", 11))
        style.configure("Status.TLabel", background="#ffffff", foreground="#2563eb")
        style.configure("Primary.TButton", font=("Arial", 10, "bold"), padding=8)
        style.configure("Secondary.TButton", padding=8)

    def _build_layout(self) -> None:
        container = ttk.Frame(self.root, padding=20)
        container.pack(fill="both", expand=True)

        card = ttk.Frame(container, style="Card.TFrame", padding=24)
        card.pack(fill="both", expand=True)

        title = ttk.Label(card, text="Dbaj o nawodnienie", style="Title.TLabel")
        title.pack(anchor="w")

        description = ttk.Label(
            card,
            text="Ustaw interwał i pozwól aplikacji przypominać Ci o szklance wody.",
            style="Body.TLabel",
            wraplength=340,
            justify="left",
        )
        description.pack(anchor="w", pady=(8, 20))

        settings_frame = ttk.Frame(card, style="Card.TFrame")
        settings_frame.pack(fill="x", pady=(0, 20))

        interval_label = ttk.Label(
            settings_frame,
            text="Przypominaj co:",
            style="Body.TLabel",
        )
        interval_label.pack(side="left")

        interval_spinbox = ttk.Spinbox(
            settings_frame,
            from_=MIN_INTERVAL_MINUTES,
            to=MAX_INTERVAL_MINUTES,
            textvariable=self.interval_var,
            width=6,
            justify="center",
        )
        interval_spinbox.pack(side="left", padx=(10, 6))

        minutes_label = ttk.Label(settings_frame, text="minut", style="Body.TLabel")
        minutes_label.pack(side="left")

        self.status_label = ttk.Label(
            card,
            textvariable=self.status_var,
            style="Status.TLabel",
            wraplength=340,
        )
        self.status_label.pack(anchor="w", pady=(0, 20))

        buttons_frame = ttk.Frame(card, style="Card.TFrame")
        buttons_frame.pack(fill="x")

        self.start_button = ttk.Button(
            buttons_frame,
            text="Włącz przypomnienia",
            style="Primary.TButton",
            command=self.start_reminders,
        )
        self.start_button.pack(side="left", fill="x", expand=True)

        self.stop_button = ttk.Button(
            buttons_frame,
            text="Wyłącz",
            style="Secondary.TButton",
            command=self.stop_reminders,
            state="disabled",
        )
        self.stop_button.pack(side="left", fill="x", expand=True, padx=(10, 0))

    def start_reminders(self) -> None:
        interval = self._get_interval_minutes()
        self._schedule_reminder(interval)

        self.status_var.set(f"Przypomnienia włączone co {interval} min.")
        self.start_button.configure(state="disabled")
        self.stop_button.configure(state="normal")

    def stop_reminders(self) -> None:
        if self.reminder_job is not None:
            self.root.after_cancel(self.reminder_job)
            self.reminder_job = None

        self.status_var.set("Przypomnienia są wyłączone.")
        self.start_button.configure(state="normal")
        self.stop_button.configure(state="disabled")

    def _schedule_reminder(self, interval_minutes: int) -> None:
        delay_ms = interval_minutes * 60 * 1000
        self.reminder_job = self.root.after(delay_ms, self._show_reminder)

    def _show_reminder(self) -> None:
        messagebox.showinfo("Przypomnienie", "Pora na szklankę wody!")
        self._schedule_reminder(self._get_interval_minutes())

    def _get_interval_minutes(self) -> int:
        try:
            interval = int(self.interval_var.get())
        except (tk.TclError, ValueError):
            interval = DEFAULT_INTERVAL_MINUTES

        interval = max(MIN_INTERVAL_MINUTES, min(interval, MAX_INTERVAL_MINUTES))
        self.interval_var.set(interval)
        return interval


def main() -> None:
    root = tk.Tk()
    WaterReminderApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
