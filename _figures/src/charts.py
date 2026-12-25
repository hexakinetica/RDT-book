"""Charts and drawings based on calculated numbers. Every function returns one figure."""
from math import atan2, cos, degrees, hypot, pi, radians, sin

import numpy as np
from matplotlib.patches import Arc

import robot
from style import *


def _key(ax, x, y, color, label, line=False, size=8):
    """A small legend entry on a canvas."""
    if line:
        ax.plot([x, x + 5], [y, y], color=color, lw=2)
    else:
        dot(ax, x + 2.5, y, 1.0, color, ring=False)
    text(ax, x + 6.5, y, label, size, INK, ha="left")


# ---------------------------------------------------------------- Chapter 4
def slerp():
    fig, ax = canvas(63, 0.62)
    c, r, half, n = np.array([43.4, 3.0]), 44.0, radians(55), 6
    at = lambda a, k=1.0: c + r * k * np.array([sin(a), cos(a)])
    ax.add_patch(Arc(c, 2 * r, 2 * r, theta1=90 - 57, theta2=90 + 57, color=LINE, lw=1.0))
    ends = at(-half), at(half)
    chord = [ends[0] + (ends[1] - ends[0]) * k / n for k in range(n + 1)]
    turn = [atan2(p[0] - c[0], p[1] - c[1]) for p in chord]
    ax.plot(*zip(*chord), color=ORANGE, lw=2, zorder=3)
    for a in turn:
        ax.plot(*zip(c, at(a)), color=ORANGE, lw=0.7, alpha=0.7, zorder=1)
    for a, b in zip(turn, turn[1:]):
        text(ax, *at((a + b) / 2, 1.085), f"{degrees(b - a):.0f}\u00b0", 7.5)
    for p in chord:
        dot(ax, *p, 1.0, ORANGE)
    for k in range(n + 1):
        dot(ax, *at(-half + 2 * half * k / n), 1.15, BLUE)
    dot(ax, *c, 0.7, INK)
    text(ax, *(ends[0] + (-2.0, -4.2)), "start", 8, INK)
    text(ax, *(ends[1] + (2.0, -4.2)), "end", 8, INK)
    _key(ax, 3, 60.5, BLUE, f"SLERP: every step turns by {degrees(2 * half / n):.0f}\u00b0")
    _key(ax, 3, 56.0, ORANGE, f"mixing the numbers: steps of {degrees(turn[1] - turn[0]):.0f}\u00b0 to {degrees(turn[3] - turn[2]):.0f}\u00b0")
    return fig


# ---------------------------------------------------------------- Chapter 5
L1 = L2 = 0.4                       # the two-link arm of the drawings


def _two_link(q1, q2):
    elbow = np.array([L1 * cos(q1), L1 * sin(q1)])
    return elbow, elbow + [L2 * cos(q1 + q2), L2 * sin(q1 + q2)]


def _foot(ax, x, y):
    ax.add_patch(plt.Polygon([(x - 5, y - 6), (x + 5, y - 6), (x + 2.6, y), (x - 2.6, y)], fc="#b8c2cc", ec="#66727f", lw=0.9, zorder=2))


def ik_elbow():
    fig, ax = canvas(66, 0.95)
    k, o = 56, np.array([32, 17.5])
    to = lambda p: o + k * np.asarray(p)
    target, far = (0.5, 0.2), (0.80, 0.50)
    d = hypot(*target)
    bend = np.arccos((d * d - L1 * L1 - L2 * L2) / (2 * L1 * L2))
    aim = atan2(target[1], target[0])
    inner = atan2(L2 * sin(bend), L1 + L2 * cos(bend))
    a = np.linspace(-0.30, 1.75, 90)
    ax.plot(*zip(*[to((0.8 * cos(t), 0.8 * sin(t))) for t in a]), color=INK2, lw=1.1, ls=(0, (6, 4)))
    text(ax, *(to((0.8 * cos(1.75), 0.8 * sin(1.75))) + (-2.5, 0)), "reach of the\narm: 0.8 m", 7.8, ha="right")
    _foot(ax, *o)
    for q1, q2, alpha in ((aim - inner, bend, 0.45), (aim + inner, -bend, 1.0)):
        elbow, hand = _two_link(q1, q2)
        assert np.allclose(hand, target)
        links(ax, [o, to(elbow), to(hand)], 4.0, alpha=alpha, z=4 if alpha < 1 else 5)
    dot(ax, *to(target), 1.4, VIOLET, z=9)
    text(ax, *(to(_two_link(aim + inner, -bend)[0]) + (-5, 3)), "elbow up", 8.3, INK, ha="right")
    text(ax, *(to(_two_link(aim - inner, bend)[0]) + (4.5, -3.5)), "elbow down", 8.3, INK, ha="left")
    clear = dict(fc="white", ec="none", pad=1.2)
    text(ax, *(to(target) + (4.5, 1.7)), "first target", 8.3, INK, ha="left", weight="bold", bbox=clear, zorder=6)
    text(ax, *(to(target) + (4.5, -2.1)), "two solutions", 7.6, ha="left", bbox=clear, zorder=6)
    p = to(far)
    for s in (1, -1):
        ax.plot([p[0] - 1.6, p[0] + 1.6], [p[1] - 1.6 * s, p[1] + 1.6 * s], color=RED, lw=2.2, zorder=8)
    text(ax, *(p + (4.5, 1.6)), "second target", 8.3, INK, ha="left", weight="bold")
    text(ax, *(p + (4.5, -1.8)), "no solution", 7.6, ha="left")
    return fig


def jacobian():
    fig, ax = canvas(62)
    k = 46
    for x0, title, q in ((12, "Bent: any direction is possible", (radians(68), radians(-88))),
                         (82, "Straight: one direction is gone", (radians(33), 0.0))):
        o = np.array([x0, 12.0])
        elbow, hand = _two_link(*q)
        pe, ph = o + k * elbow, o + k * hand
        text(ax, x0 - 7, 59.5, title, 8.5, INK, ha="left", weight="bold")
        _foot(ax, *o)
        links(ax, [o, pe, ph], 4.0)
        ax.plot(*zip(o, ph), color=LINE, lw=0.8, ls=(0, (3, 2)), zorder=6)
        # the hand moves at right angles to the line from the joint to the hand
        for r, color, name in ((hand, BLUE, "joint 1"), (hand - elbow, ORANGE, "joint 2")):
            v = np.array([-r[1], r[0]]) * 28
            shift = np.array([0.0, 0.0]) if q[1] else (np.array([hand[0], hand[1]]) / 0.8 * (1.5 if color == BLUE else -1.5))
            arrow(ax, ph + shift, ph + shift + v, color, 2.0, head=3.0, z=9)
            tip = ph + shift + v
            if q[1]:
                text(ax, *(tip + (3.0, 1.8)), name, 8.3, INK, ha="left")
            else:
                text(ax, *(tip + ((2.2, 1.6) if color == BLUE else (-2.0, 1.6))), name, 8.3, INK, ha="left" if color == BLUE else "right")
        dot(ax, *ph, 1.3, INK, z=10)
        if not q[1]:
            u = hand / hypot(*hand)
            arrow(ax, ph + u * 4, ph + u * 15, RED, 1.5, dashed=True, head=2.6, z=8)
            text(ax, *(ph + u * 9 + (2.0, -6.4)), "no joint can\ndo this", 7.8, INK, ha="left")
    return fig


