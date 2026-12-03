import tkinter as tk

root = tk.Tk()
root.title("Standard Drawing Package")

canvas = tk.Canvas(root, width=500, height=320, bg="white")
canvas.pack(pady=10)

selected_shape = None

def draw_rect():
    global selected_shape
    selected_shape = canvas.create_rectangle(80, 80, 180, 140, fill="skyblue", outline="navy", width=2)

def move_shape():
    if selected_shape:
        canvas.move(selected_shape, 30, 20)

def copy_shape():
    if selected_shape:
        x1, y1, x2, y2 = canvas.coords(selected_shape)
        canvas.create_rectangle(x1 + 25, y1 + 25, x2 + 25, y2 + 25, fill="lightgreen", outline="darkgreen", width=2)

def rotate_shape():
    if selected_shape:
        x1, y1, x2, y2 = canvas.coords(selected_shape)
        cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
        w, h = (x2 - x1) / 2, (y2 - y1) / 2
        # Swap width and height around center for 90-degree rotation
        canvas.coords(selected_shape, cx - h, cy - w, cx + h, cy + w)

def delete_shape():
    global selected_shape
    if selected_shape:
        canvas.delete(selected_shape)
        selected_shape = None

btn_frame = tk.Frame(root)
btn_frame.pack(pady=5)

for label, action in [("Draw", draw_rect), ("Move", move_shape), ("Copy", copy_shape), ("Rotate 90°", rotate_shape), ("Delete", delete_shape)]:
    tk.Button(btn_frame, text=label, width=10, command=action).pack(side=tk.LEFT, padx=5)

root.mainloop()