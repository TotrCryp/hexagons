from .utils import get_line_end


class Hexagon:
    def __init__(self, central_point, color, side_len, border_width):
        self.central_point = central_point
        self.color = color
        self.side_len = side_len
        self.border_width = border_width
        self.vertices = []
        self.set_vertices()

    def draw(self, pygame, surface):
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
