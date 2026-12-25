"""Block diagrams. Every function draws one figure and returns it."""
from math import cos, pi, sin

import numpy as np

from style import *


# ---------------------------------------------------------------- Chapter 1
def conveyor():
    fig, ax = canvas(32)
    w, gap, x0, y, h = 16.2, 4.25, 0.55, 11.5, 11
    border = x0 + 3 * (w + gap) + w / 2
    area(ax, 0, 0, border - 0.5, 32, "may take its time", "blue")
    area(ax, border + 0.5, 0, 140 - border - 0.5, 32, "strict clock", "orange")
    stations = [("Operator\npanel", "blue", "a click"), ("Adapter", "blue", "a checked\ntarget"),
                ("Controller,\nplanner", "blue", "a list of\n125 points"), ("Buffer", "violet", "points\nin stock"),
                ("Real-time\nloop", "orange", "one setpoint\nper cycle"), ("Hardware\nlayer", "orange", "a network\nmessage"),
                ("Drives\nand arm", "aqua", "motion")]
    for i, (name, kind, what) in enumerate(stations):
        x = x0 + i * (w + gap)
        if name == "Buffer":
            box(ax, x, y, w, h, "", kind)
            text(ax, x + w / 2, y + 7.8, name, 8.5, INK, zorder=5)
            for k in range(6):
                rect(ax, x + 1.75 + k * 2.15, y + 2.2, 1.8, 2.8, VIOLET if k > 1 else "white", VIOLET, 0.6, 5)
        else:
            box(ax, x, y, w, h, name, kind)
        text(ax, x + w / 2, y - 1.7, what, 7.3, va="top")
        if i:
            arrow(ax, (x - gap + 0.35, y + 7.7), (x - 0.35, y + 7.7), INK)
            arrow(ax, (x - 0.35, y + 3.3), (x - gap + 0.35, y + 3.3), LINE)
    return fig


# ---------------------------------------------------------------- Chapter 3
def vmodel():
    fig, ax = canvas(60, 0.95)
    W, w, h, step, dy = 133, 33, 8.6, 7.4, 14
    left = ["Requirements", "Architecture", "Components", "Code"]
    right = ["Acceptance test", "System test", "Integration test", "Unit test"]
    ask = ["Is it what we wanted?", "Does the whole thing work?", "Do the parts fit together?", "Is it right?"]
    text(ax, 1 + w / 2, 57.5, "Decide", 9, INK, weight="bold")
    text(ax, W - 1 - w / 2, 57.5, "Check", 9, INK, weight="bold")
    for i in range(4):
        x, y = 1 + i * step, 45 - i * dy
        xr = W - x - w
        box(ax, x, y, w, h, left[i], "blue")
        box(ax, xr, y, w, h, right[i], "aqua")
        ax.plot([x + w + 1, xr - 1], [y + h / 2] * 2, color=LINE, lw=0.9, ls=(0, (4, 3)), zorder=1)
        text(ax, W / 2, y + h / 2 + 2, ask[i], 7.8)
        if i < 3:
            arrow(ax, (x + w / 2 + step / 2, y - 0.4), (x + w / 2 + step / 2, y - dy + h + 0.4), INK2)
            arrow(ax, (xr + w / 2 - step / 2, y - dy + h + 0.4), (xr + w / 2 - step / 2, y - 0.4), INK2)
    return fig


def layers():
    fig, ax = canvas(74, 0.92)
    x0, w = 10, 108.8
    rows = [("Presentation", "blue", ["Operator panel", "Adapter"]),
            ("Control", "blue", ["RobotController", "TrajectoryPlanner", "KinematicSolver", "StateData"]),
            ("Real-time", "orange", ["TrajectoryQueue", "MotionManager"]),
            ("Hardware", "orange", ["MasterHardware-\nInterface", "Internal-\nSimulation", "UdpInterface", "EthercatInterface"])]
    h, gap = 15.2, 1.8
    for i, (name, kind, modules) in enumerate(rows):
        y = 74 - (i + 1) * h - i * gap
        area(ax, x0, y, w, h, name, kind)
        m = 2.4
        bw = (w - m * (len(modules) + 1)) / len(modules) if len(modules) > 2 else 34
        for k, module in enumerate(modules):
            box(ax, x0 + m + k * (bw + m), y + 1.8, bw, 7.6, module, kind, 7.8)
    box(ax, x0, 0.6, w, 5.6, "Drives, motors, encoders", "gray", 8)
    arrow(ax, (4.6, 71), (4.6, 3.4), INK)
    text(ax, 1.9, 37, "orders", 8, INK, rotation=90)
    arrow(ax, (124.2, 3.4), (124.2, 71), LINE)
    text(ax, 127, 37, "reports", 8, INK2, rotation=90)
    return fig


