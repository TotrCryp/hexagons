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