def singularities():
    fig, ax = canvas(60)
    k = 38
    wrist = lambda q: robot.chain(q)[1][4]

    def solve(f, lo, hi):
        for _ in range(60):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if f(lo) * f(mid) > 0 else (lo, mid)
        return (lo + hi) / 2

    def straight(q3):                                       # zero if shoulder, elbow and wrist are in line
        p = robot.chain([0, radians(48), q3, 0, 0, 0])[1]
        a, b = p[2] - p[1], p[4] - p[2]
        return a[0] * b[2] - a[2] * b[0]

    above = lambda q3: wrist([0, radians(-28), q3, 0, 0, 0])[0]
    poses = (("Wrist", (0, radians(22), radians(-4), 0, 0, 0), "axes 4 and 6\non one line"),
             ("Elbow", (0, radians(48), solve(straight, radians(-120), radians(-60)), 0, radians(-40), 0), "arm fully\nstretched"),
             ("Shoulder", (0, radians(-28), solve(above, radians(-80), radians(20)), 0, radians(45), 0), "wrist above\naxis 1"))
    for i, (name, q, note) in enumerate(poses):
        o = np.array([10.5 + i * 47.5 + (9 if i == 2 else 0), 6.0])
        p = [o + k * np.array([x, z]) for x, _, z in robot.chain(q)[1]]
        text(ax, 2 + i * 47.5, 57.5, name, 8.8, INK, ha="left", weight="bold")
        text(ax, 2 + i * 47.5, 55.4, note, 7.6, ha="left", va="top")
        rect(ax, o[0] - 5, o[1] - 3, 10, 3, "#b8c2cc", "#66727f", 0.9, 2)
        links(ax, [o, p[1], p[2], p[4], p[5]], 3.8)
        if name == "Wrist":
            u = (p[5] - p[4]) / np.linalg.norm(p[5] - p[4])
            line = (p[4] - u * 21, p[5] + u * 9)
        elif name == "Elbow":
            u = (p[4] - p[1]) / np.linalg.norm(p[4] - p[1])
            line = (p[1] - u * 7, p[4] + u * 9)
        else:
            line = (o + (0, -5), o + (0, 46))
        ax.plot(*zip(*line), color=VIOLET, lw=1.5, ls=(0, (5, 2.5, 1.2, 2.5)), zorder=8)
        dot(ax, *p[4], 1.2, VIOLET, z=9)
    return fig


def lin_ptp():
    fig, ax = canvas(64, 0.75)
    k, o = 88, np.array([10, 16.0])
    move = robot.line_move()
    q0, q1 = move[0], move[-1]
    s = np.linspace(0, 1, 101)
    ptp = np.array([robot.fk(q0 + u * (q1 - q0))[1] for u in s])
    side = 1000 * (ptp[:, 0] - robot.START[0])
    worst = int(np.argmax(np.abs(side)))
    to = lambda p: o + k * np.asarray(p[:2])
    print(f"   PTP leaves the line sideways by up to {side[worst]:.0f} mm, height by {1000 * np.abs(ptp[:, 2] - 0.25).max():.0f} mm")
    ax.add_patch(Circle(o, 7, fc="#d3dbe4", ec="#66727f", lw=1))
    text(ax, *o, "robot", 7.8, INK)
    for q in (q0, q1):
        ax.plot(*zip(o + 7 * (to(robot.fk(q)[1]) - o) / np.linalg.norm(to(robot.fk(q)[1]) - o), to(robot.fk(q)[1])), color=LINE, lw=0.8, ls=(0, (3, 2)))
    ax.plot(*zip(to(robot.START), to(robot.END)), color=BLUE, lw=2.2, zorder=4)
    ax.plot(*zip(*[to(p) for p in ptp]), color=ORANGE, lw=2.2, zorder=4)
    for p, name, dy in ((robot.START, "start", -3.6), (robot.END, "end", 3.6)):
        dot(ax, *to(p), 1.4, INK)
        text(ax, *(to(p) + (0, dy)), name, 8.3, INK)
    mid = to((robot.START + robot.END) / 2)
    text(ax, *(mid + (-2.2, 0)), "LIN", 8.8, INK, ha="right", weight="bold")
    w = to(ptp[worst])
    text(ax, *(w + (2.4, 1.6)), "PTP", 8.8, INK, ha="left", weight="bold")
    text(ax, *(w + (2.4, -3.4)), f"up to {side[worst]:.0f} mm\nbeside the line", 7.8, ha="left")
    text(ax, 1.5, 61.5, "Seen from above", 7.8, ha="left")
    return fig


def joints_lin():
    fig = plt.figure(figsize=(TEXT_WIDTH * 0.9 * MM, 66 * MM))
    ax = plot(fig, 12, 9.5, 94, 50)
    q = np.degrees(robot.line_move())
    t = np.arange(len(q)) * robot.DT
    for j, color, name in ((1, BLUE, "Joint 2"), (4, ORANGE, "Joint 5"), (0, AQUA, "Joints 1 and 6"), (3, YELLOW, "Joint 4"), (2, MAGENTA, "Joint 3")):
        ax.plot(t, q[:, j], color=color, lw=2)
        ax.plot(t[-1], q[-1, j], "o", color=color, ms=4.5, mec="white", mew=0.8, clip_on=False, zorder=5)
        ax.annotate(name, (t[-1], q[-1, j]), xytext=(6, 0), textcoords="offset points", va="center", fontsize=8.3, color=INK)
    ax.set(xlim=(0, 2.5), ylim=(-20, 60), xticks=np.arange(0, 2.6, 0.5), yticks=range(-20, 61, 20))
    ax.set_xlabel("time in s", fontsize=7.8, color=INK2, labelpad=2)
    titled(ax, "Joint angles in degrees")
    return fig


def profiles():
    fig = plt.figure(figsize=(TEXT_WIDTH * MM, 72 * MM))
    d, v, a, jerk = 0.5, robot.V, robot.A, 2.5
    dt = 1e-4
    t = np.arange(-0.1, 2.9, dt)
    trap = np.array([robot.trapezoid(x, d) for x in t])
    tj, total = a / jerk, d / v + v / a + a / jerk
    ta = v / a + tj
    ramp = lambda x: np.interp(x, [0, tj, ta - tj, ta], [0, a, a, 0])
    acc = np.where((t >= 0) & (t <= ta), ramp(t), 0) - np.where((t >= total - ta) & (t <= total), ramp(t - total + ta), 0)
    speed = np.cumsum(acc) * dt
    assert abs(np.sum(speed) * dt - d) < 1e-3 and abs(total - 2.7) < 1e-9
    for col, (title, sp, ac, end) in enumerate((("Trapezoid", trap[:, 1], trap[:, 2], 2.5), ("S-curve", speed, acc, total))):
        x = 10 + col * 69
        top, low = plot(fig, x, 39, 60, 25), plot(fig, x, 8.5, 60, 22)
        for ax, y, color, lim, ticks in ((top, sp * 1000, BLUE, (0, 290), (0, 125, 250)), (low, ac, ORANGE, (-0.65, 0.65), (-0.5, 0, 0.5))):
            ax.plot(t, y, color=color, lw=2)
            ax.set(xlim=(-0.1, 2.9), ylim=lim, yticks=ticks, xticks=(0, 0.5, 1, 1.5, 2, 2.5))
        top.set_xticklabels([])
        top.axvline(end, color=INK2, lw=1.1, ls=(0, (6, 4)))
        top.text(end - 0.07, 268, f"{end:.1f} s", ha="right", va="center", fontsize=8, color=INK2)
        titled(top, title, "speed in mm/s")
        low.set_title("acceleration in m/s\u00b2", loc="right", fontsize=7.5, color=INK2, pad=3)
        low.set_xlabel("time in s", fontsize=7.5, color=INK2, labelpad=1.5)
    return fig


