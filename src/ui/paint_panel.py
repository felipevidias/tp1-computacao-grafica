import pygame

from src.core.paint_controller import (
    delete_selected,
    erase_brush,
    paint_brush,
    recolor_selected,
    sample_scene_color,
)

from src.ui.widgets import Button


class PaintPanel:

    PALETTE = [
        (20, 20, 20),
        (255, 255, 255),
        (220, 50, 50),
        (45, 170, 75),
        (40, 100, 220),
        (245, 200, 45),
        (25, 190, 205),
        (205, 60, 190),
    ]

    def __init__(
        self,
        x=1250,
        y=455
    ):

        self.rect = pygame.Rect(
            x,
            y,
            200,
            245
        )

        self.current_color = (
            20,
            20,
            20
        )

        self.active_tool = None
        self.brush_size = 1

        # ----------------------------
        # PALETA
        # ----------------------------

        self.swatches = []

        swatch_size = 20
        gap = 3

        for index, color in enumerate(
            self.PALETTE
        ):

            rect = pygame.Rect(
                x + 10
                + index
                * (
                    swatch_size
                    + gap
                ),
                y + 31,
                swatch_size,
                swatch_size
            )

            self.swatches.append(
                (
                    rect,
                    color
                )
            )

        # ----------------------------
        # RGB
        # ----------------------------

        self.channel_buttons = {}

        labels = [
            "R",
            "G",
            "B",
        ]

        for row, label in enumerate(
            labels
        ):

            row_y = (
                y + 60
                + row * 25
            )

            self.channel_buttons[
                (row, -1)
            ] = Button(
                (
                    x + 24,
                    row_y,
                    28,
                    21
                ),
                "-"
            )

            self.channel_buttons[
                (row, +1)
            ] = Button(
                (
                    x + 155,
                    row_y,
                    28,
                    21
                ),
                "+"
            )

        # ----------------------------
        # TOOLS
        # ----------------------------

        self.brush_button = Button(
            (
                x + 10,
                y + 138,
                85,
                28
            ),
            "Pincel"
        )

        self.eraser_button = Button(
            (
                x + 105,
                y + 138,
                85,
                28
            ),
            "Borracha"
        )

        self.picker_button = Button(
            (
                x + 10,
                y + 171,
                85,
                28
            ),
            "Conta-gotas"
        )

        self.recolor_button = Button(
            (
                x + 105,
                y + 171,
                85,
                28
            ),
            "Aplicar cor"
        )

        self.size_minus = Button(
            (
                x + 10,
                y + 207,
                30,
                25
            ),
            "-"
        )

        self.size_plus = Button(
            (
                x + 95,
                y + 207,
                30,
                25
            ),
            "+"
        )

        self.delete_button = Button(
            (
                x + 132,
                y + 207,
                58,
                25
            ),
            "Excluir"
        )

    def set_color(
        self,
        color
    ):

        self.current_color = tuple(
            max(
                0,
                min(
                    255,
                    int(value)
                )
            )
            for value
            in color[:3]
        )

    def _change_channel(
        self,
        channel,
        delta
    ):

        values = list(
            self.current_color
        )

        values[channel] = max(
            0,
            min(
                255,
                values[channel]
                + delta
            )
        )

        self.current_color = tuple(
            values
        )

    def _panel_click(
        self,
        position,
        scene
    ):

        # Paleta
        for rect, color in self.swatches:

            if rect.collidepoint(
                position
            ):

                self.set_color(
                    color
                )

                return (
                    True,
                    (
                        "Cor selecionada: "
                        f"RGB{self.current_color}"
                    ),
                    False
                )

        # RGB
        for (
            channel,
            direction
        ), button in (
            self.channel_buttons.items()
        ):

            if button.contains(
                position
            ):

                self._change_channel(
                    channel,
                    15 * direction
                )

                return (
                    True,
                    (
                        "Cor atual: "
                        f"RGB{self.current_color}"
                    ),
                    False
                )

        # Ferramentas
        if self.brush_button.contains(
            position
        ):

            self.active_tool = (
                "brush"
            )

            return (
                True,
                "Pincel ativado.",
                False
            )

        if self.eraser_button.contains(
            position
        ):

            self.active_tool = (
                "eraser"
            )

            return (
                True,
                "Borracha ativada.",
                False
            )

        if self.picker_button.contains(
            position
        ):

            self.active_tool = (
                "picker"
            )

            return (
                True,
                "Conta-gotas: clique em uma cor no canvas.",
                False
            )

        if self.recolor_button.contains(
            position
        ):

            count = recolor_selected(
                scene,
                self.current_color
            )

            return (
                True,
                (
                    "Cor aplicada a "
                    f"{count} objeto(s)."
                ),
                count > 0
            )

        if self.size_minus.contains(
            position
        ):

            self.brush_size = max(
                1,
                self.brush_size - 2
            )

            return (
                True,
                (
                    "Tamanho do pincel: "
                    f"{self.brush_size}"
                ),
                False
            )

        if self.size_plus.contains(
            position
        ):

            self.brush_size = min(
                5,
                self.brush_size + 2
            )

            return (
                True,
                (
                    "Tamanho do pincel: "
                    f"{self.brush_size}"
                ),
                False
            )

        if self.delete_button.contains(
            position
        ):

            count = delete_selected(
                scene
            )

            return (
                True,
                (
                    f"{count} objeto(s) "
                    "excluido(s)."
                ),
                count > 0
            )

        return (
            False,
            None,
            False
        )

    def handle_event(
        self,
        event,
        canvas,
        scene
    ):

        # --------------------------------
        # CLIQUE
        # --------------------------------

        if (
            event.type
            == pygame.MOUSEBUTTONDOWN
            and
            event.button == 1
        ):

            if self.rect.collidepoint(
                event.pos
            ):

                return self._panel_click(
                    event.pos,
                    scene
                )

            grid = (
                canvas.screen_to_grid(
                    event.pos
                )
            )

            if (
                grid is None
                or self.active_tool
                is None
            ):

                return (
                    False,
                    None,
                    False
                )

            x, y = grid

            if (
                self.active_tool
                == "brush"
            ):

                paint_brush(
                    scene,
                    x,
                    y,
                    self.current_color,
                    self.brush_size,
                    canvas.cols,
                    canvas.rows
                )

                return (
                    True,
                    (
                        "Pintando com "
                        f"RGB{self.current_color}."
                    ),
                    True
                )

            if (
                self.active_tool
                == "eraser"
            ):

                removed = (
                    erase_brush(
                        scene,
                        x,
                        y,
                        self.brush_size
                    )
                )

                return (
                    True,
                    (
                        "Borracha: "
                        f"{removed} pixel(s)."
                    ),
                    removed > 0
                )

            if (
                self.active_tool
                == "picker"
            ):

                color = (
                    sample_scene_color(
                        scene,
                        x,
                        y
                    )
                )

                self.set_color(
                    color
                )

                self.active_tool = None

                return (
                    True,
                    (
                        "Cor capturada: "
                        f"RGB{self.current_color}"
                    ),
                    False
                )

        # --------------------------------
        # ARRASTAR PINCEL / BORRACHA
        # --------------------------------

        if (
            event.type
            == pygame.MOUSEMOTION
            and
            event.buttons[0]
            and
            self.active_tool
            in (
                "brush",
                "eraser"
            )
        ):

            grid = (
                canvas.screen_to_grid(
                    event.pos
                )
            )

            if grid is None:

                return (
                    False,
                    None,
                    False
                )

            x, y = grid

            if (
                self.active_tool
                == "brush"
            ):

                paint_brush(
                    scene,
                    x,
                    y,
                    self.current_color,
                    self.brush_size,
                    canvas.cols,
                    canvas.rows
                )

                return (
                    True,
                    None,
                    True
                )

            removed = erase_brush(
                scene,
                x,
                y,
                self.brush_size
            )

            return (
                True,
                None,
                removed > 0
            )

        return (
            False,
            None,
            False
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
            "Cores / Paint",
            True,
            (40, 40, 40)
        )

        surface.blit(
            title,
            (
                self.rect.x + 10,
                self.rect.y + 6
            )
        )

        # Paleta
        for rect, color in self.swatches:

            pygame.draw.rect(
                surface,
                color,
                rect
            )

            pygame.draw.rect(
                surface,
                (80, 80, 80),
                rect,
                width=1
            )

        # RGB
        labels = [
            ("R", 0),
            ("G", 1),
            ("B", 2),
        ]

        for row, (
            label,
            channel
        ) in enumerate(
            labels
        ):

            y = (
                self.rect.y
                + 60
                + row * 25
            )

            label_surface = (
                small_font.render(
                    label,
                    True,
                    (50, 50, 50)
                )
            )

            surface.blit(
                label_surface,
                (
                    self.rect.x + 8,
                    y + 3
                )
            )

            self.channel_buttons[
                (channel, -1)
            ].draw(
                surface,
                small_font
            )

            self.channel_buttons[
                (channel, +1)
            ].draw(
                surface,
                small_font
            )

            value = (
                small_font.render(
                    str(
                        self.current_color[
                            channel
                        ]
                    ),
                    True,
                    (30, 30, 30)
                )
            )

            value_rect = value.get_rect(
                center=(
                    self.rect.x + 104,
                    y + 11
                )
            )

            surface.blit(
                value,
                value_rect
            )

        preview = pygame.Rect(
            self.rect.x + 58,
            self.rect.y + 60,
            91,
            67
        )

        pygame.draw.rect(
            surface,
            self.current_color,
            preview,
            width=3
        )

        self.brush_button.draw(
            surface,
            small_font
        )

        self.eraser_button.draw(
            surface,
            small_font
        )

        self.picker_button.draw(
            surface,
            small_font
        )

        self.recolor_button.draw(
            surface,
            small_font
        )

        self.size_minus.draw(
            surface,
            small_font
        )

        size_text = (
            small_font.render(
                (
                    "Pincel "
                    f"{self.brush_size}"
                ),
                True,
                (50, 50, 50)
            )
        )

        surface.blit(
            size_text,
            (
                self.rect.x + 44,
                self.rect.y + 213
            )
        )

        self.size_plus.draw(
            surface,
            small_font
        )

        self.delete_button.draw(
            surface,
            small_font
        )
