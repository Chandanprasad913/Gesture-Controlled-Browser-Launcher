# UI wrapper for Focuse.py using Tkinter
# This adds Start/Stop buttons, status panel, and live camera feed

import tkinter as tk
from tkinter import ttk
import threading
import cv2
import mediapipe as mp
import subprocess
import time
from PIL import Image, ImageTk

# ---------------- Core Logic (from Focuse.py) ----------------
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils
hands = mp_hands.Hands(max_num_hands=2, min_detection_confidence=0.8)

tip_ids = [4, 8, 12, 16, 20]

URLS = {
    "Left_1": "https://www.typingclub.com/",
    "Left_2": "https://www.youtube.com/",
    "Left_3": "https://www.wikipedia.org/",
    "Left_4": "https://www.geeksforgeeks.org/",
    "Left_5": "https://www.netflix.com/",

    "Right_1": "https://www.google.com/search?q=google+gemini",
    "Right_2": "https://chat.openai.com/guest",
    "Right_3": "https://www.bhaskar.com/",
    "Right_4": "https://www.instagram.com/",
    "Right_5": "https://www.linkedin.com/"
}

opened_links = set()
gesture_hold = {}
HOLD_TIME = 1.0
running = False


def count_fingers(lm, hand):
    fingers = []
    if hand == "Right":
        fingers.append(lm[4].x < lm[3].x)
    else:
        fingers.append(lm[4].x > lm[3].x)
    for i in [8, 12, 16, 20]:
        fingers.append(lm[i].y < lm[i-2].y)
    return sum(fingers)


def open_guest(url):
    if url in opened_links:
        return
    subprocess.Popen([
        r"C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
        "--guest", url
    ])
    opened_links.add(url)


# ---------------- Camera Thread ----------------
def camera_loop():
    global running
    cap = cv2.VideoCapture(0)

    while running:
        success, frame = cap.read()
        if not success:
            break

        frame = cv2.flip(frame, 1)
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        result = hands.process(rgb)
        now = time.time()

        if result.multi_hand_landmarks:
            if len(result.multi_hand_landmarks) == 2:
                counts = []
                for i in range(2):
                    lm = result.multi_hand_landmarks[i].landmark
                    label = result.multi_handedness[i].classification[0].label
                    counts.append(count_fingers(lm, label))

                if counts == [5, 5]:
                    opened_links.clear()
                    status_label.config(text="ADMIN RESET SUCCESS", foreground="gold")
                    time.sleep(1)
                else:
                    status_label.config(text="SYSTEM LOCKED (Multiple Hands)", foreground="red")
                continue

            hand_lm = result.multi_hand_landmarks[0]
            label = result.multi_handedness[0].classification[0].label
            lm = hand_lm.landmark
            count = count_fingers(lm, label)
            key = f"{label}_{count}"

            mp_draw.draw_landmarks(frame, hand_lm, mp_hands.HAND_CONNECTIONS)

            if key in URLS:
                if key not in gesture_hold:
                    gesture_hold[key] = now
                elif now - gesture_hold[key] >= HOLD_TIME:
                    open_guest(URLS[key])
                    gesture_hold.clear()

            status_label.config(text=f"{label} Hand – {count} Fingers", foreground="green")
        else:
            gesture_hold.clear()
            status_label.config(text="No Hand Detected", foreground="white")

        img = Image.fromarray(frame)
        imgtk = ImageTk.PhotoImage(image=img)
        video_label.imgtk = imgtk
        video_label.configure(image=imgtk)

    cap.release()


# ---------------- FIXED & RESPONSIVE UI ----------------
root = tk.Tk()
root.title("Enterprise Gesture Control System")
root.geometry("1100x700")
root.configure(bg="#0f172a")

# ===== GRID CONFIGURATION =====
root.rowconfigure(1, weight=1)
root.columnconfigure(0, weight=1)

# ---------- HEADER ----------
header_frame = tk.Frame(root, bg="#020617", height=70)
header_frame.grid(row=0, column=0, sticky="ew")

header = tk.Label(
    header_frame,
    text="🖐 Gesture Controlled Browser Launcher",
    font=("Segoe UI", 22, "bold"),
    fg="#38bdf8",
    bg="#020617"
)
header.pack(pady=15)

# ---------- MAIN CONTENT ----------
main_frame = tk.Frame(root, bg="#0f172a")
main_frame.grid(row=1, column=0, sticky="nsew", padx=20, pady=10)

main_frame.columnconfigure(0, weight=3)
main_frame.columnconfigure(1, weight=1)
main_frame.rowconfigure(0, weight=1)

# ---------- VIDEO PANEL ----------
video_card = tk.Frame(
    main_frame,
    bg="#020617",
    highlightbackground="#38bdf8",
    highlightthickness=2
)
video_card.grid(row=0, column=0, sticky="nsew", padx=(0, 15))

video_label = tk.Label(
    video_card,
    bg="black",
    width=900,
    height=480
)
video_label.pack(expand=True, fill="both", padx=10, pady=10)

# ---------- STATUS PANEL ----------
status_card = tk.Frame(
    main_frame,
    bg="#020617",
    highlightbackground="#22c55e",
    highlightthickness=2
)
status_card.grid(row=0, column=1, sticky="nsew")

status_title = tk.Label(
    status_card,
    text="SYSTEM STATUS",
    font=("Segoe UI", 14, "bold"),
    fg="#22c55e",
    bg="#020617"
)
status_title.pack(pady=(20, 10))

status_dot = tk.Label(
    status_card,
    text="●",
    font=("Segoe UI", 30),
    fg="orange",
    bg="#020617"
)
status_dot.pack()

status_label = tk.Label(
    status_card,
    text="System Idle",
    font=("Segoe UI", 14),
    fg="white",
    bg="#020617",
    wraplength=250,
    justify="center"
)
status_label.pack(pady=10)

info = tk.Label(
    status_card,
    text="Hold gesture for 1 second\nAdmin Reset: Both hands (5 fingers)",
    font=("Segoe UI", 10),
    fg="#94a3b8",
    bg="#020617",
    justify="center"
)
info.pack(pady=10)

# ---------- CONTROL BAR (FIXED BOTTOM) ----------
control_bar = tk.Frame(root, bg="#020617", height=80)
control_bar.grid(row=2, column=0, sticky="ew")

def start_system():
    global running
    if not running:
        running = True
        threading.Thread(target=camera_loop, daemon=True).start()
        status_label.config(text="System Running", fg="#22c55e")
        status_dot.config(fg="#22c55e")

def stop_system():
    global running
    running = False
    status_label.config(text="System Stopped", fg="#f97316")
    status_dot.config(fg="#f97316")

start_btn = tk.Button(
    control_bar,
    text="▶ Start System",
    font=("Segoe UI", 13, "bold"),
    bg="#22c55e",
    fg="black",
    activebackground="#16a34a",
    padx=30,
    pady=10,
    command=start_system,
    cursor="hand2"
)
start_btn.pack(side="left", padx=30, pady=15)

stop_btn = tk.Button(
    control_bar,
    text="⏹ Stop System",
    font=("Segoe UI", 13, "bold"),
    bg="#f97316",
    fg="black",
    activebackground="#ea580c",
    padx=30,
    pady=10,
    command=stop_system,
    cursor="hand2"
)
stop_btn.pack(side="left", padx=20)

footer = tk.Label(
    control_bar,
    text="Python • OpenCV • MediaPipe • Gesture-Based HCI",
    font=("Segoe UI", 10),
    fg="#64748b",
    bg="#020617"
)
footer.pack(side="right", padx=20)

root.mainloop()
# ---------------- END OF FILE ----------------