def accuracy():
    fig, ax = canvas(44)
    rng = np.random.default_rng(4)
    cases = (("Accurate", "and repeatable", (0, 0), 0.9), ("Repeatable,", "but not accurate", (4.6, 3.4), 0.9),
             ("Accurate on average,", "but not repeatable", (0, 0), 4.4), ("Neither", "", (-4.2, -3.6), 4.0))
    for i, (a, b, off, spread) in enumerate(cases):
        c = np.array([17.2 + i * 35.2, 27.5])
        for r, fc in ((15, "#f2f2f2"), (10, "white"), (5, "#f2f2f2")):
            ax.add_patch(Circle(c, r, fc=fc, ec=LINE, lw=0.7, zorder=1))
        ax.plot([c[0] - 1.6, c[0] + 1.6], [c[1]] * 2, color=INK, lw=1)
        ax.plot([c[0]] * 2, [c[1] - 1.6, c[1] + 1.6], color=INK, lw=1)
        shots = rng.normal(size=(9, 2))
        shots = (shots - shots.mean(axis=0)) / np.abs(shots - shots.mean(axis=0)).max() * spread * 2.0 + off
        for p in shots:
            dot(ax, *(c + p), 0.85, BLUE, z=5)
        text(ax, c[0], 8.0, a, 8.3, INK, weight="bold")
        text(ax, c[0], 4.2, b, 8.3, INK, weight="bold")
    return fig


def arm_side():
    fig, ax = canvas(72, 0.8)
    k, o = 82, np.array([22, 8.0])
    pts = robot.chain(robot.line_move()[0])[1]
    side = [o + k * np.array([hypot(x, y), z]) for x, y, z in pts]
    base, shoulder, elbow, step, wrist, flange = side[:6]
    ax.plot([4, 108], [o[1] - 3] * 2, color=LINE, lw=0.9)
    rect(ax, o[0] - 5.5, o[1] - 3, 11, 3, "#b8c2cc", "#66727f", 0.9, 2)
    links(ax, [o, shoulder, elbow, wrist, flange], 4.2)
    dot(ax, *flange, 1.2, VIOLET, z=9)

    def length(a, b, off, s, at=0.5, **kw):             # a dimension line beside a link
        a, b = np.asarray(a, float), np.asarray(b, float)
        n = np.array([-(b - a)[1], (b - a)[0]]) / np.linalg.norm(b - a) * off
        ax.plot(*zip(a + n, b + n), color=INK2, lw=0.8, zorder=7)
        for p in (a, b):
            ax.plot(*zip(p + n * 0.75, p + n * 1.2), color=INK2, lw=0.8, zorder=7)
        text(ax, *(a + (b - a) * at + n * 1.5), s, 8, INK, zorder=7, **kw)

    length(o, shoulder, 7, "400", ha="right")
    length(shoulder, elbow, 6, "455", 0.62, ha="right")
    length(elbow, wrist, 6.5, "420", 0.8, ha="left")
    length(wrist, flange, 6, "80", ha="left")
    # angles, drawn from the vertical and from the horizontal
    q = np.radians([48.15, 57.66])
    ax.plot([shoulder[0]] * 2, [shoulder[1], shoulder[1] + 19], color=LINE, lw=0.8, ls=(0, (4, 3)))
    ax.add_patch(Arc(shoulder, 28, 28, theta1=90 - 48.15, theta2=90, color=ORANGE, lw=1.4, zorder=8))
    text(ax, shoulder[0] - 1.4, shoulder[1] + 16, "48.15\u00b0", 8, INK, ha="right", zorder=9)
    ax.plot([elbow[0], elbow[0] + 26], [elbow[1]] * 2, color=LINE, lw=0.8, ls=(0, (4, 3)))
    ax.add_patch(Arc(elbow, 40, 40, theta1=-57.66, theta2=0, color=ORANGE, lw=1.4, zorder=8))
    text(ax, elbow[0] + 25.5, elbow[1] - 9, "57.66\u00b0", 8, INK, zorder=9)
    # where the flange is
    ax.plot([flange[0]] * 2, [flange[1] - 2, o[1] - 3], color=VIOLET, lw=0.9, ls=(0, (3, 2)))
    text(ax, flange[0] + 2, (flange[1] + o[1]) / 2 - 1, "250 up", 8, INK, ha="left")
    arrow(ax, (o[0], 2), (flange[0], 2), VIOLET, 0.9, both=True, head=1.8)
    text(ax, (o[0] + flange[0]) / 2 + 9, 2, "559 ahead", 8, INK, bbox=dict(fc="white", ec="none", pad=1), zorder=9)
    return fig


def singular_speed():
    fig = plt.figure(figsize=(TEXT_WIDTH * 0.85 * MM, 58 * MM))
    angle = np.linspace(0.3, 90, 600)
    plain, damped, reached = [], [], []
    for b in np.radians(angle):
        J = np.array([[-L2 * sin(b), -L2 * sin(b)], [L1 + L2 * cos(b), L2 * cos(b)]])
        hand = np.array([L1 + L2 * cos(b), L2 * sin(b)])
        u = hand / np.linalg.norm(hand)
        v = 0.1 * u
        plain.append(abs(degrees(np.linalg.solve(J, v)[1])))
        dq = J.T @ np.linalg.solve(J @ J.T + 0.05 ** 2 * np.eye(2), v)
        damped.append(abs(degrees(dq[1])))
        reached.append(1000 * (J @ dq) @ u)
    for i, (title, unit) in enumerate((("Elbow joint", "degrees per second"), ("Hand", "mm per second"))):
        ax = plot(fig, 9 + i * 58, 9.5, 47, 39)
        if i == 0:
            ax.plot(angle, plain, color=ORANGE, lw=2)
            ax.plot(angle, damped, color=BLUE, lw=2)
            ax.set(ylim=(0, 400), yticks=(0, 100, 200, 300, 400))
            ax.text(9.5, 330, "exact", fontsize=8, color=INK)
            ax.text(33, 66, "damped", fontsize=8, color=INK)
        else:
            ax.axhline(100, color=ORANGE, lw=2)
            ax.plot(angle, reached, color=BLUE, lw=2)
            ax.set(ylim=(0, 120), yticks=(0, 50, 100))
            ax.text(88, 107, "exact", fontsize=8, color=INK, ha="right")
            ax.text(26, 62, "damped", fontsize=8, color=INK)
        ax.set(xlim=(0, 90), xticks=(0, 30, 60, 90))
        ax.set_xlabel("elbow angle in degrees", fontsize=7.8, color=INK2, labelpad=1.5)
        titled(ax, title, unit)
    return fig


