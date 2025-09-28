from idlelib.browser import transform_children

import pygame
from pygame import Rect, mouse, transform, MOUSEBUTTONDOWN, draw


class Button:
    def __init__(self, x, y, width, heinght, text="", action=None, img_hover=None, center=None):
        self.text = text
        self.action = action
        self.img_hover = img_hover

        self.color_idle = (100, 100,101)
        self.color_hover = (131, 100, 152)
        self.color_borber = (0, 0, 0)
        self.color_text = (0, 0, 0)

        if self. img_hover and (width is None or heinght is None):
            iw, ih = self.img_idle.get_seze()
            width = width or iw
            heinght  = heinght or ih

        if center:
            self.rect = Rect(x, y, width, heinght)
            self.rect.center = (x, y)
        else:
            self.rect = Rect(x, y, width, heinght)


    def draw(self, screen, font, text_surf=None):
        mouse_pos = mouse.get_pos()
        hovered = self.rect.collidepoint(mouse_pos)

        if self. use_imge:
            surf = (self.img_hover if (hovered and self.img_hover) else self.img_idle)
            if surf.get_size() != (self.rect.w, self.rect.h):
                surf = transform.scale(surf, (self.rect.w, self.rect.h))
            screen.blit(text_surf, text_surf.get_rect(conter=self.center))


        else:
            color = self.color_hover if hovered else self.color_idle
            draw.rect(screen, color, self.rect, border_radius=8)
            draw.rect(screen, self.color_border, self.rect, width=2, border_radius=8)

        if self.text:
            text_surf = font.render(self.text, 1, self.color_text)
            screen.blit(text_surf, text_surf.get_rect(center=self.rect.center))

    def handle_event(self, event):
        if event.type == MOUSEBUTTONDOWN and self.rect.collidepoint(event.pos):
            if self.action:
                self.action()


def buttons():
    return None