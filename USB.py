import tkinter as tk
from tkinter import messagebox
import hashlib

# ==============================
# PASSWORD CONFIG
# ==============================
STORED_PASSWORD_HASH = "ef2339adcb9348e3f57bc816007e0ee90633b65b63d767f701f160c9da191c78"

# ==============================
# COLORS
# ==============================
BG = "#070B14"
CARD = "#111827"
PURPLE = "#7C3AED"
BLUE = "#3B82F6"
RED = "#EF4444"
TEXT = "#F9FAFB"
SUB = "#94A3B8"
BORDER = "#1E293B"

root = None


# ==============================
# HASH PASSWORD
# ==============================
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


# ==============================
# PASSWORD CHECK
# ==============================
def check_password(entry):
    global root

    password = entry.get()
    hashed = hash_password(password)

    if hashed == STORED_PASSWORD_HASH:
        messagebox.showinfo("Access Granted", "Device Authorized Successfully")
        root.destroy()
    else:
        messagebox.showerror("Access Denied", "Invalid Password")
        entry.delete(0, tk.END)


# ==============================
# MAIN UI
# ==============================
def show_security_ui():
    global root

    root = tk.Tk()
    root.title("USB Security Shield")
    root.geometry("1200x700")
    root.configure(bg=BG)
    root.attributes("-fullscreen", True)

    # ==========================
    # MAIN CONTAINER
    # ==========================
    container = tk.Frame(root, bg=BG)
    container.pack(fill="both", expand=True)

    # ==========================
    # LEFT PANEL
    # ==========================
    left = tk.Frame(container, bg="#0B1120", width=500)
    left.pack(side="left", fill="y")

    left.pack_propagate(False)

    # LOGO
    logo = tk.Label(
        left,
        text="⬢",
        font=("Segoe UI", 48, "bold"),
        fg=PURPLE,
        bg="#0B1120"
    )
    logo.pack(pady=(80, 10))

    title = tk.Label(
        left,
        text="USB SECURITY\nSHIELD",
        font=("Segoe UI", 30, "bold"),
        fg=TEXT,
        bg="#0B1120",
        justify="center"
    )
    title.pack()

    subtitle = tk.Label(
        left,
        text="Advanced External Device Protection System",
        font=("Segoe UI", 12),
        fg=SUB,
        bg="#0B1120"
    )
    subtitle.pack(pady=(10, 40))

    # STATUS CARD
    status_card = tk.Frame(
        left,
        bg="#111827",
        highlightbackground=BORDER,
        highlightthickness=1
    )
    status_card.pack(padx=40, fill="x")

    tk.Label(
        status_card,
        text="SYSTEM STATUS",
        font=("Consolas", 11, "bold"),
        fg=SUB,
        bg="#111827"
    ).pack(anchor="w", padx=20, pady=(20, 5))

    status_row = tk.Frame(status_card, bg="#111827")
    status_row.pack(fill="x", padx=20, pady=(0, 20))

    dot = tk.Canvas(
        status_row,
        width=12,
        height=12,
        bg="#111827",
        highlightthickness=0
    )
    dot.create_oval(2, 2, 10, 10, fill=RED, outline=RED)
    dot.pack(side="left")

    tk.Label(
        status_row,
        text="Unauthorized Device Detected",
        font=("Segoe UI", 11),
        fg=TEXT,
        bg="#111827"
    ).pack(side="left", padx=10)

    # FEATURES
    features = [
        "Real-time USB Detection",
        "Password Protected Access",
        "External Device Monitoring",
        "Advanced Security Lock",
    ]

    feature_frame = tk.Frame(left, bg="#0B1120")
    feature_frame.pack(pady=40)

    for feature in features:
        row = tk.Frame(feature_frame, bg="#0B1120")
        row.pack(anchor="w", pady=8)

        tk.Label(
            row,
            text="✓",
            font=("Segoe UI", 12, "bold"),
            fg=BLUE,
            bg="#0B1120"
        ).pack(side="left")

        tk.Label(
            row,
            text=feature,
            font=("Segoe UI", 11),
            fg=SUB,
            bg="#0B1120"
        ).pack(side="left", padx=10)

    # ==========================
    # RIGHT PANEL
    # ==========================
    right = tk.Frame(container, bg=BG)
    right.pack(side="right", fill="both", expand=True)

    center = tk.Frame(right, bg=BG)
    center.place(relx=0.5, rely=0.5, anchor="center")

    # ALERT ICON
    alert = tk.Label(
        center,
        text="⚠",
        font=("Segoe UI Emoji", 70),
        fg=RED,
        bg=BG
    )
    alert.pack(pady=(0, 20))

    heading = tk.Label(
        center,
        text="DEVICE ACCESS BLOCKED",
        font=("Segoe UI", 28, "bold"),
        fg=TEXT,
        bg=BG
    )
    heading.pack()

    desc = tk.Label(
        center,
        text="An unauthorized external device attempted to connect.\nAdministrator authentication required.",
        font=("Segoe UI", 12),
        fg=SUB,
        bg=BG,
        justify="center"
    )
    desc.pack(pady=(15, 40))

    # PASSWORD BOX
    password_frame = tk.Frame(
        center,
        bg=CARD,
        highlightbackground=BORDER,
        highlightthickness=1,
        padx=30,
        pady=30
    )
    password_frame.pack()

    tk.Label(
        password_frame,
        text="ENTER ADMIN PASSWORD",
        font=("Consolas", 11, "bold"),
        fg=SUB,
        bg=CARD
    ).pack(anchor="w", pady=(0, 10))

    password_entry = tk.Entry(
        password_frame,
        show="●",
        font=("Segoe UI", 18),
        width=28,
        bg="#0F172A",
        fg=TEXT,
        insertbackground=TEXT,
        relief="flat",
        bd=0
    )
    password_entry.pack(ipady=12, pady=(0, 25))
    password_entry.focus()

    # ENTER KEY
    root.bind("<Return>", lambda event: check_password(password_entry))

    # BUTTON
    unlock_btn = tk.Button(
        password_frame,
        text="UNLOCK SYSTEM",
        command=lambda: check_password(password_entry),
        font=("Segoe UI", 12, "bold"),
        bg=PURPLE,
        fg="white",
        activebackground=BLUE,
        activeforeground="white",
        relief="flat",
        cursor="hand2",
        padx=30,
        pady=12
    )
    unlock_btn.pack(fill="x")

    # FOOTER
    footer = tk.Label(
        right,
        text="USB Security Shield • Cyber Protection Layer v1.0",
        font=("Consolas", 10),
        fg="#475569",
        bg=BG
    )
    footer.pack(side="bottom", pady=20)

    root.mainloop()


# ==============================
# START APP
# ==============================
show_security_ui()