def calibration():
    fig, ax = canvas(64)
    # the table from above
    text(ax, 1, 61.5, "Table", 8.8, INK, ha="left", weight="bold")
    ax.add_patch(plt.Polygon([(5, 9), (40, 11), (38.6, 51), (3.6, 49)], fc="#f2f2f2", ec=LINE, lw=1))
    p0, px, pxy = np.array([5, 9.0]), np.array([36, 10.77]), np.array([13, 41.0])
    x = (px - p0) / np.linalg.norm(px - p0)
    y = np.array([-x[1], x[0]])
    arrow(ax, p0, p0 + x * 17, RED, 1.6, head=2.4)
    arrow(ax, p0, p0 + y * 17, AQUA, 1.6, head=2.4)
    text(ax, *(p0 + x * 17 + (1.6, 2.6)), "X", 8, INK)
    text(ax, *(p0 + y * 17 + (2.8, 0)), "Y", 8, INK)
    for p, s, d in ((p0, "$P_0$", (0, -4.2)), (px, "$P_X$", (0, -4.4)), (pxy, "$P_{XY}$", (6, 0))):
        dot(ax, *p, 1.3, VIOLET, z=9)
        text(ax, *(p + d), s, 8.3, INK)
    # one pin, four tools
    text(ax, 47, 61.5, "Tool", 8.8, INK, ha="left", weight="bold")
    pin = np.array([66.5, 20.0])
    ax.add_patch(plt.Polygon([(60, 5), (73, 5), (68.5, 9), tuple(pin), (64.5, 9)], fc="#b8c2cc", ec="#66727f", lw=0.9, zorder=2))
    for a in (-38, -13, 13, 38):
        u = np.array([sin(radians(a)), cos(radians(a))])
        n = np.array([u[1], -u[0]])
        tip, end = pin + u * 0.6, pin + u * 26
        ax.add_patch(plt.Polygon([tip, tip + u * 7 + n * 1.0, end + n * 1.0, end - n * 1.0, tip + u * 7 - n * 1.0], fc="#d3dbe4", ec="#66727f", lw=0.8, zorder=4))
        ax.add_patch(plt.Polygon([end + n * 3.4, end - n * 3.4, end - n * 3.4 + u * 2.2, end + n * 3.4 + u * 2.2], fc="#8d9aa8", ec="#66727f", lw=0.8, zorder=5))
    dot(ax, *pin, 1.0, VIOLET, z=9)
    text(ax, 80, 15, "one fixed\npoint", 7.6)
    text(ax, 66.5, 53.5, "flange in four poses", 7.6)
    # what tilting is worth
    rng = np.random.default_rng(0)
    tool, tip = np.array([150.0, 0, 0]), np.array([600.0, 0, 200.0])
    tilts, wrong = (5, 10, 20, 30, 45, 60), []
    for tilt in np.radians(tilts):
        err = []
        for _ in range(1500):
            rows, rhs = [], []
            for i in range(4):
                a = pi * i / 2
                r = robot.rot("z", tilt * sin(a)) @ robot.rot("y", tilt * cos(a)) @ robot.DOWN @ robot.rot("x", a * 0.7)
                rows.append(np.c_[r, -np.eye(3)])
                rhs.append(-(tip - r @ tool + rng.normal(0, 0.1, 3)))
            found = np.linalg.lstsq(np.vstack(rows), np.hstack(rhs), rcond=None)[0][:3]
            err.append(np.linalg.norm(found - tool))
        wrong.append(np.median(err))
    print("   tool error by tilt:", dict(zip(tilts, np.round(wrong, 2))))
    chart = plot(fig, 96, 10, 43, 44)
    chart.plot(tilts, wrong, color=BLUE, lw=2)
    chart.plot(tilts, wrong, "o", color=BLUE, ms=5, mec="white", mew=1)
    for x_, y_ in ((5, wrong[0]), (30, wrong[3])):
        chart.annotate(f"{y_:.2f}", (x_, y_), xytext=(6, 5), textcoords="offset points", fontsize=8, color=INK)
    chart.set(xlim=(0, 65), ylim=(0, 0.85), xticks=(0, 20, 40, 60), yticks=(0, 0.2, 0.4, 0.6, 0.8))
    chart.set_xlabel("tilt between the touches, degrees", fontsize=7.8, color=INK2, labelpad=1.5)
    titled(chart, "Error of the tool", "mm")
    return fig


# ---------------------------------------------------------------- Chapter 6
def priority_inversion():
    fig, ax = canvas(78)
    x0, k, h = 24, 8.6, 6.2
    LOCK, RUN, WAIT = VIOLET, "#9dc8f7", "#fde4e4"

    def bars(y, parts):
        for a, b, kind in parts:
            fc, ec = {"run": (RUN, "none"), "lock": (LOCK, "none"), "wait": (WAIT, RED)}[kind]
            rect(ax, x0 + a * k + 0.25, y, (b - a) * k - 0.5, h, fc, ec, 0.8, 3, **({"ls": (0, (3, 2))} if kind == "wait" else {}))

    def panel(y, title, high, medium, low, note):
        text(ax, 0.8, y + 30, title, 8.5, INK, ha="left", weight="bold")
        for i, (name, parts) in enumerate((("High", high), ("Medium", medium), ("Low", low))):
            yy = y + 18.4 - i * 8.6
            text(ax, 21.5, yy + h / 2, name, 8.3, INK, ha="right")
            ax.plot([x0, 139], [yy - 0.9, yy - 0.9], color=GRID, lw=0.7, zorder=0)
            bars(yy, parts)
        for x, yy, s in note:
            text(ax, x0 + x * k, yy + y, s, 7.6, INK, zorder=8)

    panel(41, "Without a cure", [(2, 3, "run"), (3, 10.3, "wait"), (10.3, 12, "lock")], [(4, 9.3, "run")],
          [(0, 1, "run"), (1, 2, "lock"), (3, 4, "lock"), (9.3, 10.3, "lock")],
          [(6.65, 21.5, "waits for the lock"), (6.65, 12.9, "runs, and needs no lock at all"), (6.65, 4.3, "holds the lock, but may not run")])
    panel(4, "With priority inheritance", [(2, 3, "run"), (3, 5, "wait"), (5, 6.7, "lock")], [(6.7, 12, "run")],
          [(0, 1, "run"), (1, 2, "lock"), (3, 5, "lock")],
          [(4, 21.5, "waits"), (9.35, 12.9, "runs later")])
    text(ax, x0 + 5.3 * k, 4 + 4.3, "promoted to High until it lets go", 7.6, INK, ha="left")
    x = 62
    for color, name, ec in ((RUN, "runs", "none"), (LOCK, "runs and holds the lock", "none"), (WAIT, "waits", RED)):
        rect(ax, x, 73.5, 5, 3.2, color, ec, 0.8)
        text(ax, x + 6.5, 75.1, name, 7.6, INK, ha="left")
        x += {"runs": 16, "runs and holds the lock": 41}.get(name, 0)
    arrow(ax, (x0, 2.2), (139.4, 2.2), INK2, 1.0)
    text(ax, 21.5, 2.2, "time", 7.5, ha="right")
    return fig


def schedule_drift():
    fig = plt.figure(figsize=(TEXT_WIDTH * MM, 50 * MM))
    rng = np.random.default_rng(3)
    late = rng.uniform(0, 0.2, 625)                        # every wake-up is a little late, in ms
    t = np.arange(1, 626) * 0.004
    relative = np.cumsum(late)
    print(f"   relative sleep: {relative[-1]:.0f} ms behind after 2.5 s, absolute: never more than {late.max():.2f} ms")
    ax = plot(fig, 10, 9, 96, 33)
    ax.plot(t, relative, color=ORANGE, lw=2)
    ax.plot(t, late, color=BLUE, lw=2)
    ax.set(xlim=(0, 2.5), ylim=(0, 70), yticks=(0, 20, 40, 60), xticks=np.arange(0, 2.6, 0.5))
    ax.set_xlabel("time in s", fontsize=7.8, color=INK2, labelpad=1.5)
    ax.annotate("sleep for 4 ms", (2.5, relative[-1]), xytext=(6, -2), textcoords="offset points", fontsize=8.3, color=INK, va="center", annotation_clip=False)
    ax.annotate("sleep until the next tick", (2.5, 0), xytext=(6, 3), textcoords="offset points", fontsize=8.3, color=INK, va="center", annotation_clip=False)
    titled(ax, "Behind schedule", "ms")
    return fig


