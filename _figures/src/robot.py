"""The arm model that ships with RDT-core and the 500 mm move used throughout the book.

Lengths in metres, angles in radians. All numbers printed in the book come from here.
"""
from math import cos, pi, sin

import numpy as np
from scipy.optimize import least_squares

V, A = 0.25, 0.5                    # RDT's default speed and acceleration for lines
DT = 0.02                           # one planned point every 20 ms


def rot(axis, a):
    c, s = cos(a), sin(a)
    return np.array({"x": [[1, 0, 0], [0, c, -s], [0, s, c]],
                     "y": [[c, 0, s], [0, 1, 0], [-s, 0, c]],
                     "z": [[c, -s, 0], [s, c, 0], [0, 0, 1]]}[axis])


# each joint: axis of rotation, offset to the next joint
CHAIN = [("z", (0.025, 0, 0.4)), ("y", (0, 0, 0.455)), ("y", (0, 0, -0.035)),
         ("x", (0.42, 0, 0)), ("y", (0.08, 0, 0)), ("x", (0, 0, 0))]


def chain(q):
    """Positions of all joints and of the flange, and the orientation of the flange."""
    r, p, pts = np.eye(3), np.zeros(3), [np.zeros(3)]
    for (axis, offset), a in zip(CHAIN, q):
        r = r @ rot(axis, a)
        p = p + r @ np.array(offset)
        pts.append(p)
    return r, np.array(pts)


def fk(q):
    r, pts = chain(q)
    return r, pts[-1]


def ik(target_r, target_p, seed):
    def error(q):
        r, p = fk(q)
        turn = 0.5 * sum(np.cross(r[:, i], target_r[:, i]) for i in range(3))
        return np.r_[(p - target_p) * 1000, turn * 100]
    s = least_squares(error, seed, xtol=1e-12, ftol=1e-12, gtol=1e-12)
    return s.x, np.abs(s.fun).max()


def trapezoid(t, d, v=V, a=A):
    """Distance, speed and acceleration at time t of a move of length d."""
    v = min(v, (d * a) ** 0.5)
    ta = v / a
    total = d / v + ta
    if t <= 0:
        return 0.0, 0.0, 0.0
    if t < ta:
        return 0.5 * a * t * t, a * t, a
    if t < total - ta:
        return 0.5 * a * ta * ta + v * (t - ta), v, 0.0
    if t < total:
        return d - 0.5 * a * (total - t) ** 2, a * (total - t), -a
    return d, 0.0, 0.0


DOWN = rot("y", pi / 2)             # the tool axis (x of the flange) points down
START, END = np.array([0.55, -0.10, 0.25]), np.array([0.55, 0.40, 0.25])


def line_move(n=125):
    """Joint angles of the 500 mm line, one row per planned point."""
    q, rows = np.radians([-10, 40, 60, 0, -10, 10.0]), []
    for k in range(n + 1):
        s = trapezoid(k * DT, 0.5)[0]
        q, err = ik(DOWN, START + np.array([0, s, 0]), q)
        assert err < 1e-6
        rows.append(q)
    return np.array(rows)


def buffer_level(stall_at=9.0, stall=0.0, points=125, duration=2.9):
    """Level of the look-ahead buffer over time.

    The controller wakes every 50 ms and adds windows of 10 points until at least 20 are in stock.
    The real-time loop takes one point every 20 ms.
    """
    level, made, taken, trace, dry = 0, 0, 0, [], None
    for ms in range(int(duration * 1000)):
        planner_runs = not stall_at * 1000 <= ms < round((stall_at + stall) * 1000)
        while ms % 50 == 0 and planner_runs and level < 20 and made < points:
            n = min(10, points - made)
            level, made = level + n, made + n
        if ms >= 13 and (ms - 13) % 20 == 0:
            if level:
                level, taken = level - 1, taken + 1
            elif taken < points and dry is None:
                dry = ms / 1000
        trace.append((ms / 1000, level))
    return np.array(trace), dry


def servo_axis(path, kp, feed_forward=0.0, duration=3.2, cycle=0.004, dt=5e-5,
               ks=150.0, ti=0.05, tau=0.0005, f0=25.0, zeta=0.05, ratio=1.5):
    """One axis that follows path(t): position loop, speed loop, current loop, springy gear.

    Lengths are metres along the path. kp is the gain of the position loop in 1/s. The motor is
    connected to the arm by a spring with the natural frequency f0; the encoder sits on the motor.
    Returns time, setpoint, motor position and arm position.
    """
    table = np.array([path(n * cycle) for n in range(int(duration / cycle) + 3)])
    w2, c = (2 * pi * f0) ** 2, 2 * zeta * 2 * pi * f0
    xm = vm = xa = va = force = integral = 0.0
    out = np.empty((int(duration / dt), 4))
    for n in range(len(out)):
        t = n * dt
        k = int(t / cycle)
        ref = table[k] + (table[k + 1] - table[k]) * (t / cycle - k)   # the drive fills in between setpoints
        want = kp * (ref - xm) + feed_forward * (table[k + 1] - table[k]) / cycle
        error = want - vm
        integral += error * dt / ti
        force += (ks * (error + integral) * (1 + ratio) - force) * dt / tau
        pull = w2 * (xm - xa) + c * (vm - va)                           # what the spring does to the arm
        vm += (force - ratio * pull) * dt
        va += pull * dt
        xm += vm * dt
        xa += va * dt
        out[n] = t, ref, xm, xa
    return out
