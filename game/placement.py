from collections import deque

from .utils import on_screen
from .hexagon import Hexagon


def create_hexagen(placement, central_point, color, hex_side_len, hex_border_width):
    if central_point not in placement and on_screen(central_point):
        hexagon = Hexagon(central_point, color, hex_side_len, hex_border_width)
        placement[central_point] = hexagon
        return hexagon.get_neighbors_central_points().values()
    return []


def get_initial_placement(central_point, color, hex_side_len, hex_border_width, placement):
    queue = deque([central_point])
    while queue:
        point = queue.popleft()
        new_points = create_hexagen(placement, point, color, hex_side_len, hex_border_width)
        queue.extend(new_points)
    return placement
