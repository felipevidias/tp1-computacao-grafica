import pygame


class Button:
    def __init__(self, rect, text):
        self.rect = pygame.Rect(rect)
        self.text = text

        self.background = (235, 235, 235)
        self.hover_background = (215, 215, 215)
        self.border = (80, 80, 80)
        self.text_color = (30, 30, 30)

    def contains(self, position):
        return self.rect.collidepoint(position)

    def draw(self, surface, font):
        mouse_position = pygame.mouse.get_pos()

        color = (
            self.hover_background
            if self.contains(mouse_position)
            else self.background
        )

        pygame.draw.rect(
            surface,
            color,
            self.rect,
            border_radius=6
        )

        pygame.draw.rect(
            surface,
            self.border,
            self.rect,
            width=1,
            border_radius=6
        )

        label = font.render(
            self.text,
            True,
            self.text_color
        )

        label_rect = label.get_rect(
            center=self.rect.center
        )

        surface.blit(label, label_rect)