def buffer():
    fig = plt.figure(figsize=(TEXT_WIDTH * MM, 78 * MM))
    for i, (stall, title) in enumerate(((0.2, "The planner stalls for 200 ms: nobody notices"), (0.6, "The planner stalls for 600 ms: the queue runs dry"))):
        ax = plot(fig, 10, 47 - i * 37.5, 128, 25)
        trace, dry = robot.buffer_level(0.8, stall)
        t, level = trace.T
        ax.fill_between(t, level, step="post", color=BLUE, alpha=0.12, lw=0)
        ax.step(t, level, where="post", color=BLUE, lw=1.6)
        ax.axvspan(0.8, 0.8 + stall, color="#ededed", lw=0, zorder=0)
        ax.text(0.8 + stall / 2, 31, "planner stalls" if stall > 0.2 else "stall", ha="center", va="center", fontsize=7.8, color=INK2)
        if dry:
            back = t[np.argmax((t > dry) & (level > 0))]
            ax.plot([dry, back], [0, 0], color=RED, lw=4, solid_capstyle="butt", clip_on=False, zorder=6)
            ax.text((dry + back) / 2, 6.5, "empty\n%.0f ms" % (1000 * (back - dry)), fontsize=7.8, color=INK, ha="center", va="center")
            print(f"   dry from {dry} to {back} s")
        ax.set(xlim=(0, 2.9), ylim=(0, 34), yticks=(0, 10, 20, 30), xticks=np.arange(0, 2.9, 0.5))
        titled(ax, title, "points in the buffer")
    ax.set_xlabel("time in s", fontsize=7.8, color=INK2, labelpad=1.5)
    return fig


def blending():
    fig = plt.figure(figsize=(TEXT_WIDTH * MM, 62 * MM))
    d, v, a = 0.3, robot.V, robot.A
    ta, one = v / a, d / v + v / a
    t = np.linspace(0, 2 * one, 3401)
    leg = lambda start: np.array([robot.trapezoid(x - start, d) for x in t])
    first, second, early = leg(0), leg(one), leg(one - ta)
    stop = np.hypot(first[:, 1], second[:, 1])
    flow = np.hypot(first[:, 1], early[:, 1])
    miss = 1000 * np.hypot(d - first[:, 0], early[:, 0]).min()
    print(f"   corner missed by {miss:.1f} mm, blend starts {1000 * v * ta / 2:.1f} mm before it, saves {ta:.1f} s")
    ax = plot(fig, 6, 9, 50, 45)
    ax.set_aspect("equal")
    ax.grid(False)
    ax.spines[["left", "bottom"]].set_visible(False)
    ax.plot([0, 300, 300], [0, 0, 300], color=ORANGE, lw=2)
    ax.plot(first[:, 0] * 1000, early[:, 0] * 1000, color=BLUE, lw=2)
    for p in ((0, 0), (300, 300)):
        ax.plot(*p, "o", color=INK, ms=5, mec="white", mew=1, zorder=5, clip_on=False)
    ax.plot(300, 0, "o", color=ORANGE, ms=5, mec="white", mew=1, zorder=5, clip_on=False)
    ax.annotate("corner, missed\nby %.0f mm" % miss, (285, 14), xytext=(150, 95), fontsize=7.8, color=INK, ha="center", va="center",
                arrowprops=dict(arrowstyle="-", color=INK2, lw=0.7, shrinkA=2, shrinkB=1))
    ax.set(xlim=(-15, 315), ylim=(-15, 315), xticks=(), yticks=())
    titled(ax, "Path")
    ax = plot(fig, 70, 9, 68, 45)
    ax.plot(t, stop * 1000, color=ORANGE, lw=2)
    ax.plot(t[t <= 2 * one - ta], flow[t <= 2 * one - ta] * 1000, color=BLUE, lw=2)
    ax.set(xlim=(0, 3.5), ylim=(0, 300), xticks=range(4), yticks=(0, 125, 250))
    ax.set_xlabel("time in s", fontsize=7.8, color=INK2, labelpad=1.5)
    titled(ax, "Speed", "mm/s")
    for x, color, name in ((0.25, ORANGE, "stops at the corner"), (1.95, BLUE, "rounds the corner")):
        ax.plot([x, x + 0.22], [285, 285], color=color, lw=2)
        ax.text(x + 0.3, 285, name, fontsize=7.8, color=INK, va="center")
    return fig


# ---------------------------------------------------------------- Chapter 7
def latency():
    fig, ax = canvas(63)
    parts = {"adapter": ("#d9d9d9", "adapter and calculation"), "controller": (BLUE, "controller wakes up"), "loop": (ORANGE, "next cycle of the loop"),
             "reports": (AQUA, "report is fetched"), "poll": (YELLOW, "adapter looks"), "draw": (MAGENTA, "picture is drawn")}
    rows = [("From click to motion", (("adapter", 5, 5), ("controller", 25, 50), ("loop", 2, 4))),
            ("From motion to screen", (("loop", 2, 4), ("reports", 25, 50), ("poll", 50, 100), ("draw", 20, 20)))]
    x0, k, h = 20, 0.44, 5.6
    for i, (title, steps) in enumerate(rows):
        y = 38 - i * 21.5
        text(ax, 0.6, y + 15.6, title, 8.5, INK, ha="left", weight="bold")
        for j, name in enumerate(("average", "worst")):
            yy, x = y + 6.8 - j * 7, x0
            text(ax, x0 - 2, yy + h / 2, name, 8, INK, ha="right")
            total = 0
            for part, avg, worst in steps:
                w = (avg, worst)[j]
                rect(ax, x + 0.15, yy, w * k - 0.3, h, parts[part][0])
                x, total = x + w * k, total + w
            text(ax, x + 1.6, yy + h / 2, f"{total} ms", 8.3, INK, ha="left", weight="bold")
    x, y = 0.6, 7.4
    for i, (color, name) in enumerate(parts.values()):
        rect(ax, x, y, 3.4, 3.4, color)
        text(ax, x + 4.6, y + 1.7, name, 7.6, INK, ha="left")
        x += 47
        if i == 2:
            x, y = 0.6, 1.6
    return fig


