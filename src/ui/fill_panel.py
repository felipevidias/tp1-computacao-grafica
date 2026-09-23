import pygame

from src.ui.widgets import Button


class FillPanel:

    def __init__(
        self,
        x=1250,
        y=80
    ):
        self.rect = pygame.Rect(
            x,
            y,
            200,
            365
        )

        self.active_mode = None

        self.flood4 = Button(
            (
                x + 15,
                y + 55,
                170,
                38
            ),
            "Flood Fill 4"
        )

        self.flood8 = Button(
            (
                x + 15,
                y + 101,
                170,
                38
            ),
            "Flood Fill 8"
        )

        self.boundary4 = Button(
            (
                x + 15,
                y + 147,
                170,
                38
            ),
            "Boundary Fill 4"
        )

        self.boundary8 = Button(
            (
                x + 15,
                y + 193,
                170,
                38
            ),
            "Boundary Fill 8"
        )

        self.clear_button = Button(
            (
                x + 15,
                y + 251,
                170,
                34
            ),
            "Limpar Fill"
        )

        self.disable_button = Button(
            (
                x + 15,
                y + 293,
                170,
                34
            ),
            "Desativar Fill"
        )

    def handle_click(
        self,
        position
    ):

        if self.flood4.contains(
            position
        ):
            self.active_mode = (
                "flood",
                4
            )
            return "mode"

        if self.flood8.contains(
            position
        ):
            self.active_mode = (
                "flood",
                8
            )
            return "mode"

        if self.boundary4.contains(
            position
        ):
            self.active_mode = (
                "boundary",
                4
            )
            return "mode"

        if self.boundary8.contains(
            position
        ):
            self.active_mode = (
                "boundary",
                8
            )
            return "mode"

        if self.clear_button.contains(
            position
        ):
            return "clear"

        if self.disable_button.contains(
            position
        ):
            self.active_mode = None
            return "disable"

        return None

    def mode_name(self):

        if self.active_mode is None:
            return "Nenhum"

        algorithm, connectivity = (
            self.active_mode
        )

        name = (
            "Flood"
            if algorithm == "flood"
            else "Boundary"
        )

        return (
            f"{name} Fill "
            f"{connectivity}"
        )

    def draw(
        self,
        surface,
        title_font,
        normal_font,
        small_font
    ):

        pygame.draw.rect(
            surface,
            (238, 240, 243),
            self.rect,
            border_radius=8
        )

        pygame.draw.rect(
            surface,
            (180, 185, 190),
            self.rect,
            width=1,
            border_radius=8
        )

        title = title_font.render(
            "Preenchimento",
            True,
            (40, 40, 40)
        )

        surface.blit(
            title,
            (
                self.rect.x + 12,
                self.rect.y + 12
            )
        )

        self.flood4.draw(
            surface,
            normal_font
        )

        self.flood8.draw(
            surface,
            normal_font
        )

        self.boundary4.draw(
            surface,
            normal_font
        )

        self.boundary8.draw(
            surface,
            normal_font
        )

        self.clear_button.draw(
            surface,
            normal_font
        )

        self.disable_button.draw(
            surface,
            normal_font
        )

        active = small_font.render(
            "Ativo: "
            + self.mode_name(),
            True,
            (40, 100, 170)
        )

        surface.blit(
            active,
            (
                self.rect.x + 15,
                self.rect.y + 335
            )
        )
