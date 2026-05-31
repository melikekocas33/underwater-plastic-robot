import tkinter as tk
import math
import random

W, H = 1100, 680

root = tk.Tk()
root.title("ROS2 Tabanli Otonom Su Alti Robotu")
root.geometry(f"{W}x{H}")
root.configure(bg="#06283D")

canvas = tk.Canvas(root, width=W, height=560, bg="#0A4D68", highlightthickness=0)
canvas.pack()

# ---------------------------
# ARKA PLAN
# ---------------------------
canvas.create_rectangle(0, 0, W, 560, fill="#0A4D68", outline="")
canvas.create_rectangle(0, 430, W, 560, fill="#083344", outline="")
canvas.create_text(
    W//2, 30,
    text="ROS2 Tabanli Otonom Su Alti Plastik Atik Tespit ve Toplama Robotu",
    fill="white",
    font=("Arial", 22, "bold")
)

for x in range(80, W, 180):
    canvas.create_line(x, 430, x-15, 380, fill="#2E8B57", width=4, smooth=True)
    canvas.create_line(x+10, 430, x+5, 370, fill="#2E8B57", width=3, smooth=True)
    canvas.create_line(x-8, 430, x-25, 390, fill="#2E8B57", width=3, smooth=True)

# ---------------------------
# BUBBLELAR
# ---------------------------
bubbles = []
for _ in range(20):
    x = random.randint(40, W-40)
    y = random.randint(80, 520)
    r = random.randint(4, 10)
    speed = random.uniform(1.0, 2.8)
    bid = canvas.create_oval(x-r, y-r, x+r, y+r, outline="#B9F3FC", width=1)
    bubbles.append({"id": bid, "x": x, "y": y, "r": r, "speed": speed})

# ---------------------------
# NESNE OLUŞTURMA
# ---------------------------
objects = []

def add_pet_bottle(x, y):
    ids = []
    ids.append(canvas.create_rectangle(x-10, y-28, x+10, y+28, fill="#F4D35E", outline="black"))
    ids.append(canvas.create_rectangle(x-6, y-40, x+6, y-28, fill="#F4D35E", outline="black"))
    ids.append(canvas.create_rectangle(x-8, y-8, x+8, y+8, fill="#F7E7A9", outline=""))
    obj = {
        "name": "PET sise",
        "type": "plastic",
        "x": x,
        "y": y,
        "y0": y,
        "phase": random.random()*6,
        "ids": ids,
        "collected": False
    }
    objects.append(obj)

def add_bag(x, y):
    ids = []
    pts = [x-24, y+18, x-18, y-10, x-8, y-20, x+8, y-20, x+18, y-10, x+24, y+18]
    ids.append(canvas.create_polygon(pts, fill="#E8F0FE", outline="black", smooth=True))
    ids.append(canvas.create_line(x-8, y-20, x-2, y-8, fill="black", width=2))
    ids.append(canvas.create_line(x+8, y-20, x+2, y-8, fill="black", width=2))
    obj = {
        "name": "Plastik poset",
        "type": "plastic",
        "x": x,
        "y": y,
        "y0": y,
        "phase": random.random()*6,
        "ids": ids,
        "collected": False
    }
    objects.append(obj)

def add_cap(x, y):
    ids = []
    ids.append(canvas.create_oval(x-14, y-14, x+14, y+14, fill="#FF6B6B", outline="black"))
    obj = {
        "name": "Kapak",
        "type": "plastic",
        "x": x,
        "y": y,
        "y0": y,
        "phase": random.random()*6,
        "ids": ids,
        "collected": False
    }
    objects.append(obj)

def add_rock(x, y):
    ids = []
    ids.append(canvas.create_oval(x-28, y-16, x+28, y+16, fill="#6B7280", outline="black"))
    obj = {
        "name": "Tas",
        "type": "non",
        "x": x,
        "y": y,
        "y0": y,
        "phase": random.random()*6,
        "ids": ids,
        "collected": False
    }
    objects.append(obj)

def add_seaweed(x, y):
    ids = []
    ids.append(canvas.create_line(x, y+26, x-8, y, x-4, y-24, fill="#22C55E", width=4, smooth=True))
    ids.append(canvas.create_line(x+8, y+26, x+18, y-2, x+12, y-28, fill="#16A34A", width=4, smooth=True))
    obj = {
        "name": "Deniz yosunu",
        "type": "non",
        "x": x,
        "y": y,
        "y0": y,
        "phase": random.random()*6,
        "ids": ids,
        "collected": False
    }
    objects.append(obj)

add_pet_bottle(450, 240)
add_bag(700, 300)
add_cap(920, 230)
add_rock(550, 420)
add_seaweed(820, 410)

plastic_targets = [obj for obj in objects if obj["type"] == "plastic"]

