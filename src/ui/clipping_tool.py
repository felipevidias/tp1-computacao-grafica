import math
import pygame

from src.algorithms.clipping import (
    cohen_sutherland,
    liang_barsky,
)
from src.algorithms.rasterization import bresenham_line
from src.ui.widgets import Button


class ClippingTool:
    """
    Controla a janela grafica de recorte e a
    visualizacao dos resultados.

    A cena original nunca e alterada.
    O trecho aceito e desenhado como uma
    sobreposicao sobre as retas originais.
    """

    def __init__(self):

        self.define_button = Button(
            (330, 25, 130, 34),
            "Janela Recorte"
        )

        self.cohen_button = Button(
            (468, 25, 145, 34),
            "Cohen-Sutherland"
        )

        self.liang_button = Button(
            (621, 25, 145, 34),
            "Liang-Barsky"
        )

        self.defining = False
        self.dragging = False

        self.start = None
        self.end = None

        # xmin, ymin, xmax, ymax
        self.window = None

        # None | "cohen" | "liang"
        self.algorithm = None

    # =====================================================
    # AUXILIARES
    # =====================================================

    @staticmethod
    def _normalize_window(start, end):

        x0, y0 = start
        x1, y1 = end

        return (
            min(x0, x1),
            min(y0, y1),
            max(x0, x1),
            max(y0, y1),
        )

    @staticmethod
    def _round_coordinate(value):

        if value >= 0:
            return math.floor(value + 0.5)

        return math.ceil(value - 0.5)

    @staticmethod
    def _all_lines(scene):

        return (
            list(scene.dda_lines)
            + list(scene.bresenham_lines)
        )

    def clear_result(self):

        self.algorithm = None

    # =====================================================
    # RECORTE
    # =====================================================

    def _clip_line(self, line):

        if self.window is None:
            return None

        xmin, ymin, xmax, ymax = self.window

        args = (
            line.start.x,
            line.start.y,
            line.end.x,
            line.end.y,
            xmin,
            ymin,
            xmax,
            ymax,
        )

        if self.algorithm == "cohen":

            return cohen_sutherland(
                *args
            )

        if self.algorithm == "liang":

            return liang_barsky(
                *args
            )

        return None

    def clipping_statistics(self, scene):

        if (
            self.window is None
            or self.algorithm is None
        ):

            return 0, 0

        accepted = 0
        rejected = 0

        for line in self._all_lines(scene):

            result = self._clip_line(
                line
            )

            if result is None:
                rejected += 1
            else:
                accepted += 1

        return accepted, rejected

    # =====================================================
    # EVENTOS
    # =====================================================

    def handle_event(
        self,
        event,
        canvas,
        scene
    ):
        """
        Retorna:

            (evento_consumido, mensagem)
        """

        # -------------------------------------
        # Movimento durante definicao
        # -------------------------------------

        if (
            event.type == pygame.MOUSEMOTION
            and self.dragging
        ):

            position = canvas.screen_to_grid(
                event.pos
            )

            if position is not None:
                self.end = position

            return True, None

        # -------------------------------------
        # Soltar mouse
        # -------------------------------------

        if (
            event.type == pygame.MOUSEBUTTONUP
            and event.button == 1
            and self.dragging
        ):

            position = canvas.screen_to_grid(
                event.pos
            )

            if position is not None:
                self.end = position

            self.dragging = False
            self.defining = False

            if (
                self.start is not None
                and self.end is not None
            ):

                self.window = self._normalize_window(
                    self.start,
                    self.end
                )

                self.algorithm = None

                xmin, ymin, xmax, ymax = (
                    self.window
                )

                return (
                    True,
                    (
                        "Janela de recorte definida: "
                        f"({xmin},{ymin}) ate "
                        f"({xmax},{ymax})."
                    )
                )

            return True, None

        if (
            event.type
            != pygame.MOUSEBUTTONDOWN
            or event.button != 1
        ):

            return False, None

        # -------------------------------------
        # Botoes superiores
        # -------------------------------------

        if self.define_button.contains(
            event.pos
        ):

            self.defining = True
            self.dragging = False

            self.start = None
            self.end = None

            self.algorithm = None

            return (
                True,
                "Arraste no canvas para definir a janela de recorte."
            )

        if self.cohen_button.contains(
            event.pos
        ):

            if self.window is None:

                return (
                    True,
                    "Defina primeiro a janela de recorte."
                )

            self.algorithm = "cohen"

            accepted, rejected = (
                self.clipping_statistics(
                    scene
                )
            )

            return (
                True,
                (
                    "Cohen-Sutherland: "
                    f"{accepted} aceita(s), "
                    f"{rejected} rejeitada(s)."
                )
            )

        if self.liang_button.contains(
            event.pos
        ):

            if self.window is None:

                return (
                    True,
                    "Defina primeiro a janela de recorte."
                )

            self.algorithm = "liang"

            accepted, rejected = (
                self.clipping_statistics(
                    scene
                )
            )

            return (
                True,
                (
                    "Liang-Barsky: "
                    f"{accepted} aceita(s), "
                    f"{rejected} rejeitada(s)."
                )
            )

        # -------------------------------------
        # Inicio do drag da janela
        # -------------------------------------

        if self.defining:

            position = canvas.screen_to_grid(
                event.pos
            )

            if position is not None:

                self.start = position
                self.end = position

                self.dragging = True

                return (
                    True,
                    "Definindo janela de recorte..."
                )

        return False, None

    # =====================================================
    # DESENHO
    # =====================================================

    @staticmethod
    def _grid_center(
        canvas,
        x,
        y
    ):

        return (
            canvas.rect.x
            + (x + 0.5)
            * canvas.cell_size,
            canvas.rect.y
            + (y + 0.5)
            * canvas.cell_size,
        )

    def _draw_window(
        self,
        surface,
        canvas,
        window,
        preview=False
    ):

        xmin, ymin, xmax, ymax = window

        x0, y0 = self._grid_center(
            canvas,
            xmin,
            ymin
        )

        x1, y1 = self._grid_center(
            canvas,
            xmax,
            ymax
        )

        left = min(x0, x1)
        top = min(y0, y1)

        width = max(
            1,
            abs(x1 - x0)
        )

        height = max(
            1,
            abs(y1 - y0)
        )

        rect = pygame.Rect(
            round(left),
            round(top),
            round(width),
            round(height),
        )

        fill = pygame.Surface(
            (
                max(1, rect.width),
                max(1, rect.height)
            ),
            pygame.SRCALPHA
        )

        alpha = (
            25
            if not preview
            else 45
        )

        fill.fill(
            (
                255,
                160,
                20,
                alpha
            )
        )

        surface.blit(
            fill,
            rect.topleft
        )

        pygame.draw.rect(
            surface,
            (
                230,
                125,
                15
            ),
            rect,
            width=2
        )

    def _draw_clipped_lines(
        self,
        surface,
        canvas,
        scene
    ):

        if (
            self.algorithm is None
            or self.window is None
        ):
            return

        # Resultado destacado.
        result_color = (
            20,
            190,
            95
        )

        for line in self._all_lines(
            scene
        ):

            result = self._clip_line(
                line
            )

            if result is None:
                continue

            (
                (x0, y0),
                (x1, y1)
            ) = result

            x0 = self._round_coordinate(
                x0
            )

            y0 = self._round_coordinate(
                y0
            )

            x1 = self._round_coordinate(
                x1
            )

            y1 = self._round_coordinate(
                y1
            )

            pixels = bresenham_line(
                x0,
                y0,
                x1,
                y1
            )

            for x, y in pixels:

                canvas.draw_pixel(
                    surface,
                    x,
                    y,
                    result_color
                )

    def draw(
        self,
        surface,
        canvas,
        scene,
        font
    ):

        # -------------------------------------
        # Botoes
        # -------------------------------------

        self.define_button.draw(
            surface,
            font
        )

        self.cohen_button.draw(
            surface,
            font
        )

        self.liang_button.draw(
            surface,
            font
        )

        # -------------------------------------
        # Janela definitiva
        # -------------------------------------

        if self.window is not None:

            self._draw_window(
                surface,
                canvas,
                self.window
            )

        # -------------------------------------
        # Preview durante drag
        # -------------------------------------

        if (
            self.dragging
            and self.start is not None
            and self.end is not None
        ):

            preview_window = (
                self._normalize_window(
                    self.start,
                    self.end
                )
            )

            self._draw_window(
                surface,
                canvas,
                preview_window,
                preview=True
            )

        # -------------------------------------
        # Resultado
        # -------------------------------------

        self._draw_clipped_lines(
            surface,
            canvas,
            scene
        )

        if (
            self.algorithm is not None
            and self.window is not None
        ):

            accepted, rejected = (
                self.clipping_statistics(
                    scene
                )
            )

            algorithm_name = (
                "Cohen-Sutherland"
                if self.algorithm == "cohen"
                else "Liang-Barsky"
            )

            text = font.render(
                (
                    f"{algorithm_name} | "
                    f"Aceitas: {accepted} | "
                    f"Rejeitadas: {rejected}"
                ),
                True,
                (40, 110, 70)
            )

            surface.blit(
                text,
                (330, 62)
            )