def chaos():
    fig, ax = canvas(64, 0.85)
    nodes = {"React page": (1, 53), "Recipe service": (44, 54.5), "Dashboard": (91, 52), "Kafka": (20, 38),
             "Redis": (69, 40), "ROS 3-Ready": (0.6, 21), "Blockchain": (45, 25), "Heater": (93, 26),
             "Valve driver": (18, 3), "Temperature\nsensor": (92, 5), "/legacy-core/": (54, 2)}
    w, h = 25.5, 7.6
    edges = [("React page", "Valve driver"), ("React page", "Kafka"), ("React page", "Redis"), ("Recipe service", "Kafka"),
             ("Recipe service", "Valve driver"), ("Recipe service", "Temperature\nsensor"), ("Dashboard", "Valve driver"),
             ("Dashboard", "Redis"), ("Dashboard", "/legacy-core/"), ("Kafka", "Blockchain"), ("Kafka", "ROS 3-Ready"),
             ("Kafka", "Heater"), ("Redis", "ROS 3-Ready"), ("Redis", "Heater"), ("ROS 3-Ready", "/legacy-core/"),
             ("ROS 3-Ready", "Temperature\nsensor"), ("Blockchain", "Valve driver"), ("Blockchain", "Dashboard"),
             ("Heater", "/legacy-core/"), ("Valve driver", "/legacy-core/"), ("Temperature\nsensor", "Kafka"),
             ("Temperature\nsensor", "Blockchain"), ("/legacy-core/", "React page")]

    def edge_point(name, towards):
        (x, y), (tx, ty) = nodes[name], nodes[towards]
        cx, cy, dx, dy = x + w / 2, y + h / 2, tx - x, ty - y
        k = min((w / 2 + 0.4) / abs(dx) if dx else 9, (h / 2 + 0.4) / abs(dy) if dy else 9)
        return cx + dx * k, cy + dy * k

    for i, (a, b) in enumerate(edges):
        arrow(ax, edge_point(a, b), edge_point(b, a), RED, 0.9, rad=0.10 * (-1) ** i, head=1.9, z=2)
    for name, (x, y) in nodes.items():
        box(ax, x, y, w, h, name, "white", 8)
    return fig


# ---------------------------------------------------------------- Chapter 4
def _axes(ax, x, y, label, at, note="", down=False, length=8.0, zdx=1.7):
    """A frame seen from the side: X in red, Z in blue."""
    zx, zy = (0, -length) if down else (0, length)
    arrow(ax, (x, y), (x + length, y), RED, 1.5, head=2.0, z=8)
    arrow(ax, (x, y), (x + zx, y + zy), BLUE, 1.5, head=2.0, z=8)
    text(ax, x + length - 0.6, y + 2.0, "X", 7, zorder=9)
    text(ax, x + zdx, y + zy + (1.2 if down else -0.8), "Z", 7, zorder=9)
    dot(ax, x, y, 0.75, INK, z=9)
    text(ax, *at, label, 8.5, INK, ha="left", weight="bold", zorder=9)
    text(ax, at[0], at[1] - 3.4, note, 7.3, ha="left", zorder=9)


def frames():
    fig, ax = canvas(74, 0.95)
    ax.plot([0, 133], [7, 7], color=LINE, lw=1)
    for x in range(1, 133, 4):
        ax.plot([x, x - 1.6], [7, 5.2], color=LINE, lw=0.6)
    # table with a plate
    rect(ax, 72, 21, 52, 2.6, "#d9d9d9", LINE)
    rect(ax, 76, 7, 2.4, 14, "#d9d9d9", LINE)
    rect(ax, 117.5, 7, 2.4, 14, "#d9d9d9", LINE)
    rect(ax, 88, 23.6, 30, 2.6, "#f7dfa6", "#b98a1d")
    # arm
    rect(ax, 25.5, 7, 13, 3.2, "#b8c2cc", "#66727f")
    links(ax, [(32, 12), (32, 30), (52, 60), (91, 58)], 5.2)
    links(ax, [(91, 58), (91, 49)], 4.0, joint=False)
    # gripper
    rect(ax, 87.4, 44.4, 7.2, 2.2, "#66727f", z=6)
    rect(ax, 88.4, 35.5, 1.5, 9, "#66727f", z=6)
    rect(ax, 92.1, 35.5, 1.5, 9, "#66727f", z=6)
    _axes(ax, 6, 7, "World", (2.5, 21), "the cell")
    _axes(ax, 32, 7, "Robot base", (43, 15.5), "the foot of the arm")
    _axes(ax, 72, 23.6, "User frame", (47.5, 34), "moves with the table")
    _axes(ax, 91, 47, "Flange", (101.5, 48), "what the arm positions", down=True, length=7, zdx=4.6)
    _axes(ax, 91, 34.8, "TCP", (101.5, 35.8), "what does the work", down=True, length=7)
    return fig


def gimbal():
    fig, ax = canvas(60, 0.9)
    ROLL, PITCH, YAW = ORANGE, AQUA, BLUE

    def view(p):
        x, y, z = p
        return np.array([0.93 * x + 0.50 * y, -0.20 * x + 0.36 * y + 0.97 * z])

    def ring(c, u, v, color, r=5.2, start=-1.15 * pi, end=0.55 * pi, sign=1):
        a = np.linspace(start, end, 60) * sign
        pts = np.array([c + view(r * (cos(t) * u + sin(t) * v)) for t in a])
        ax.plot(pts[:, 0], pts[:, 1], color=color, lw=1.6, zorder=5)
        arrow(ax, pts[-4], pts[-1] + (pts[-1] - pts[-4]) * 0.35, color, 1.6, head=2.4, z=6)

    def plane(c, nose, wing, up, s=11):
        """A paper plane that shows where the tool points."""
        n, w, u = nose * s, wing * s * 0.55, up * s
        for side, shade in ((1, "#c9d2dc"), (-1, "#aeb9c5")):
            pts = [c + view(n), c + view(-0.75 * n + side * w), c + view(-0.55 * n)]
            ax.add_patch(plt.Polygon(pts, fc=shade, ec="#66727f", lw=0.8, zorder=3))
        pts = [c + view(n), c + view(-0.55 * n), c + view(-0.62 * n - 0.32 * u)]
        ax.add_patch(plt.Polygon(pts, fc="#8d9aa8", ec="#66727f", lw=0.8, zorder=2.5))

    X, Y, Z = np.eye(3)
    for cx, title, locked in ((31, "Pitch 0\u00b0: three axes", False), (95, "Pitch 90\u00b0: two axes on one line", True)):
        c = np.array([cx, 25.0])
        nose, up = (-Z, X) if locked else (X, Z)
        text(ax, cx, 57.5, title, 8.5, INK, weight="bold")
        plane(c, nose, Y, up)
        for axis, color, length in ((Z, YAW, 22), (Y, PITCH, 22), (nose, ROLL, 22)):
            ax.plot(*zip(c + view(-axis * 13 if axis is not nose or not locked else axis * 0), c + view(axis * length)), color=color, lw=1.3, zorder=2)
        ring(c + view(Z * 19), X, Y, YAW)
        ring(c + view(Y * 19), Z, X, PITCH)
        ring(c + view(nose * 19), *((Y, Z) if not locked else (Y, X)), ROLL)
        text(ax, *(c + view(Z * 19) + (10.5, 1.5)), "yaw", 8.5, INK)
        text(ax, *(c + view(Y * 19) + (9.8, 0.5)), "pitch", 8.5, INK)
        text(ax, *(c + view(nose * 19) + ((8.6, -3.4) if not locked else (10.5, 0))), "roll", 8.5, INK)
    return fig