def first_300ms():
    fig, ax = canvas(68)
    x0, k, h = 27, 0.365, 8.2
    lanes = ["Panel", "Adapter", "Controller", "Queue", "Loop", "Arm", "Screen"]
    at = lambda ms: x0 + ms * k
    y = {name: 60.5 - i * h for i, name in enumerate(lanes)}
    for name in lanes:
        text(ax, x0 - 3, y[name], name, 8.3, INK, ha="right")
        ax.plot([x0, at(300)], [y[name] - h / 2] * 2, color=GRID, lw=0.7, zorder=0)
    for ms in range(0, 301, 50):
        ax.plot([at(ms)] * 2, [y["Screen"] - h / 2, y["Panel"] + h / 2], color=GRID, lw=0.7, zorder=0)
        text(ax, at(ms), y["Screen"] - h / 2 - 2.6, str(ms), 7.6)
    text(ax, at(300), y["Screen"] - h / 2 - 6.2, "time in ms", 7.6, ha="right")

    def mark(lane, ms, width, color, z=5):
        rect(ax, at(ms), y[lane] - 2, max(width * k, 0.9), 4, color, z=z)

    # the same small simulation as for the buffer, now with the rest of the chain
    mark("Panel", 0, 0, INK)
    text(ax, at(4), y["Panel"], "Go", 7.8, INK, ha="left")
    mark("Adapter", 0, 5, BLUE)
    level, moved, processed, shown, drawn, levels = 0, None, None, None, None, []
    ready = None                                                # when the ordered points arrive in the queue
    for ms in range(0, 301):
        if ms == ready:
            while level < 20:
                level += 10
            levels.append((ms, level))
        if ms % 4 == 0:                                         # the loop runs, and every fifth time it takes a point
            ax.plot([at(ms)] * 2, [y["Loop"] - 1.3, y["Loop"] + 1.3], color=ORANGE, lw=0.5, zorder=4)
            if level and (moved is None or (ms - moved) % 20 == 0):
                level -= 1
                moved = moved or ms
                mark("Loop", ms, 0, ORANGE)
                levels.append((ms, level))
        if ms >= 30 and (ms - 30) % 50 == 0:                    # the controller wakes up
            order = level < 20
            mark("Controller", ms, 5 if order else 0, BLUE if order else LINE)
            if order:
                ready = ms + 5
            if moved and not processed:                         # every round fetches the newest report
                processed = ms
        if ms % 100 == 0 and ms:                                # the adapter looks at the blackboard
            mark("Adapter", ms, 0, BLUE if processed and not shown else LINE)
            if processed and not shown:
                shown, drawn = ms, ms + 20
    for i, (ms, n) in enumerate(levels):
        end = levels[i + 1][0] if i + 1 < len(levels) else 300
        ax.fill_between([at(ms), at(end)], y["Queue"] - 3.4, y["Queue"] - 3.4 + n * 0.24, color=VIOLET, alpha=0.85, lw=0, zorder=3)
    for ms, n in ((37, 20), (86, 27), (286, 27)):
        text(ax, at(ms) + 1.0, y["Queue"] - 1.8, str(n), 7.6, "white", ha="left", zorder=6, weight="bold")
    ax.fill_between([at(moved), at(300)], y["Arm"] - 2, y["Arm"] + 2, color=AQUA, lw=0, zorder=3)
    ax.fill_between([at(drawn), at(300)], y["Screen"] - 2, y["Screen"] + 2, color=MAGENTA, lw=0, zorder=3)
    text(ax, at(moved) + 1.5, y["Arm"], "moves", 7.8, INK, ha="left", zorder=6)
    text(ax, at(drawn) + 1.5, y["Screen"], "picture moves", 7.8, INK, ha="left", zorder=6)
    text(ax, at(105), y["Adapter"], "sees a new position", 7.6, ha="left")
    text(ax, at(134), y["Controller"], "enough", 7.6, ha="left")
    text(ax, at(37), y["Controller"], "20 points", 7.6, ha="left")
    text(ax, at(87), y["Controller"], "10 more", 7.6, ha="left")
    print(f"   arm moves at {moved} ms, position on the blackboard at {processed} ms, picture at {drawn} ms")
    return fig


# ---------------------------------------------------------------- Chapter 8
def servo_tuning():
    fig = plt.figure(figsize=(TEXT_WIDTH * MM, 60 * MM))
    ax = plot(fig, 9, 9.5, 56, 41)
    for ff, color, name, at in ((0, ORANGE, "position only", (0.95, 5.35)), (1, BLUE, "position and speed", (0.95, 0.45))):
        t, ref, motor, _ = robot.servo_axis(lambda x: robot.trapezoid(x, 0.5)[0], 50, ff, duration=2.9).T
        lag = 1000 * (ref - motor)
        ax.plot(t[::20], lag[::20], color=color, lw=2)
        ax.text(*at, name, fontsize=8, color=INK)
        print(f"   feed-forward {ff}: {lag[(t > 1.2) & (t < 1.8)].mean():.2f} mm behind in cruise, never more than {np.abs(lag).max():.2f}")
    ax.set(xlim=(0, 2.9), ylim=(-0.4, 6.4), yticks=(0, 2, 4, 6), xticks=(0, 1, 2))
    ax.set_xlabel("time in s", fontsize=7.8, color=INK2, labelpad=1.5)
    titled(ax, "Behind the setpoint", "mm")
    ax = plot(fig, 80, 9.5, 58, 41)
    ax.axhline(1, color=INK2, lw=1.1, ls=(0, (6, 4)))
    for kp, color, name, at in ((15, AQUA, "gain too low", 1.44), (200, ORANGE, "gain too high", 1.76), (50, BLUE, "about right", 1.60)):
        t, _, _, arm = robot.servo_axis(lambda x: 0.001 if x >= 0.05 else 0.0, kp, duration=0.4).T
        ax.plot(1000 * (t[::10] - 0.05), 1000 * arm[::10], color=color, lw=2)
        ax.plot([192, 208], [at, at], color=color, lw=2)
        ax.text(214, at, name, fontsize=8, color=INK, va="center")
        off = np.where(np.abs(1000 * arm - 1) > 0.05)[0][-1]
        print(f"   gain {kp}: overshoot {100 * (1000 * arm.max() - 1):.0f} %, within 5 % after {1000 * (t[off] - 0.05):.0f} ms")
    ax.set(xlim=(-10, 300), ylim=(0, 1.9), yticks=(0, 0.5, 1, 1.5), xticks=(0, 100, 200, 300))
    ax.set_xlabel("time in ms", fontsize=7.8, color=INK2, labelpad=1.5)
    titled(ax, "A step of one millimeter", "mm")
    return fig


# ---------------------------------------------------------------- Chapter 9
def _balls(q):
    """The arm covered with balls: centers and radii in metres."""
    p = np.array(robot.chain(q)[1])
    shoulder, elbow, wrist, flange = p[1], p[2], p[4], p[5]
    tip = flange + (flange - wrist) / np.linalg.norm(flange - wrist) * 0.15
    mid = lambda a, b, u: a + (b - a) * u
    return [(shoulder, 0.09), (mid(shoulder, elbow, 0.36), 0.08), (mid(shoulder, elbow, 0.70), 0.08), (elbow, 0.08),
            (mid(elbow, wrist, 0.36), 0.075), (mid(elbow, wrist, 0.70), 0.075), (wrist, 0.065),
            (mid(wrist, tip, 0.52), 0.06), (mid(wrist, tip, 0.85), 0.05)]


def forbidden_zones():
    fig, ax = canvas(74, 0.85)
    k, o = 82, np.array([24, 8.0])
    q = robot.line_move()[0]
    flat = lambda p: o + k * np.array([np.hypot(p[0], p[1]), p[2]])
    pts = [flat(p) for p in robot.chain(q)[1]]
    tip = flat(np.array(robot.fk(q)[1]) - np.array([0, 0, 0.15]))
    ax.plot([4, 113], [o[1] - 3] * 2, color=LINE, lw=0.9)
    rect(ax, o[0] - 5.5, o[1] - 3, 11, 3, "#b8c2cc", "#66727f", 0.9, 2)
    links(ax, [o, pts[1], pts[2], pts[4], pts[5]], 3.6)
    ax.plot(*zip(pts[5], tip), color="#66727f", lw=3.2, solid_capstyle="butt", zorder=3)
    for center, radius in _balls(q):
        ax.add_patch(Circle(flat(center), radius * k, fc=VIOLET, ec=VIOLET, alpha=0.16, lw=0, zorder=5))
        ax.add_patch(Circle(flat(center), radius * k, fc="none", ec=VIOLET, lw=0.9, zorder=6))
    # the fixture, 21 mm away from the lowest ball
    low, high = np.array([0.63, 0.0]), np.array([0.80, 0.17])
    a, b = o + k * low, o + k * high
    rect(ax, *a, *(b - a), "#fde4e4", RED, 1.1, z=2)
    text(ax, *((a + b) / 2), "fixture", 8.3, INK)
    center, radius = _balls(q)[-1]
    c = np.array([np.hypot(center[0], center[1]), center[2]])
    nearest = np.clip(c, low, high)
    gap = np.linalg.norm(c - nearest) - radius
    print(f"   lowest ball at {np.round(1000 * c)} mm, {1000 * gap:.0f} mm away from the fixture")
    n = (nearest - c) / np.linalg.norm(nearest - c)
    p0, p1 = o + k * (c + n * radius), o + k * nearest
    ax.plot(*zip(p0, p1), color=INK, lw=1.4, zorder=8)
    ax.annotate(f"{1000 * gap:.0f} mm", (p0 + p1) / 2, xytext=((p0 + p1)[0] / 2 + 9, (p0 + p1)[1] / 2 + 17), fontsize=8.3, color=INK, ha="center",
                arrowprops=dict(arrowstyle="-", color=LINE, lw=0.8), zorder=9)
    return fig


