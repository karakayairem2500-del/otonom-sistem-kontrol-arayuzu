import tkinter as tk
import cv2
import PIL.Image
import PIL.ImageTk

cap = None
current_task = 1


def start_camera():
    global cap
    if cap is None:
        cap = cv2.VideoCapture(0)
        start_button.config(state=tk.DISABLED, bg="#6c757d")
        update_frame()


def update_frame():
    global cap
    if cap is not None and cap.isOpened():
        ret, frame = cap.read()
        if ret:
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            img = PIL.Image.fromarray(frame)
            img_tk = PIL.ImageTk.PhotoImage(image=img)

            label.config(image=img_tk)
            label.image = img_tk

        label.after(15, update_frame)


def start_tasks():
    global current_task
    current_task = 1
    task_label.config(text=f"Görev {current_task} başladı...", fg="white", bg="#00b3b3")
    task_button.config(state=tk.DISABLED, bg="#6c757d")
    root.after(1000, task_loop)


def task_loop():
    global current_task
    if current_task <= 10:
        task_label.config(
            text=f"Görev {current_task} başarıyla tamamlandı!",
            fg="white",
            bg="#28a745",
        )
        current_task += 1
        root.after(1000, task_loop)
    else:
        task_label.config(
            text="Tüm görevler başarıyla tamamlandı!",
            fg="white",
            bg="#17a2b8",
        )
        task_button.config(state=tk.NORMAL, bg="#007bff")


def on_closing():
    global cap
    if cap is not None and cap.isOpened():
        cap.release()
    root.destroy()


root = tk.Tk()
root.title("Kamera ve Görev Takibi Kontrol Paneli")
root.geometry("800x650")
root.configure(bg="#343a40")

label = tk.Label(root, bg="#212529")
label.pack(pady=20)

start_button = tk.Button(
    root,
    text="Kamerayı Başlat",
    command=start_camera,
    font=("Helvetica", 14, "bold"),
    bg="#28a745",
    fg="white",
    relief="raised",
    bd=5,
)
start_button.pack(pady=10)

task_button = tk.Button(
    root,
    text="Görevleri Başlat",
    command=start_tasks,
    font=("Helvetica", 14, "bold"),
    bg="#007bff",
    fg="white",
    relief="raised",
    bd=5,
)
task_button.pack(pady=10)

task_label = tk.Label(
    root,
    text="Görevler henüz başlamadı.",
    font=("Helvetica", 16),
    fg="white",
    bg="#343a40",
)
task_label.pack(pady=20)

root.protocol("WM_DELETE_WINDOW", on_closing)
root.mainloop()