def frame_chain():
    fig, ax = canvas(56, 0.85)
    w, h = 25, 9.5
    pos = {"Robot base": (0.6, 23), "User frame": (47, 44.5), "TCP": (93.4, 23), "Flange": (47, 1.6)}
    for name, (x, y) in pos.items():
        box(ax, x, y, w, h, name, "violet" if name == "Flange" else "white", 9, bold=True)
    arrow(ax, (13, 33), (46.4, 49.2), BLUE, 1.6, head=2.8, rad=-0.18)
    arrow(ax, (72.6, 49.2), (106, 33), BLUE, 1.6, head=2.8, rad=-0.18)
    arrow(ax, (13, 22.5), (46.4, 6.3), VIOLET, 1.6, head=2.8, rad=0.18, dashed=True)
    arrow(ax, (72.6, 6.3), (106, 22.5), AQUA, 1.6, head=2.8, rad=0.18)
    for x, y, name, value in ((20, 53, "where the table stands", "(0.60, \u22120.20, 0.10), turned by 90\u00b0"),
                              (101, 53, "the start point on the table", "(0.10, 0.05, 0)"),
                              (19, 7, "what the arm must do", "unknown"), (100.5, 7, "the length of the gripper", "0.15")):
        text(ax, x, y, name, 8.3, INK)
        text(ax, x, y - 3.5, value, 7.5)
    return fig


# ---------------------------------------------------------------- Chapter 6
def cabinet():
    fig, ax = canvas(80)
    ax.add_patch(FancyBboxPatch((28, 20), 84, 57, boxstyle="round,pad=2", fc="#f7f7f7", ec=LINE, lw=1.2, zorder=0))
    text(ax, 29, 76.2, "Controller cabinet", 8.5, INK2, ha="left", weight="bold")
    box(ax, 30, 59, 37, 12.5, "Industrial computer", "blue", sub="panel, planning, setpoints")
    box(ax, 73, 59, 37, 12.5, "I/O modules", "aqua", sub="inputs and outputs")
    ax.plot([34, 110], [53, 53], color=ORANGE, lw=2.4, zorder=2)
    text(ax, 32.5, 50.6, "fieldbus", 8, INK, ha="left")
    for x in (48.5, 91.5):
        ax.plot([x, x], [59, 53], color=ORANGE, lw=1.6, zorder=2)
    box(ax, 30, 25, 22, 18, "Safety\ncontroller", "red")
    for i in range(6):
        x = 57 + i * 9.1
        box(ax, x, 25, 7.9, 22, "", "aqua")
        text(ax, x + 3.95, 40, f"Drive\n{i + 1}", 7.6, INK, zorder=6)
        ax.plot([x + 3.95] * 2, [47, 53], color=ORANGE, lw=1.6, zorder=2)
        ax.plot([x + 3.95] * 2, [25, 13], color=AQUA, lw=1.4, zorder=2)
        ax.add_patch(Circle((x + 3.95, 10), 3.2, fc=KIND["aqua"][1], ec=AQUA, lw=1, zorder=3))
        text(ax, x + 3.95, 10, "M", 7.6, INK, zorder=6)
        dot(ax, x + 3.95, 30, 0.9, RED, z=7)
    ax.plot([52, 57 + 5 * 9.1 + 3.95], [30, 30], color=RED, lw=1.6, zorder=6)
    text(ax, 41, 21.8, "cuts the torque", 7.5)
    text(ax, 83.7, 3.6, "motors and brakes in the arm", 8, INK)
    for y, name in ((47, "Emergency\nstop"), (33.5, "Fence door"), (20, "Light\ncurtain")):
        box(ax, 0.6, y, 19.5, 10, name, "red", 8)
        path(ax, [(20.6, y + 5), (24, y + 5), (24, 34)], RED, 1.2)
    ax.plot([24, 29.6], [34, 34], color=RED, lw=1.2, zorder=2)
    box(ax, 119, 59, 20.4, 12.5, "Grippers,\nsensors", "gray", 8)
    arrow(ax, (110.4, 65.2), (118.6, 65.2), INK2, both=True)
    return fig