# ---------------------------
# ROBOT
# ---------------------------
robot = {
    "x": 130,
    "y": 300,
    "arm_len": 70,
    "carry": None
}

robot_ids = {}

def build_robot():
    robot_ids["body"] = canvas.create_oval(0, 0, 0, 0, fill="#1D4ED8", outline="white", width=3)
    robot_ids["tail"] = canvas.create_polygon(0,0,0,0,0,0, fill="#60A5FA", outline="white")
    robot_ids["window"] = canvas.create_oval(0, 0, 0, 0, fill="#93C5FD", outline="white", width=2)
    robot_ids["prop1"] = canvas.create_line(0,0,0,0, fill="#FACC15", width=3)
    robot_ids["prop2"] = canvas.create_line(0,0,0,0, fill="#FACC15", width=3)
    robot_ids["arm"] = canvas.create_line(0,0,0,0, fill="#FBBF24", width=8)
    robot_ids["forearm"] = canvas.create_line(0,0,0,0, fill="#F59E0B", width=6)
    robot_ids["claw1"] = canvas.create_line(0,0,0,0, fill="orange", width=4)
    robot_ids["claw2"] = canvas.create_line(0,0,0,0, fill="orange", width=4)
    robot_ids["label"] = canvas.create_text(0, 0, text="Otonom Robot", fill="white", font=("Arial", 13, "bold"))
    robot_ids["bin"] = canvas.create_rectangle(0,0,0,0, fill="#111827", outline="white")
    robot_ids["bin_text"] = canvas.create_text(0,0, text="Hazne", fill="white", font=("Arial", 10, "bold"))

build_robot()

prop_angle = 0.0

def claw_center():
    base_x = robot["x"] + 70
    base_y = robot["y"]
    elbow_x = base_x + 40
    elbow_y = base_y - 10
    hand_x = elbow_x + max(0, robot["arm_len"] - 40)
    hand_y = elbow_y - 18
    return hand_x, hand_y

def update_robot_visual():
    global prop_angle
    x = robot["x"]
    y = robot["y"]

    canvas.coords(robot_ids["body"], x-70, y-35, x+70, y+35)
    canvas.coords(robot_ids["tail"], x-95, y, x-125, y-24, x-125, y+24)
    canvas.coords(robot_ids["window"], x-15, y-18, x+20, y+18)
    canvas.coords(robot_ids["label"], x, y-58)

    # hazne
    canvas.coords(robot_ids["bin"], x-18, y-55, x+18, y-38)
    canvas.coords(robot_ids["bin_text"], x, y-46)

    # pervane
    prop_x = x - 120
    prop_y = y
    prop_angle += 0.5
    r = 16
    canvas.coords(
        robot_ids["prop1"],
        prop_x - r*math.cos(prop_angle), prop_y - r*math.sin(prop_angle),
        prop_x + r*math.cos(prop_angle), prop_y + r*math.sin(prop_angle)
    )
    canvas.coords(
        robot_ids["prop2"],
        prop_x - r*math.cos(prop_angle + math.pi/2), prop_y - r*math.sin(prop_angle + math.pi/2),
        prop_x + r*math.cos(prop_angle + math.pi/2), prop_y + r*math.sin(prop_angle + math.pi/2)
    )

    # kol
    base_x = x + 70
    base_y = y
    elbow_x = base_x + 40
    elbow_y = base_y - 10
    hand_x = elbow_x + max(0, robot["arm_len"] - 40)
    hand_y = elbow_y - 18

    canvas.coords(robot_ids["arm"], base_x, base_y, elbow_x, elbow_y)
    canvas.coords(robot_ids["forearm"], elbow_x, elbow_y, hand_x, hand_y)
    canvas.coords(robot_ids["claw1"], hand_x, hand_y, hand_x+18, hand_y-12)
    canvas.coords(robot_ids["claw2"], hand_x, hand_y, hand_x+18, hand_y+12)

def move_object_to(obj, new_x, new_y):
    dx = new_x - obj["x"]
    dy = new_y - obj["y"]
    for item in obj["ids"]:
        canvas.move(item, dx, dy)
    obj["x"] = new_x
    obj["y"] = new_y

def object_bounds(obj):
    x, y = obj["x"], obj["y"]
    if obj["name"] == "PET sise":
        return x-18, y-42, x+18, y+32
    if obj["name"] == "Plastik poset":
        return x-28, y-26, x+28, y+22
    if obj["name"] == "Kapak":
        return x-18, y-18, x+18, y+18
    if obj["name"] == "Tas":
        return x-32, y-20, x+32, y+20
    return x-25, y-30, x+25, y+30

det_box = None
det_text = None

