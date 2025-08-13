from .utils import get_line_end
from .enums import Color


class Hexagon:
    def __init__(self, central_point, color, side_len, border_width):
        self.central_point = central_point
        self.color = color
        self.side_len = side_len
        self.border_width = border_width
        self.vertices = []
        self.outer_vertices = []
        self.set_vertices()
        self.bounding_rect = None
        self.owner = None

    def draw(self, pygame, surface, mark=False):
        if mark:
            pygame.draw.polygon(surface, Color.GREEN.value, self.outer_vertices, self.border_width)
        else:
            pygame.draw.polygon(surface, Color.BLACK.value, self.outer_vertices, self.border_width)
        pygame.draw.polygon(surface, self.color, self.vertices, self.border_width)

    def set_vertices(self):
        angle = 270
        start_point = get_line_end(self.central_point, angle, self.side_len)
        angle = 30
        for i in range(0, 6):
            next_point = get_line_end(start_point, angle, self.side_len)
            self.vertices.append(next_point)
            angle += 60
            start_point = next_point
        # outer
        angle = 270
        start_point = get_line_end(self.central_point, angle, self.side_len*1.1)
        angle = 30
        for i in range(0, 6):
            next_point = get_line_end(start_point, angle, self.side_len*1.1)
            self.outer_vertices.append(next_point)
            angle += 60
            start_point = next_point

    def set_owner(self, owner):
        self.owner = owner
        self.color = self.owner.color.value if self.owner else Color.WHITE.value

    def get_neighbors_central_points(self):
        length = self.side_len * 2
        neighbors_central_points = {
            "right": get_line_end(self.central_point, 0, length),
            "right_down": get_line_end(self.central_point, 60, length),
            "left_down": get_line_end(self.central_point, 120, length),
            "left": get_line_end(self.central_point, 180, length),
            "left_up": get_line_end(self.central_point, 240, length),
            "right_up": get_line_end(self.central_point, 300, length)
        }
        return neighbors_central_points

    def compute_bounding_rect(self, pygame):
        xs = [v[0] for v in self.vertices]
        ys = [v[1] for v in self.vertices]
        left, top = min(xs), min(ys)
        width = max(xs) - left
        height = max(ys) - top
        self.bounding_rect = pygame.Rect(left, top, width + 1, height + 1)