def blackboard():
    fig, ax = canvas(50)
    names = ["Operator panel", "Controller", "Planner", "Diagnostics"]
    w, h = 25, 9
    for x0, title in ((0, "Everyone asks everyone"), (74, "One shared state")):
        text(ax, x0 + 33, 47.5, title, 8.5, INK, weight="bold")
        c = [(x0 + 0.6, 33), (x0 + 40.4, 33), (x0 + 0.6, 1), (x0 + 40.4, 1)]
        for (x, y), name in zip(c, names):
            box(ax, x, y, w, h, name, "blue")
        mid = [(x + w / 2, y + h / 2) for x, y in c]
        if x0 == 0:
            arrow(ax, (x0 + 26.2, 37.5), (x0 + 39.8, 37.5), RED, 1.2, both=True)
            arrow(ax, (x0 + 26.2, 5.5), (x0 + 39.8, 5.5), RED, 1.2, both=True)
            arrow(ax, (mid[0][0], 32.4), (mid[2][0], 10.6), RED, 1.2, both=True)
            arrow(ax, (mid[1][0], 32.4), (mid[3][0], 10.6), RED, 1.2, both=True)
            arrow(ax, (x0 + 21.5, 32.4), (x0 + 44.5, 10.6), RED, 1.2, both=True)
            arrow(ax, (x0 + 44.5, 32.4), (x0 + 21.5, 10.6), RED, 1.2, both=True)
        else:
            box(ax, x0 + 20.5, 16.5, 25, 9, "StateData", "violet", 9, bold=True)
            for a, b in (((x0 + 17, 32.4), (x0 + 26, 26.1)), ((x0 + 49, 32.4), (x0 + 40, 26.1)),
                         ((x0 + 17, 10.6), (x0 + 26, 15.9)), ((x0 + 49, 10.6), (x0 + 40, 15.9))):
                arrow(ax, a, b, INK2, 1.2, both=True)
    return fig


# ---------------------------------------------------------------- Chapter 7
def _queue(ax, x, y, filled, n=6, color=VIOLET, flip=False, cell=2.5, h=5.2):
    for k in range(n):
        on = k >= n - filled if not flip else k < filled
        rect(ax, x + k * (cell + 0.45), y, cell, h, color if on else "white", color, 0.8, 5)
    return x + n * (cell + 0.45) - 0.45


def rdt_map():
    fig, ax = canvas(84)
    area(ax, 0, 0, 86, 84, "Non-real-time: may take its time", "blue")
    area(ax, 88, 0, 52, 84, "Real-time: strict clock", "orange")
    box(ax, 3, 63, 27, 11, "Operator panel", "blue")
    box(ax, 3, 43, 27, 11, "Adapter", "blue")
    box(ax, 3, 21, 27, 11, "StateData", "blue", sub="the shared state")
    box(ax, 41, 43, 32, 11, "RobotController", "blue")
    box(ax, 41, 21, 32, 11, "TrajectoryPlanner", "blue")
    box(ax, 32.5, 3.5, 23.5, 9, "KinematicSolver", "blue", 7.6)
    box(ax, 58.5, 3.5, 23.5, 9, "Interpolator", "blue", 7.6)
    arrow(ax, (16.5, 62.6), (16.5, 54.4), INK2, both=True)
    arrow(ax, (30.4, 50.5), (40.6, 50.5), INK)
    text(ax, 35.5, 52.6, "target", 7.3)
    arrow(ax, (16.5, 32.4), (16.5, 42.6), LINE)
    text(ax, 11.5, 37.5, "reads", 7.3)
    arrow(ax, (43, 42.6), (30.4, 29), LINE)
    text(ax, 33.2, 37.7, "writes", 7.3)
    arrow(ax, (57, 42.6), (57, 32.4), INK2, both=True)
    text(ax, 65, 37.5, "next points?", 7.3)
    arrow(ax, (50, 20.6), (45, 12.9), INK2, both=True)
    arrow(ax, (64, 20.6), (69, 12.9), INK2, both=True)
    # the two queues across the border
    end = _queue(ax, 78.7, 48, 4)
    arrow(ax, (73.4, 50.6), (78.2, 50.6), INK)
    arrow(ax, (end + 0.5, 50.6), (101.6, 50.6), INK)
    text(ax, 87, 55.6, "TrajectoryQueue", 7.6, INK)
    _queue(ax, 78.7, 37.2, 2, flip=True, color=LINE)
    path(ax, [(108, 42.6), (108, 39.8), (end + 0.5, 39.8)], LINE, 1.1, head=True)
    path(ax, [(78.2, 39.8), (70, 39.8), (70, 42.6)], LINE, 1.1, head=True)
    text(ax, 87, 34.6, "reports", 7.6, INK)
    box(ax, 102, 43, 34, 11, "MotionManager", "orange", sub="the loop")
    box(ax, 102, 21, 34, 11, "MasterHardware-\nInterface", "orange", 8.2)
    arrow(ax, (119, 42.6), (119, 32.4), INK2, both=True)
    for i, name in enumerate(("Simulation", "UDP", "EtherCAT")):
        x = 91 + i * 16
        box(ax, x, 3.5, 15, 9, name, "orange", 7.6)
        arrow(ax, (112 + i * 7, 20.6), (x + 7.5, 12.9), INK2, both=True)
    return fig


def rt_cycle():
    fig, ax = canvas(38)
    y, h = 12, 11
    arrow(ax, (2, 8), (139, 8), INK2, 1.2)
    text(ax, 138, 4.6, "time", 7.5, ha="right")
    for x, s in ((8, "tick"), (124, "next tick")):
        ax.plot([x, x], [6, 27], color=INK, lw=1.4, zorder=6)
        text(ax, x, 3.6, s, 8, INK)
    rect(ax, 8, y, 5, h, "#ffffff", LINE, 0.6, 2, hatch="////")
    text(ax, 8.5, 29.6, "wake-up delay", 7.5, ha="left")
    ax.plot([10.5, 10.5], [28, y + h + 0.6], color=LINE, lw=0.7)
    x = 13.4
    for w, s in ((17, "1  read the\nposition"), (20, "2  take and\ncheck a point"), (12.5, "3  send"), (12.5, "4  report")):
        box(ax, x, y, w, h, s, "orange", 8, r=0.8)
        x += w + 0.4
    box(ax, x, y, 124 - x - 0.4, h, "5  sleep: time for everyone else", "gray", 8, r=0.8, dashed=True)
    ax.plot([13.4, 13.4, x - 0.4, x - 0.4], [32, 33.4, 33.4, 32], color=INK2, lw=0.9)
    text(ax, (13.4 + x) / 2 + 6, 36, "must fit into the cycle, even on the worst day", 8, INK)
    return fig