def show_detection(obj, color, text):
    global det_box, det_text
    hide_detection()
    x1, y1, x2, y2 = object_bounds(obj)
    det_box = canvas.create_rectangle(x1, y1, x2, y2, outline=color, width=3)
    det_text = canvas.create_text((x1+x2)/2, y1-18, text=text, fill=color, font=("Arial", 12, "bold"))

def hide_detection():
    global det_box, det_text
    if det_box:
        canvas.delete(det_box)
        det_box = None
    if det_text:
        canvas.delete(det_text)
        det_text = None

# ---------------------------
# BILGI ALANI
# ---------------------------
status_var = tk.StringVar(value="Sistem hazir. 'Gorevi Baslat' butonuna basin.")
count_var = tk.StringVar(value="Toplanan atik: 0")

panel = tk.Frame(root, bg="#06283D")
panel.pack(fill="both", expand=True)

status_label = tk.Label(panel, textvariable=status_var, bg="#06283D", fg="white", font=("Arial", 15, "bold"))
status_label.pack(pady=(12, 4))

count_label = tk.Label(panel, textvariable=count_var, bg="#06283D", fg="#FACC15", font=("Arial", 14, "bold"))
count_label.pack()

# ---------------------------
# ANIMASYON DURUMU
# ---------------------------
running = False
time_tick = 0.0
state = "idle"
state_timer = 0
current_index = 0
collected_count = 0

def animate_bubbles():
    for b in bubbles:
        b["y"] -= b["speed"]
        if b["y"] < 30:
            b["y"] = random.randint(500, 560)
            b["x"] = random.randint(40, W-40)
        r = b["r"]
        canvas.coords(b["id"], b["x"]-r, b["y"]-r, b["x"]+r, b["y"]+r)

def update_floating_objects():
    global time_tick
    for obj in objects:
        if obj["collected"]:
            continue
        if robot["carry"] is obj:
            cx, cy = claw_center()
            move_object_to(obj, cx+26, cy)
        else:
            offset = math.sin(time_tick + obj["phase"]) * 4
            move_object_to(obj, obj["x"], obj["y0"] + offset)

def start_demo():
    global running, state, current_index, collected_count, state_timer
    if running:
        return
    running = True
    state = "move"
    current_index = 0
    collected_count = 0
    state_timer = 0
    start_btn.config(state="disabled")
    status_var.set("Robot hedef bolgeye ilerliyor...")
    animate()

def animate():
    global time_tick, state, state_timer, current_index, collected_count

    if not running:
        return

    time_tick += 0.12
    animate_bubbles()
    update_floating_objects()

    if current_index >= len(plastic_targets):
        state = "done"

    if state == "move":
        target = plastic_targets[current_index]
        target_x = target["x"] - 180

        if robot["x"] < target_x:
            robot["x"] += 4
            status_var.set("Robot hedef bolgeye ilerliyor...")
        else:
            show_detection(target, "red", f"{target['name']} tespit edildi")
            status_var.set(f"PLASTIK ATIK TESPIT EDILDI: {target['name']}")
            state = "pause_detect"
            state_timer = 25

    elif state == "pause_detect":
        state_timer -= 1
        if state_timer <= 0:
            status_var.set("Robot kolu uzatiliyor...")
            state = "extend"

    elif state == "extend":
        target = plastic_targets[current_index]
        desired = max(70, (target["x"] - (robot["x"] + 70)) + 10)
        if robot["arm_len"] < desired:
            robot["arm_len"] += 6
        else:
            robot["carry"] = target
            status_var.set("Atik yakalandi. Hazneye cekiliyor...")
            state = "retract"

    elif state == "retract":
        if robot["arm_len"] > 70:
            robot["arm_len"] -= 6
        else:
            state = "store"
            state_timer = 18
            status_var.set("Atik toplama haznesine aktariliyor...")

    elif state == "store":
        if state_timer == 18 and robot["carry"] is not None:
            obj = robot["carry"]
            for item in obj["ids"]:
                canvas.delete(item)
            obj["collected"] = True
            robot["carry"] = None
            hide_detection()
            collected_count += 1
            count_var.set(f"Toplanan atik: {collected_count}")
        state_timer -= 1
        if state_timer <= 0:
            current_index += 1
            if current_index < len(plastic_targets):
                state = "move"
                status_var.set("Bir sonraki plastik atiga gidiliyor...")
            else:
                state = "done"

    elif state == "done":
        status_var.set("Gorev tamamlandi: Tum plastik atiklar toplandi.")
        start_btn.config(state="normal")
        return

    update_robot_visual()
    root.after(30, animate)

start_btn = tk.Button(
    panel,
    text="Gorevi Baslat",
    command=start_demo,
    bg="#FACC15",
    fg="black",
    font=("Arial", 14, "bold"),
    padx=18,
    pady=8
)
start_btn.pack(pady=12)

update_robot_visual()
root.mainloop()

