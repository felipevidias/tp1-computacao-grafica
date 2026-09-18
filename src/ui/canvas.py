import pygame


class PixelCanvas:

    def __init__(
        self,
        rect: pygame.Rect,
        cell_size: int = 20
    ):

        self.rect = rect

        self.cell_size = cell_size

        self.cols = (
            rect.width
            // cell_size
        )

        self.rows = (
            rect.height
            // cell_size
        )

        self.background_color = (
            255,
            255,
            255
        )

        self.grid_color = (
            225,
            225,
            225
        )

        self.border_color = (
            40,
            40,
            40
        )

        self.pixel_color = (
            30,
            90,
            200
        )

    def screen_to_grid(
        self,
        position
    ):

        if not self.rect.collidepoint(
            position
        ):

            return None

        mouse_x, mouse_y = position

        relative_x = (
            mouse_x
            - self.rect.x
        )

        relative_y = (
            mouse_y
            - self.rect.y
        )

        grid_x = (
            relative_x
            // self.cell_size
        )

        grid_y = (
            relative_y
            // self.cell_size
        )

        if (
            0 <= grid_x < self.cols
            and
            0 <= grid_y < self.rows
        ):

            return (
                grid_x,
                grid_y
            )

        return None

    def grid_to_screen(
        self,
        x,
        y
    ):

        screen_x = (
            self.rect.x
            + x * self.cell_size
        )

        screen_y = (
            self.rect.y
            + y * self.cell_size
        )

        return (
            screen_x,
            screen_y
        )

    def axis_origin(self):
        """
        Origem cartesiana usada para reflexoes.

        Como existem 38 x 30 celulas, a origem
        fica exatamente no centro geometrico:

            X = 18.5
            Y = 14.5

        Isso mantem a simetria da grade.
        """

        return (
            (self.cols - 1) / 2,
            (self.rows - 1) / 2,
        )

    def draw(
        self,
        surface
    ):

        pygame.draw.rect(
            surface,
            self.background_color,
            self.rect
        )

        for col in range(
            self.cols + 1
        ):

            x = (
                self.rect.x
                + col * self.cell_size
            )

            pygame.draw.line(
                surface,
                self.grid_color,
                (
                    x,
                    self.rect.top
                ),
                (
                    x,
                    self.rect.bottom
                )
            )

        for row in range(
            self.rows + 1
        ):

            y = (
                self.rect.y
                + row * self.cell_size
            )

            pygame.draw.line(
                surface,
                self.grid_color,
                (
                    self.rect.left,
                    y
                ),
                (
                    self.rect.right,
                    y
                )
            )

        pygame.draw.rect(
            surface,
            self.border_color,
            self.rect,
            2
        )

    def draw_axes(
        self,
        surface
    ):
        """
        Desenha os eixos cartesianos apenas
        como referencia visual da interface.

        Nao substitui nenhum algoritmo
        solicitado no trabalho.
        """

        origin_x, origin_y = (
            self.axis_origin()
        )

        screen_x = round(
            self.rect.x
            + (
                origin_x + 0.5
            ) * self.cell_size
        )

        screen_y = round(
            self.rect.y
            + (
                origin_y + 0.5
            ) * self.cell_size
        )

        axis_color = (
            125,
            135,
            150
        )

        # Eixo Y
        pygame.draw.line(
            surface,
            axis_color,
            (
                screen_x,
                self.rect.top
            ),
            (
                screen_x,
                self.rect.bottom
            ),
            2
        )

        # Eixo X
        pygame.draw.line(
            surface,
            axis_color,
            (
                self.rect.left,
                screen_y
            ),
            (
                self.rect.right,
                screen_y
            ),
            2
        )

    def draw_pixel(
        self,
        surface,
        x,
        y,
        color=None
    ):

        if not (
            0 <= x < self.cols
            and
            0 <= y < self.rows
        ):

            return

        color = (
            color
            or self.pixel_color
        )

        pixel_rect = pygame.Rect(
            (
                self.rect.x
                + x * self.cell_size
                + 1
            ),
            (
                self.rect.y
                + y * self.cell_size
                + 1
            ),
            self.cell_size - 1,
            self.cell_size - 1
        )

        pygame.draw.rect(
            surface,
            color,
            pixel_rect
        )