# ---------------------------------------------------------------- Chapter 8
def cascade():
    fig, ax = canvas(52)
    y, h = 32, 13
    w, pitch = 22.8, 34.1
    blocks = [("Position loop", "1\u20134 kHz", "orange"), ("Speed loop", "4\u20138 kHz", "orange"),
              ("Current loop", "16\u201332 kHz", "orange"), ("Motor", "with encoder", "aqua")]
    for i, (name, rate, kind) in enumerate(blocks):
        box(ax, 14.7 + i * pitch, y, w, h, name, kind, sub=rate)
    arrow(ax, (1, y + h / 2), (14.2, y + h / 2), INK)
    text(ax, 7, y + h / 2 + 5.6, "position\nsetpoint", 7.6)
    for i, s in enumerate(("speed", "current", "voltage")):
        x = 14.7 + i * pitch + w
        arrow(ax, (x + 0.5, y + h / 2), (x + pitch - w - 0.5, y + h / 2), INK)
        text(ax, x + (pitch - w) / 2, y + h / 2 + 3, s, 7.6)
    for i, (x, s) in enumerate(((94.3, "measured current"), (60.2, "measured speed"), (26.1, "measured position"))):
        yb = 23 - i * 8.6
        xm = 121.5 + i * 6.7
        path(ax, [(xm, y - 0.4), (xm, yb), (x, yb), (x, y - 0.4)], LINE, 1.1, head=True)
        text(ax, (xm + x) / 2, yb + 2, s, 7.6)
    return fig


def ethercat():
    fig, ax = canvas(46)
    box(ax, 0.6, 8, 23, 17, "Controller", "orange", 9)
    xs = [37 + i * 17.6 for i in range(6)]
    ax.plot([23.6, xs[-1] + 6], [20, 20], color=INK, lw=1.3, zorder=1)
    ax.plot([23.6, xs[-1] + 6], [13, 13], color=LINE, lw=1.3, zorder=1)
    arrow(ax, (27, 20), (32, 20), INK, 1.3)
    arrow(ax, (32, 13), (27, 13), LINE, 1.3)
    for i, x in enumerate(xs):
        box(ax, x, 8, 12, 17, f"Drive\n{i + 1}", "aqua", 8)
    # the frame on its way past drive 4
    fx, fy, c = 66, 31.5, 9.4
    for k in range(6):
        done = k < 3
        rect(ax, fx + k * c, fy, c - 0.5, 6, KIND["aqua" if done else "orange"][1], AQUA if done else ORANGE, 1, 4)
        text(ax, fx + k * c + c / 2 - 0.25, fy + 3, str(k + 1), 8, INK, zorder=6)
    arrow(ax, (fx + 6 * c + 0.6, fy + 3), (fx + 6 * c + 7, fy + 3), INK, 1.4)
    ax.plot([xs[3] + 6] * 2, [25.6, fy - 0.6], color=INK2, lw=0.8, ls=(0, (2, 2)))
    text(ax, fx + 1.5 * c, fy + 9.8, "positions,\nalready filled in", 7.6)
    text(ax, fx + 4.5 * c, fy + 9.8, "setpoints,\nstill to be delivered", 7.6)
    text(ax, 40, fy + 3, "one frame,\nright now at drive 4:", 8, INK)
    text(ax, 36, 3.6, "and back through the same cable", 7.6, ha="left")
    return fig


def cia402():
    fig, ax = canvas(54)
    w, gap, y, h = 26.4, 11.2, 34, 11
    names = [("Switch on\ndisabled", "waits"), ("Ready to\nswitch on", "power may come"), ("Switched on", "power, but no torque"), ("Operation\nenabled", "brake open, axis moves")]
    for i, (name, what) in enumerate(names):
        x = 0.5 + i * (w + gap)
        box(ax, x, y, w, h, name, "aqua" if i == 3 else "white", 8.5)
        text(ax, x + w / 2, y - 3.4, what, 7.4, va="baseline")
        if i < 3:
            arrow(ax, (x + w + 0.5, y + h / 2), (x + w + gap - 0.5, y + h / 2), INK, 1.3)
            text(ax, x + w + gap / 2, y + h / 2 + 3, ("0x0006", "0x0007", "0x000F")[i], 7.8, INK)
    ax.plot([9.5, 9.5, 139.4, 139.4], [27.4, 25.6, 25.6, 27.4], color=LINE, lw=0.9)
    box(ax, 56.8, 2, w, 10, "Fault", "red", 9, bold=True)
    arrow(ax, (70, 25.4), (70, 12.6), RED, 1.3)
    text(ax, 72, 19.4, "an error, from any state", 7.8, INK, ha="left")
    path(ax, [(56.4, 7), (4.5, 7), (4.5, y - 0.6)], INK2, 1.2, head=True, z=2)
    text(ax, 31, 9.2, "0x0080  fault reset", 7.8, INK)
    return fig


