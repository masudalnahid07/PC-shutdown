import os
import time
import threading
import tkinter as tk
from tkinter import messagebox

class ShutdownTimerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🔌 Shutdown Timer")
        self.root.geometry("320x250")
        self.root.resizable(False, False)

        self.timer_thread = None
        self.cancel_flag = False

        tk.Label(root, text="পিসি কত সময় পরে বন্ধ হবে?", font=("Arial", 12)).pack(pady=10)

        self.frame = tk.Frame(root)
        self.frame.pack()

        # Hour input
        tk.Label(self.frame, text="ঘন্টা:", font=("Arial", 10)).grid(row=0, column=0, padx=5)
        self.hour_entry = tk.Entry(self.frame, width=5, font=("Arial", 12), justify="center")
        self.hour_entry.grid(row=0, column=1, padx=5)

        # Minute input
        tk.Label(self.frame, text="মিনিট:", font=("Arial", 10)).grid(row=0, column=2, padx=5)
        self.minute_entry = tk.Entry(self.frame, width=5, font=("Arial", 12), justify="center")
        self.minute_entry.grid(row=0, column=3, padx=5)

        # Buttons
        self.start_button = tk.Button(root, text="▶️ Start Timer", command=self.start_timer, width=20)
        self.start_button.pack(pady=8)

        self.cancel_button = tk.Button(root, text="❌ Cancel Timer", command=self.cancel_timer, width=20)
        self.cancel_button.pack(pady=5)

        self.countdown_label = tk.Label(root, text="", font=("Arial", 14), fg="blue")
        self.countdown_label.pack(pady=15)

    def start_timer(self):
        try:
            hours = int(self.hour_entry.get() or 0)
            minutes = int(self.minute_entry.get() or 0)
            total_seconds = (hours * 3600) + (minutes * 60)

            if total_seconds <= 0:
                messagebox.showwarning("Invalid", "সময় অবশ্যই ১ মিনিট বা তার বেশি হতে হবে।")
                return

            self.cancel_flag = False
            self.timer_thread = threading.Thread(target=self.run_timer, args=(total_seconds,))
            self.timer_thread.start()
        except ValueError:
            messagebox.showerror("Error", "সঠিক সংখ্যা দিন (ঘন্টা এবং মিনিট)।")

    def run_timer(self, total_seconds):
        while total_seconds > 0 and not self.cancel_flag:
            hrs, rem = divmod(total_seconds, 3600)
            mins, secs = divmod(rem, 60)
            self.countdown_label.config(text=f"⏳ বাকি সময়: {hrs:02d}:{mins:02d}:{secs:02d}")
            time.sleep(1)
            total_seconds -= 1

        if not self.cancel_flag:
            self.countdown_label.config(text="🔌 পিসি এখন বন্ধ হচ্ছে...")
            os.system("shutdown /s /f /t 0")

    def cancel_timer(self):
        self.cancel_flag = True
        self.countdown_label.config(text="❌ টাইমার বাতিল করা হয়েছে।")
        os.system("shutdown -a")

if __name__ == "__main__":
    root = tk.Tk()
    app = ShutdownTimerApp(root)
    root.mainloop()