def braking():
    fig = plt.figure(figsize=(TEXT_WIDTH * 0.95 * MM, 54 * MM))
    ax = plot(fig, 11, 9.5, 120, 36)
    v, left, dt = 250.0, 7 * 5.0, 0.02                      # the planner has failed, and seven points of 5 mm are left
    fail = 3.40 - left / v
    decel = v * v / (2 * left)
    t = np.linspace(2.8, 3.8, 2001)
    soft = np.clip(v - decel * (t - fail), 0, v)
    assert abs(np.trapezoid(soft[t >= fail], t[t >= fail]) - left) < 0.1
    print(f"   7 points left at {fail:.2f} s, braking with {decel / 1000:.2f} m/s2 until {fail + v / decel:.2f} s")
    ax.plot([2.8, 3.40, 3.40, 3.8], [v, v, 0, 0], color=ORANGE, lw=2)
    ax.plot(t, soft, color=BLUE, lw=2)
    ax.axvline(fail, color=INK2, lw=1.1, ls=(0, (6, 4)))
    ax.text(fail - 0.008, 60, "7 points\nleft", ha="right", va="center", fontsize=8, color=INK2)
    ax.text(3.412, 205, "queue emptied, then a jolt", fontsize=8, color=INK, va="center")
    ax.text(3.485, 60, "braking on the path", fontsize=8, color=INK, va="center")
    ax.set(xlim=(2.8, 3.8), ylim=(0, 285), yticks=(0, 125, 250), xticks=(2.8, 3.0, 3.2, 3.4, 3.6, 3.8))
    ax.set_xlabel("time in s", fontsize=7.8, color=INK2, labelpad=1.5)
    titled(ax, "Speed of the tool", "mm/s")
    return fig


def stop_categories():
    fig = plt.figure(figsize=(TEXT_WIDTH * MM, 52 * MM))
    t = np.linspace(-0.4, 1.6, 801)
    cases = (("Category 0", "power off, brakes clamp", 0.0, lambda x: np.interp(x, [0, 0.12, 1.05], [1, 0.97, 0])),
             ("Category 1", "brake, then power off", 0.7, lambda x: np.interp(x, [0, 0.62], [1, 0])),
             ("Category 2", "brake, then hold", 9.9, lambda x: np.interp(x, [0, 0.62], [1, 0])))
    for i, (title, note, off, speed) in enumerate(cases):
        ax = plot(fig, 4 + i * 46.5, 9, 41, 29)
        ax.axvspan(-0.4, min(off, 1.6), color=KIND["aqua"][1], lw=0, zorder=0)
        ax.plot(t, speed(t), color=INK, lw=2)
        ax.axvline(0, color=RED, lw=1.2, ls=(0, (6, 4)))
        ax.set(xlim=(-0.4, 1.6), ylim=(0, 1.18), xticks=(), yticks=())
        ax.grid(False)
        ax.set_xlabel("time", fontsize=7.5, color=INK2, labelpad=2)
        ax.set_title(f"{title}", loc="left", fontsize=8.8, color=INK, weight="bold", pad=13)
        ax.text(-0.4, 1.225, note, fontsize=7.8, color=INK2, va="bottom")
        ax.text(0.05, 1.1, "stop", fontsize=7.8, color=INK, va="center")
        if off < 1.6:
            ax.text((max(off, 0.0) + 1.6) / 2 + (0.25 if off == 0 else 0.0), 0.62 if off == 0 else 0.5, "no power", fontsize=7.8, color=INK2, ha="center")
        else:
            ax.text(1.12, 0.5, "power stays", fontsize=7.8, color=INK2, ha="center")
        if i == 0:
            ax.set_ylabel("speed", fontsize=7.5, color=INK2, labelpad=2)
    return fig


# ---------------------------------------------------------------- Chapter 11
def stop_anywhere():
    fig = plt.figure(figsize=(TEXT_WIDTH * 0.95 * MM, 56 * MM))
    ax = plot(fig, 11, 9.5, 120, 38)
    dt, cycles = 0.004, 70

    def run(stop=9.0):                                      # the loop of the chapter: rate and progress
        t, x, rate, speed = [0.0], 0.0, 1.0, [0.0]
        while rate > 0 and x < 2.5:
            if t[-1] > stop - 1e-9:
                rate = max(0.0, rate - 1 / cycles)
            ahead = min(x + rate * dt, 2.5)
            speed.append(1000 * (robot.trapezoid(ahead, 0.5)[0] - robot.trapezoid(x, 0.5)[0]) / dt)
            t.append(t[-1] + dt)
            x = ahead
        return np.array(t), np.array(speed)

    ax.plot(*run(), color=LINE, lw=1.6, ls=(0, (5, 3)), zorder=2)
    for stop in (0.3, 0.7, 1.1, 1.5, 2.1):
        t, v = run(stop)
        k = round(stop / dt)
        ax.plot(t[k:], v[k:], color=BLUE, lw=2, zorder=3)
        ax.plot(stop, v[k], "o", color=BLUE, ms=6, mec="white", mew=1.2, zorder=5)
        print(f"   stop at {stop} s: at rest {1000 * (t[-1] - stop):.0f} ms later, after {v[k + 1:].sum() * dt:.1f} mm")
    ax.text(1.87, 262, "the move without a stop", fontsize=8, color=INK, ha="center", va="center")
    ax.set(xlim=(0, 2.6), ylim=(0, 285), yticks=(0, 125, 250), xticks=np.arange(0, 2.6, 0.5))
    ax.set_xlabel("time in s", fontsize=7.8, color=INK2, labelpad=1.5)
    titled(ax, "Speed of the tool", "mm/s")
    return fig


# ---------------------------------------------------------------- Chapter 12
def honest_simulator():
    fig = plt.figure(figsize=(TEXT_WIDTH * 0.95 * MM, 50 * MM))
    t = np.arange(0, 10.001, 0.004)

    def hold(measured, honest):                             # joint 2 with the simulator from the chapter
        setpoint, position, out = 0.0, 0.0, []
        for _ in t:
            out.append(position)
            if measured:
                setpoint = position
            position = position + 0.18 * (setpoint - position) - 0.002 if honest else setpoint
        return np.array(out)

    for i, (title, honest) in enumerate((("Perfect simulator", False), ("Honest simulator", True))):
        ax = plot(fig, 10 + i * 67, 9.5, 54, 32)
        wrong, right = hold(True, honest), hold(False, honest)
        ax.plot(t, wrong, color=ORANGE, lw=2)
        ax.plot(t, right, color=BLUE, lw=2, ls=(0, (4, 3)) if not honest else "-")
        ax.set(xlim=(0, 10), ylim=(-5.6, 0.6), yticks=(0, -2, -4), xticks=(0, 2, 4, 6, 8, 10))
        ax.set_yticklabels(("0", "\u22122", "\u22124"))
        ax.set_xlabel("time in s", fontsize=7.8, color=INK2, labelpad=1.5)
        titled(ax, title, "joint 2, degrees")
        if honest:
            print(f"   honest: right {right[-1]:.3f} deg, wrong {wrong[-1]:.2f} deg after 10 s")
            ax.text(9.8, -0.75, "holds the commanded position", fontsize=8, color=INK, ha="right")
            ax.text(5.9, -4.6, "holds the\nmeasured position", fontsize=8, color=INK, ha="right", va="center", linespacing=1.15)
        else:
            ax.text(9.8, -0.75, "both versions", fontsize=8, color=INK, ha="right")
    return fig