def hal():
    fig, ax = canvas(56)
    area(ax, 33, 0, 75, 56, "MasterHardwareInterface", "orange")
    box(ax, 0.6, 21, 25, 11, "MotionManager", "orange", sub="the loop")
    ax.plot([26, 44], [26.5, 26.5], color=INK, lw=1.4, zorder=3)
    up, low = (57, 39.5), (57, 13.5)
    ax.plot([44, up[0] - 0.6], [26.5, up[1] - 0.8], color=INK, lw=2.4, zorder=5)
    ax.plot([44, low[0] - 0.6], [26.5, low[1] + 0.8], color=LINE, lw=1.0, ls=(0, (3, 2)), zorder=4)
    for p in ((44, 26.5), up, low):
        dot(ax, *p, 1.1, INK)
    text(ax, 41.5, 31.5, "switch", 7.8)
    for y in (up[1], low[1]):
        ax.plot([57, 66], [y, y], color=INK, lw=1.4, zorder=3)
    box(ax, 66, 34, 38, 11, "InternalSimulation", "blue", sub="always there")
    box(ax, 66, 8, 38, 11, "UdpInterface or\nEthercatInterface", "aqua", 8.2)
    arrow(ax, (85, 33.4), (85, 19.6), VIOLET, 1.4, both=True)
    text(ax, 83, 26.5, "within 0.5\u00b0?", 7.8, INK, ha="right")
    text(ax, 87, 26.5, "checked first", 7.8, ha="left")
    arrow(ax, (104.4, 13.5), (114.6, 13.5), INK, 1.4, both=True)
    box(ax, 115, 8, 24.4, 11, "Drives", "aqua", sub="the real arm")
    return fig


# ---------------------------------------------------------------- Chapter 9
def estop():
    fig, ax = canvas(66)
    y1, y2 = 47, 33
    # the button and its two contacts
    ax.add_patch(plt.matplotlib.patches.Wedge((23, 57), 6.2, 0, 180, fc=RED, ec="#b23233", lw=1, zorder=5))
    rect(ax, 21.6, 28, 2.8, 29, "#d9d9d9", LINE, 0.7, 2)
    text(ax, 31.5, 59, "Emergency stop button", 8.5, INK, ha="left")
    text(ax, 31.5, 55.6, "opens both contacts", 7.3, ha="left")
    for y, s in ((y1, "channel 1"), (y2, "channel 2")):
        ax.plot([4, 17], [y, y], color=INK, lw=1.4, zorder=3)
        ax.plot([17, 29.5], [y, y - 0.9], color=INK, lw=2.2, zorder=6)
        ax.plot([29, 57.6], [y, y], color=INK, lw=1.4, zorder=3)
        dot(ax, 17, y, 0.9, INK)
        dot(ax, 29, y, 0.9, INK)
        text(ax, 43, y + 2.2, s, 7.6)
    ax.plot([4, 4], [y2, y1], color=INK, lw=1.4)
    text(ax, 1.6, 40, "24 V", 7.6, INK, rotation=90)
    box(ax, 58, 28, 24, 24, "Safety relay", "red", 8.8, bold=True, sub="compares both")
    for y in (y1, y2):
        ax.plot([82.4, 99.6], [y, y], color=RED, lw=1.6, zorder=3)
    text(ax, 91, 40, "torque\nallowed", 7.6)
    box(ax, 100, 28, 22, 24, "", "aqua")
    text(ax, 111, 44, "Drives", 8.8, INK, weight="bold", zorder=5)
    text(ax, 111, 37.5, "STO inputs\nA and B", 7.4, zorder=5)
    ax.plot([122.4, 127.4], [40, 40], color=AQUA, lw=1.6, zorder=3)
    ax.add_patch(Circle((132, 40), 4.6, fc=KIND["aqua"][1], ec=AQUA, lw=1, zorder=3))
    text(ax, 132, 40, "M", 8.5, INK, zorder=5)
    rect(ax, 125.5, 24.5, 13, 5.6, "#d9d9d9", LINE, 0.8, 3)
    text(ax, 132, 27.3, "brake", 7.6, INK, zorder=5)
    ax.plot([132, 132], [35.2, 30.3], color=LINE, lw=1.4, zorder=2)
    text(ax, 132, 20.6, "closed by\nsprings", 7.3)
    arrow(ax, (70, 27.4), (70, 13), LINE, 1.1, dashed=True)
    text(ax, 72, 20.2, "for information only", 7.6, ha="left")
    box(ax, 55, 1.6, 30, 11, "Controller", "blue", sub="your software")
    return fig


def safety_distance():
    fig, ax = canvas(56, 0.9)
    ax.plot([0, 126], [12, 12], color=LINE, lw=1)
    # the person
    for (x0, y0), (x1, y1) in (((14, 34), (14, 24)), ((14, 24), (9.5, 12.6)), ((14, 24), (18.5, 12.6)), ((14, 31), (21, 28)), ((14, 31), (9, 25.5))):
        ax.plot([x0, x1], [y0, y1], color=INK2, lw=3.2, zorder=4)
    ax.add_patch(Circle((14, 37.6), 2.9, fc=INK2, ec="none", zorder=4))
    arrow(ax, (6, 45), (24, 45), INK, 1.3)
    text(ax, 15, 48, "1.6 m/s", 8, INK)
    # the light curtain
    rect(ax, 34.6, 12, 2.4, 30, "#f7dfa6", "#b98a1d")
    for y in range(16, 41, 3):
        ax.plot([35.8], [y], "o", color=RED, ms=2.6, zorder=6)
    text(ax, 35.8, 45, "light curtain", 8, INK)
    # the robot and the reach of its tool
    rect(ax, 100, 12, 13, 3, "#b8c2cc", "#66727f")
    links(ax, [(106.5, 16.5), (106.5, 27), (97, 42), (84, 34), (84, 29)], 4.0)
    ax.plot([80.5, 80.5], [12, 50], color=RED, lw=1.2, ls=(0, (5, 3)), zorder=2)
    text(ax, 80.5, 52.6, "danger zone begins", 8, INK)
    arrow(ax, (37.4, 21), (80.2, 21), VIOLET, 1.6, both=True, head=2.6)
    text(ax, 59, 24, "0.69 m and more", 8.8, INK, weight="bold")
    # where the time goes
    x, k = 37.4, 42.8 / 430
    for ms, color, name in ((20, YELLOW, ""), (10, RED, ""), (400, AQUA, "the robot stops: 400 ms")):
        rect(ax, x, 4.4, ms * k - 0.3, 3.6, color)
        if name:
            text(ax, x + ms * k / 2, 6.2, name, 7.6, INK, zorder=6)
        x += ms * k
    text(ax, 35.8, 6.2, "sensor and logic: 30 ms", 7.6, INK, ha="right")
    return fig


