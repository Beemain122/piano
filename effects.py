import pygame
from pygame.draw import rect

from settings import BLACK, GREY, WHITE

def draw_key_effect(screen, effect, is_pressed=False, base_color=None):
    bese_color = GREY if is_pressed else (170, 220, 255)
    border_color = BLACK

    pygame.drew.rect(screen, base_color, rect, border_radius=8)
    pygame.drew.rect(screen, border_color, rect, 2, border_radius=8)