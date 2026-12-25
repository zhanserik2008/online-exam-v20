import tkinter as tk
from tkinter import messagebox
from decimal import Decimal, InvalidOperation
from datetime import datetime
from enum import Enum
import os

class ExamStatus(Enum):
    CREATED = "CREATED"
    STARTED = "STARTED"
    SUBMITTED = "SUBMITTED"
    REVIEWED = "REVIEWED"

def load_threshold():
    if os.path.exists("config.properties"):
        try:
            with open("config.properties", "r", encoding="utf-8") as f:
                for line in f:
                    if line.strip().startswith("PASS_THRESHOLD="):
                        return Decimal(line.split("=", 1)[1].strip())
        except Exception:
            pass
    return Decimal("60")

pass_threshold = load_threshold()
current_status = ExamStatus.CREATED
submitted_score = None
submitted_at = None

def start_exam():
    global current_status
    current_status = ExamStatus.STARTED
    status_val.config(text=current_status.value, fg="#0066cc")
    messagebox.showinfo("Ақпарат", "Емтихан басталды!")

def submit_exam():
    global current_status, submitted_score, submitted_at
    raw = score_var.get().strip().replace(",", ".")
    try:
        score = Decimal(raw)
        if score < 0 or score > 100:
            messagebox.showwarning("Ескерту", "Балл 0 мен 100 аралығында болуы керек!")
            return
    except InvalidOperation:
        messagebox.showerror("Қате", "Баллды дұрыс санмен енгізіңіз!")
        return

    submitted_score = score
    submitted_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    current_status = ExamStatus.SUBMITTED
    status_val.config(text=current_status.value, fg="#d97706")
    time_val.config(text=submitted_at)

def publish_result():
    global current_status
    if submitted_score is None:
        messagebox.showwarning("Ескерту", "Алдымен '2. Тапсыру' батырмасын басыңыз!")
        return

    current_status = ExamStatus.REVIEWED
    status_val.config(text=current_status.value, fg="#16a34a")
    if submitted_score >= pass_threshold:
        outcome_val.config(text=f"Өтті ({submitted_score} балл)", fg="#16a34a")
    else:
        outcome_val.config(text=f"Өтпеді ({submitted_score} балл)", fg="#dc2626")

# Негізгі терезе
root = tk.Tk()
root.title("Онлайн емтихан — нәтижелер (20-нұсқа)")
root.geometry("460x320")
root.resizable(False, False)

title = tk.Label(root, text="Емтихан нәтижесін тексеру", font=("Arial", 14, "bold"))
title.pack(pady=12)

frame = tk.Frame(root, padx=20, pady=5)
frame.pack(fill="both", expand=True)

tk.Label(frame, text="Қазіргі күйі (ExamStatus):", font=("Arial", 10)).grid(row=0, column=0, sticky="w", pady=6)
status_val = tk.Label(frame, text=current_status.value, font=("Arial", 10, "bold"), fg="#0066cc")
status_val.grid(row=0, column=1, sticky="w", padx=15, pady=6)

tk.Label(frame, text="Жиналған балл (Decimal):", font=("Arial", 10)).grid(row=1, column=0, sticky="w", pady=6)
score_var = tk.StringVar(value="75")
tk.Entry(frame, textvariable=score_var, width=20, font=("Arial", 10)).grid(row=1, column=1, sticky="w", padx=15, pady=6)

tk.Label(frame, text="Өту шегі (config.properties):", font=("Arial", 10)).grid(row=2, column=0, sticky="w", pady=6)
tk.Label(frame, text=f"{pass_threshold}%", font=("Arial", 10, "bold")).grid(row=2, column=1, sticky="w", padx=15, pady=6)

tk.Label(frame, text="Тапсырылған уақыты:", font=("Arial", 10)).grid(row=3, column=0, sticky="w", pady=6)
time_val = tk.Label(frame, text="—", font=("Arial", 10))
time_val.grid(row=3, column=1, sticky="w", padx=15, pady=6)

tk.Label(frame, text="Қорытынды:", font=("Arial", 10)).grid(row=4, column=0, sticky="w", pady=6)
outcome_val = tk.Label(frame, text="—", font=("Arial", 11, "bold"))
outcome_val.grid(row=4, column=1, sticky="w", padx=15, pady=6)

btn_frame = tk.Frame(root, pady=12)
btn_frame.pack()

tk.Button(btn_frame, text="1. Бастау", command=start_exam, width=12, bg="#2563eb", fg="white").pack(side="left", padx=5)
tk.Button(btn_frame, text="2. Тапсыру", command=submit_exam, width=12, bg="#d97706", fg="white").pack(side="left", padx=5)
tk.Button(btn_frame, text="3. Нәтижені жариялау", command=publish_result, width=18, bg="#16a34a", fg="white").pack(side="left", padx=5)

root.mainloop()