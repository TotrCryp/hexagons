import random
import pygame

from config import (FPS,
                    SCREEN_WIDTH as SW,
                    SCREEN_HEIGHT as SH,
                    RANDOM_DISPLAY_FIELD_CONSTRUCTION as RDFC)
from .placement import get_initial_placement
from .enums import Color, State, PlayerType
from .player import Player
from .utils import point_in_polygon


def get_hexagons_list(placement):
    if RDFC:
        hexagons_list = []
        temp_points_list = list(placement.values())
        while len(temp_points_list) > 0:
            temp_point = temp_points_list.pop(random.randint(0, len(temp_points_list) - 1))
            hexagons_list.append(temp_point)
    else:
        hexagons_list = list(placement.values())[::-1]
    return hexagons_list


def invert_player(current_player, player1, player2):
    return player1 if current_player == player2 else player2


def run_game():
    pygame.init()
    clock = pygame.time.Clock()

    main_surface = pygame.display.set_mode((SW, SH))
    pygame.display.set_caption("Hexagons")
    pygame.display.set_icon(pygame.image.load("assets\\app_icon.bmp"))

    # pygame.mouse.set_visible(False)

    hex_side_len = 50
    hex_border_width = 3
    field_central_point = (int(SW // 2), int(SH // 2))

    placement = get_initial_placement(field_central_point, Color.WHITE.value,
                                      hex_side_len, hex_border_width, {})

    hexagons_list = get_hexagons_list(placement)

    state = State.LOADING
    drawing_done = False

    player1 = Player(PlayerType.HUMAN, Color.BLUE)
    player2 = Player(PlayerType.MACHINE, Color.RED)

    current_player = player1

    while True:

        if state == State.LOADING:
            if not drawing_done:
                for _ in range(3):  # hex per frame
                    if hexagons_list:
                        hexagon = hexagons_list.pop()
                        hexagon.draw(pygame, main_surface)
                        hexagon.compute_bounding_rect(pygame)
                    else:
                        drawing_done = True
                        state = State.GAME
                        break

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit()

            if state == State.GAME:
                if event.type == pygame.MOUSEMOTION:
                    mouse_pos = pygame.mouse.get_pos()
                    for hexagon in placement.values():
                        if hexagon.bounding_rect.collidepoint(mouse_pos):
                            hexagon.draw(pygame, main_surface, point_in_polygon(mouse_pos, hexagon.vertices))
                        else:
                            hexagon.draw(pygame, main_surface)
                elif event.type == pygame.MOUSEBUTTONUP:
                    mouse_pos = pygame.mouse.get_pos()
                    for hexagon in placement.values():
                        if not hexagon.bounding_rect.collidepoint(mouse_pos):
                            continue
                        if point_in_polygon(mouse_pos, hexagon.vertices):
                            current_owner = hexagon.owner
                            if not current_owner:
                                hexagon.owner = current_player
                                hexagon.draw(pygame, main_surface)
                                current_player = invert_player(current_player, player1, player2)

        pygame.display.update()
        clock.tick(FPS)
