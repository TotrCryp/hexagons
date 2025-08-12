from config import (SCREEN_WIDTH as SW,
                    SCREEN_HEIGHT as SH)

import math


def on_screen(point):
    x, y = point
    if SW > x > 0 and SH > y > 100:
        return True
    return False


def get_line_end(coordinates, angle_deg, length):
    angle_rad = math.radians(angle_deg)
    x1 = coordinates[0] + length * math.cos(angle_rad)
    y1 = coordinates[1] + length * math.sin(angle_rad)
    return int(round(x1)), int(round(y1))


def point_in_polygon(point, vertices):
    x, y = point
    inside = False
    n = len(vertices)
    for i in range(n):
        x1, y1 = vertices[i]
        x2, y2 = vertices[(i + 1) % n]
        # checking the intersection of a horizontal beam with an edge
        if (y1 > y) != (y2 > y):
            x_inters = (x2 - x1) * (y - y1) / (y2 - y1) + x1
            if x < x_inters:
                inside = not inside
    return inside
