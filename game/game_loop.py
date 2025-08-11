import random
import time
import pygame

from config import (FPS,
                    SCREEN_WIDTH as SW,
                    SCREEN_HEIGHT as SH,
                    RANDOM_DISPLAY_FIELD_CONSTRUCTION as RDFC)
from .placement import get_initial_placement


def run_game():
    pygame.init()
    clock = pygame.time.Clock()

    main_surface = pygame.display.set_mode((SW, SH))
    pygame.display.set_caption("Hexagons")
    pygame.display.set_icon(pygame.image.load("assets\\app_icon.bmp"))

    white_color = (255, 255, 255)
    red_color = (255, 0, 0)
    green_color = (0, 255, 0)
    blue_color = (0, 0, 255)

    # pygame.mouse.set_visible(False)

    hex_side_len = 50
    hex_border_width = 3
    field_central_point = (int(SW // 2), int(SH // 2))

    placement = get_initial_placement(field_central_point, white_color,
                                      hex_side_len, hex_border_width, {})

    if RDFC:
        hexagons_list = []
        temp_points_list = list(placement.values())
        while len(temp_points_list) > 0:
            temp_point = temp_points_list.pop(random.randint(0, len(temp_points_list) - 1))
            hexagons_list.append(temp_point)
    else:
        hexagons_list = list(placement.values())[::-1]
    drawing_done = False

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit()

        if not drawing_done:
            for _ in range(3):  # hex per frame
                if hexagons_list:
                    hexagon = hexagons_list.pop()
                    hexagon.draw(pygame, main_surface)
                else:
                    drawing_done = True
                    break

        pygame.display.update()
        clock.tick(FPS)