# ---------------------------------------------------------------- Chapter 13
def sync_io():
    fig = plt.figure(figsize=(TEXT_WIDTH * MM, 66 * MM))
    v, mark, poll, cycle, parts = robot.V, 0.1, 0.05, 0.004, 10
    reach = lambda s: (s - 0.0625) / v + 0.5                        # time at which the tool passes s
    rng = np.random.default_rng(1)
    phase = rng.uniform(0, poll, parts)                             # when the controller happens to look
    looks = np.array([p + np.ceil((reach(mark) - p) / poll) * poll for p in phase])
    late = 1000 * (looks - reach(mark)) * v
    fixed = 1000 * (np.ceil(reach(mark) / cycle - 1e-9) * cycle - reach(mark)) * v
    print(f"   polling: {late.min():.1f} to {late.max():.1f} mm late, setpoint: {fixed:.2f} mm")
    for i, (title, start, color) in enumerate((("The controller looks every 50 ms", late, ORANGE), ("The order travels inside the setpoint", np.full(parts, fixed), BLUE))):
        ax = plot(fig, 17, 39.5 - i * 31, 121, 19.5)
        ax.grid(False)
        for k, s in enumerate(start):
            ax.plot([s, 17], [k, k], color=color, lw=2.6, solid_capstyle="butt")
        ax.axvline(0, color=INK2, lw=1.2, ls=(0, (6, 4)))
        ax.set(xlim=(-1.5, 17), ylim=(parts - 0.3, -0.8), yticks=(0, 9), xticks=(0, 5, 10, 15))
        ax.set_yticklabels(("part 1", "part 10"))
        titled(ax, title, ("up to 12.5 mm late, different every time", "0.5 mm late, always the same")[i])
    ax.set_xlabel("distance behind the 100 mm mark, in mm", fontsize=7.8, color=INK2, labelpad=1.5)
    return fig


def seam_tracking():
    fig = plt.figure(figsize=(TEXT_WIDTH * MM, 58 * MM))
    rng = np.random.default_rng(4)
    x = np.arange(0, 500.5, 1.0)                            # one cycle is 1 mm at 250 mm/s
    seam = lambda s: 2.0 * np.clip((s - 60) / 120, 0, 1) + 0.8 * np.sin(2 * pi * s / 260) * np.clip(s / 60, 0, 1)
    seen = seam(x) + rng.normal(0, 0.02, len(x))
    seen[300:303] += 20                                     # glare on the metal
    good = np.where(np.abs(seen) > 5, np.nan, seen)
    for i in np.flatnonzero(np.isnan(good)):                # the last good value stays
        good[i] = good[i - 1]
    loop, now = [], 0.0
    for i in range(len(x)):                                 # seen 30 mm ahead: known when the torch arrives
        now += np.clip(good[i] - now, -0.12, 0.12)
        loop.append(now)
    late = np.concatenate([np.zeros(25), good[:-25]])       # through the planner: 100 ms, that is 25 mm, too late
    loop = np.array(loop)
    for name, y in (("none", 0 * x), ("planner", late), ("loop", loop)):
        print(f"   {name}: at most {np.abs(y - seam(x)).max():.2f} mm beside the seam")
    ax = plot(fig, 9, 9.5, 58, 40)
    ax.plot(x, loop, color=BLUE, lw=3)
    ax.plot(x, seam(x), color="white", lw=0.9, ls=(0, (4, 3)))
    ax.axhline(0, color=ORANGE, lw=2)
    ax.plot([301, 301], [3.45, 3.95], color=RED, lw=1.6)
    ax.text(292, 3.72, "glare, 20 mm", fontsize=8, color=INK, ha="right", va="center")
    ax.text(490, 0.2, "drawing", fontsize=8, color=INK, ha="right")
    ax.text(12, 2.15, "seam (dashed) and torch", fontsize=8, color=INK)
    ax.set(xlim=(0, 500), ylim=(-0.4, 4), yticks=(0, 1, 2, 3, 4), xticks=(0, 100, 200, 300, 400, 500))
    ax.set_xlabel("along the line, mm", fontsize=7.8, color=INK2, labelpad=1.5)
    titled(ax, "Sideways", "mm")
    ax = plot(fig, 80, 9.5, 58, 40)
    ax.plot(x, np.abs(late - seam(x)), color=ORANGE, lw=1.6)
    ax.plot(x, np.abs(loop - seam(x)), color=BLUE, lw=1.6)
    ax.set(xlim=(0, 500), ylim=(0, 0.9), yticks=(0, 0.2, 0.4, 0.6, 0.8), xticks=(0, 100, 200, 300, 400, 500))
    for y, color, label in ((0.84, ORANGE, "through the planner, 100 ms late"), (0.76, BLUE, "in the loop")):
        ax.plot([80, 115], [y, y], color=color, lw=2)
        ax.text(127, y, label, fontsize=8, color=INK, va="center")
    ax.set_xlabel("along the line, mm", fontsize=7.8, color=INK2, labelpad=1.5)
    titled(ax, "Distance from the seam", "mm")
    return fig


def force_control():
    fig = plt.figure(figsize=(TEXT_WIDTH * MM, 54 * MM))

    def press(stiffness, gain, gap, duration=1.2, dt=1e-4):
        """Speed = gain * (50 N - force). The drive follows with a gain of 50 per second, the sensor is one cycle late."""
        x = target = force = before = 0.0
        out = []
        for n in range(int(duration / dt)):
            if n % 40 == 0:
                before, force = force, max(0.0, stiffness * (x - gap))
                target += np.clip(gain * (50 - before), -20, 20) * 0.004
            x += 50 * (target - x) * dt
            out.append(max(0.0, stiffness * (x - gap)))
        return np.arange(len(out)) * dt, np.array(out)

    for i, (title, runs) in enumerate((("On rubber, 10 N/mm", ((10, 1.0, 2.0, BLUE),)), ("On steel, 1000 N/mm", ((1000, 1.0, 2.0, ORANGE), (1000, 0.01, 0.1, BLUE))))):
        ax = plot(fig, 10 + i * 70, 9.5, 58, 36)
        ax.axhline(50, color=INK2, lw=1.1, ls=(0, (6, 4)))
        for stiffness, gain, gap, color in runs:
            t, force = press(stiffness, gain, gap)
            ax.plot(t, force, color=color, lw=1.4 if color == ORANGE else 2)
            print(f"   {stiffness} N/mm, gain {gain}: at most {force.max():.0f} N, at the end {force[-2000:].min():.0f} to {force[-2000:].max():.0f} N")
        ax.set(xlim=(0, 1.2), ylim=(0, 290), yticks=(0, 50, 100, 200), xticks=(0, 0.4, 0.8, 1.2))
        ax.set_xlabel("time in s", fontsize=7.8, color=INK2, labelpad=1.5)
        titled(ax, title, "force in N")
        if i == 0:
            ax.text(1.18, 64, "gain 1", fontsize=8, color=INK, ha="right")
        else:
            for y, color, label in ((272, ORANGE, "gain 1"), (248, BLUE, "gain 0.01")):
                ax.plot([0.78, 0.86], [y, y], color=color, lw=2)
                ax.text(0.89, y, label, fontsize=8, color=INK, va="center")
    return fig