def risk_graph():
    fig, ax = canvas(66, 0.95)
    xs = (3, 31, 62, 93, 118)
    level = {name: 57 - i * 12.4 for i, name in enumerate("abcde")}
    s1, s2 = 44.6, 19.8
    f = {("S1", "F1"): 50.8, ("S1", "F2"): 38.4, ("S2", "F1"): 26.0, ("S2", "F2"): 13.6}
    ends = {("S1", "F1", "P1"): "a", ("S1", "F1", "P2"): "b", ("S1", "F2", "P1"): "b", ("S1", "F2", "P2"): "c",
            ("S2", "F1", "P1"): "c", ("S2", "F1", "P2"): "d", ("S2", "F2", "P1"): "d", ("S2", "F2", "P2"): "e"}
    start = (xs[0], 32.2)
    ours = ("S2", "F1", "P2")

    def line(a, b, on):
        ax.plot(*zip(a, b), color=VIOLET if on else LINE, lw=2.6 if on else 1.0, zorder=5 if on else 2)

    for s, y in (("S1", s1), ("S2", s2)):
        line(start, (xs[1], y), s == ours[0])
        for g in ("F1", "F2"):
            line((xs[1], y), (xs[2], f[s, g]), (s, g) == ours[:2])
            for p in ("P1", "P2"):
                line((xs[2], f[s, g]), (xs[3], level[ends[s, g, p]]), (s, g, p) == ours)
    tag = lambda x, y, s: text(ax, x, y, s, 7.8, INK, zorder=8, bbox=dict(fc="white", ec="none", pad=1.2))
    tag((xs[0] + xs[1]) / 2, (start[1] + s1) / 2, "minor")
    tag((xs[0] + xs[1]) / 2, (start[1] + s2) / 2, "serious")
    for s, y in (("S1", s1), ("S2", s2)):
        tag((xs[1] + xs[2]) / 2, (y + f[s, "F1"]) / 2, "rarely")
        tag((xs[1] + xs[2]) / 2, (y + f[s, "F2"]) / 2, "often")
    for (s, g, p), name in ends.items():
        tag(xs[2] + 19, f[s, g] + (level[name] - f[s, g]) * 19 / 31, "possible" if p == "P1" else "hardly")
    for name, y in level.items():
        box(ax, xs[3] + 0.4, y - 4.2, 14, 8.4, name, "violet" if name == "d" else "white", 10, bold=True)
    for x, s in ((17, "Injury?"), (46.5, "How often inside?"), (79, "Can you escape?"), (100.4, "Level")):
        text(ax, x, 64, s, 8.3, INK, weight="bold")
    text(ax, 111.5, level["a"], "low", 7.8, ha="left")
    text(ax, 111.5, level["e"], "highest", 7.8, ha="left")
    return fig


# ---------------------------------------------------------------- Chapter 10
def spsc():
    fig, ax = canvas(52, 0.8)
    n, r0, r1 = 16, 9.5, 17.5
    wedge = plt.matplotlib.patches.Wedge

    def ring(cx, cy, first, count, title):
        for k in range(n):
            a1, a0 = 90 - k * 360 / n, 90 - (k + 1) * 360 / n
            on = (k - first) % n < count
            ax.add_patch(wedge((cx, cy), r1, a0 + 1, a1 - 1, width=r1 - r0, fc=VIOLET if on else "white", ec=VIOLET, lw=0.8, zorder=3))
        text(ax, cx, cy + 23.5, title, 8.5, INK, weight="bold")

        def marker(slot, name, who, color, dx=0.0):
            a = np.radians(90 - (slot + 0.5) * 360 / n)
            d = np.array([cos(a), sin(a)])
            arrow(ax, np.array([cx, cy]) + d * 24, np.array([cx, cy]) + d * 18.3, color, 1.8, head=2.8)
            p = np.array([cx, cy]) + d * 27
            text(ax, p[0] + dx, p[1] + 0.8, name, 8.3, INK, weight="bold")
            text(ax, p[0] + dx, p[1] - 2.4, who, 7.3)
        return marker

    m = ring(31, 26, 13, 9, "At work")
    m(13, "head", "reader", ORANGE, -1.5)
    m(6, "tail", "writer", BLUE, 1)
    text(ax, 31, 26, "9 points\nwaiting", 7.8, INK)
    m = ring(88, 26, 13, 15, "Full")
    m(13, "head", "reader", ORANGE, -1.5)
    m(12, "tail", "writer", BLUE, -3)
    text(ax, 88, 26, "one slot\nstays empty", 7.8, INK)
    return fig


def state_machine():
    fig, ax = canvas(52, 0.95)
    w, h, y = 28, 11, 34
    box(ax, 0.6, y, w, h, "Initializing", "white", 9, bold=True)
    box(ax, 52.5, y, w, h, "Idle", "white", 9, bold=True)
    box(ax, 104.4, y, w, h, "Running", "aqua", 9, bold=True)
    box(ax, 52.5, 2, w, h, "Error", "red", 9, bold=True)
    arrow(ax, (29, 39.5), (52, 39.5), INK, 1.4)
    text(ax, 40.5, 41.8, "ready", 8)
    arrow(ax, (81, 42), (104, 42), INK, 1.4)
    text(ax, 92.5, 44.3, "Go", 8)
    arrow(ax, (104, 37), (81, 37), INK, 1.4)
    text(ax, 92.5, 34.6, "done", 8)
    arrow(ax, (62, 33.6), (62, 13.6), RED, 1.4)
    text(ax, 58, 24.5, "fault", 8)
    arrow(ax, (71, 13.6), (71, 33.6), INK, 1.4)
    text(ax, 72.6, 24.5, "acknowledged", 8, ha="left")
    path(ax, [(14.6, 33.6), (14.6, 7.5), (52, 7.5)], RED, 1.4, head=True)
    text(ax, 33, 9.8, "fault", 8)
    path(ax, [(118.4, 33.6), (118.4, 7.5), (81, 7.5)], RED, 1.4, head=True)
    text(ax, 100, 9.8, "fault", 8)
    return fig


# ---------------------------------------------------------------- Chapter 11
def triple_buffer():
    fig, ax = canvas(37, 0.85)
    w, h, gap, y = 10, 11, 1.8, 12
    steps = (("1. The loop writes", (17, 16, 14), None), ("2. The loop swaps", (16, 17, 14), 0), ("3. The reader swaps", (16, 14, 17), 1))
    for i, (title, values, swap) in enumerate(steps):
        x0 = 1.0 + i * 41.7
        text(ax, x0, 33.8, title, 8.5, INK, ha="left", weight="bold")
        for k, (value, kind, who) in enumerate(zip(values, ("orange", "gray", "blue"), ("loop", "between", "reader"))):
            x = x0 + k * (w + gap)
            box(ax, x, y, w, h, "", kind)
            if value == 17:                                      # the value the figure follows
                box(ax, x + 1.6, y + 1.9, w - 3.2, h - 3.8, "", "violet", r=1)
            text(ax, x + w / 2, y + h / 2, str(value), 9.5, INK, weight="bold" if value == 17 else "normal", zorder=6)
            text(ax, x + w / 2, y - 2.6, who, 7.6)
        if swap is not None:
            a, b = x0 + swap * (w + gap) + w / 2, x0 + (swap + 1) * (w + gap) + w / 2
            arrow(ax, (a, y + h + 0.6), (b, y + h + 0.6), VIOLET, 1.4, both=True, rad=-0.45, head=2.2)
    text(ax, 59.5, 3.4, "The number is the cycle in which the value was measured.", 7.6)
    return fig


# ---------------------------------------------------------------- Chapter 12
def test_pyramid():
    fig, ax = canvas(66, 0.85)
    levels = [("Unit tests", "one class", "#cce3fd"), ("Integration tests", "a few modules", "#b6d5f8"),
              ("System tests", "simulated arm", "#9dc8f7"), ("Hardware in\nthe loop", "", "#84b9f3"), ("Real\nrobot", "", "#6aabf1")]
    h, base, cx = 11.6, 78, 54
    slope = base / (6.35 * h)
    for i, (name, what, color) in enumerate(levels):
        y = 2 + i * (h + 0.6)
        b0, b1 = base - slope * i * (h + 0.6), base - slope * (i * (h + 0.6) + h)
        ax.add_patch(plt.Polygon([(cx - b0 / 2, y), (cx + b0 / 2, y), (cx + b1 / 2, y + h), (cx - b1 / 2, y + h)], fc=color, ec="none"))
        text(ax, cx, y + h / 2 + (1.7 if what else 0), name, 8.6, INK, weight="bold")
        text(ax, cx, y + h / 2 - 2.1, what, 7.4, INK)
    arrow(ax, (8, 4), (8, 60), INK2, 1.3)
    text(ax, 4.6, 32, "slower, more expensive", 8, rotation=90)
    ax.plot([97, 99, 99, 97], [2.4, 2.4, 37.6, 37.6], color=INK2, lw=0.9)
    text(ax, 101.5, 20, "on every\nchange", 8, INK, ha="left")
    ax.plot([97, 99, 99, 97], [39.2, 39.2, 62, 62], color=INK2, lw=0.9)
    text(ax, 101.5, 50.6, "before a\nrelease", 8, INK, ha="left")
    return fig


# ---------------------------------------------------------------- Chapter 13
def path_correction():
    fig, ax = canvas(56)
    area(ax, 24, 0, 116, 56, "Real-time loop, once per cycle", "orange")
    y, h = 34, 11
    box(ax, 0.6, y, 19, h, "Queue", "violet")
    box(ax, 31, y, 25, h, "Planned point", "orange", sub="joint angles")
    ax.add_patch(Circle((76, y + h / 2), 3.4, fc="white", ec=INK, lw=1.2, zorder=4))
    text(ax, 76, y + h / 2, "+", 11, INK, zorder=5)
    box(ax, 90, y, 21, h, "Check limits", "orange")
    box(ax, 117, y, 20, h, "Drives", "aqua")
    for a, b in ((20, 30.6), (56.4, 72.2), (79.8, 89.6), (111.4, 116.6)):
        arrow(ax, (a, y + h / 2), (b, y + h / 2), INK, 1.4)
    y = 8
    box(ax, 0.6, y, 19, h, "Seam\nsensor", "aqua")
    box(ax, 28, y, 22, h, "Wait until the\ntorch is there", "orange", 7.8)
    box(ax, 54, y, 17, h, "Limit size\nand rate", "orange", 7.8)
    box(ax, 86, y, 28, h, "Jacobian", "orange", sub="offset to joint angles")
    for a, b in ((20, 27.6), (50.4, 53.6), (71.4, 85.6)):
        arrow(ax, (a, y + h / 2), (b, y + h / 2), INK2, 1.3)
    text(ax, 78.5, y + h / 2 + 2.4, r"$\Delta p$", 9, INK)
    path(ax, [(100, 19.4), (100, 26.5), (76, 26.5), (76, 35.6)], INK2, 1.3, head=True)
    text(ax, 88, 29, r"$\Delta q$", 9, INK)
    return fig
