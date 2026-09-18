import pygame

from src.ui.widgets import Button


class NumericStepper:
    """
    Controle numerico operado somente pelo mouse.

    Exemplo:
        TX
        [-]  3  [+]

    Isso permite informar parametros sem depender
    da entrada pelo teclado.
    """

    def __init__(
        self,
        label,
        x,
        y,
        width,
        value,
        step,
        minimum,
        maximum,
        decimals=0,
    ):
        self.label = label

        self.x = x
        self.y = y
        self.width = width

        self.value = value
        self.step = step

        self.minimum = minimum
        self.maximum = maximum

        self.decimals = decimals

        self.minus_button = Button(
            (x, y + 22, 34, 30),
            "-"
        )

        self.plus_button = Button(
            (
                x + width - 34,
                y + 22,
                34,
                30
            ),
            "+"
        )

        self.value_rect = pygame.Rect(
            x + 38,
            y + 22,
            width - 76,
            30
        )

    def set_value(self, value):

        value = max(
            self.minimum,
            min(
                self.maximum,
                value
            )
        )

        self.value = round(
            value,
            self.decimals
        )

    def handle_click(self, position):

        if self.minus_button.contains(position):

            self.set_value(
                self.value - self.step
            )

            return True

        if self.plus_button.contains(position):

            self.set_value(
                self.value + self.step
            )

            return True

        return False

    def formatted_value(self):

        if self.decimals == 0:
            return str(
                int(self.value)
            )

        return f"{self.value:.{self.decimals}f}"

    def draw(
        self,
        surface,
        font,
        small_font
    ):

        label = small_font.render(
            self.label,
            True,
            (55, 55, 55)
        )

        surface.blit(
            label,
            (self.x, self.y)
        )

        self.minus_button.draw(
            surface,
            font
        )

        self.plus_button.draw(
            surface,
            font
        )

        pygame.draw.rect(
            surface,
            (255, 255, 255),
            self.value_rect,
            border_radius=4
        )

        pygame.draw.rect(
            surface,
            (150, 150, 150),
            self.value_rect,
            width=1,
            border_radius=4
        )

        value_text = font.render(
            self.formatted_value(),
            True,
            (30, 30, 30)
        )

        value_position = value_text.get_rect(
            center=self.value_rect.center
        )

        surface.blit(
            value_text,
            value_position
        )


class TransformPanel:

    def __init__(
        self,
        x=995,
        y=55
    ):

        self.rect = pygame.Rect(
            x,
            y,
            245,
            625
        )

        # ---------------------------------
        # Translacao
        # ---------------------------------

        self.tx = NumericStepper(
            "TX",
            x + 10,
            y + 42,
            105,
            value=0,
            step=1,
            minimum=-20,
            maximum=20
        )

        self.ty = NumericStepper(
            "TY",
            x + 125,
            y + 42,
            105,
            value=0,
            step=1,
            minimum=-20,
            maximum=20
        )

        # ---------------------------------
        # Rotacao
        # ---------------------------------

        self.angle = NumericStepper(
            "Angulo (graus)",
            x + 10,
            y + 112,
            220,
            value=15,
            step=15,
            minimum=-180,
            maximum=180
        )

        # ---------------------------------
        # Escala
        # ---------------------------------

        self.sx = NumericStepper(
            "SX",
            x + 10,
            y + 182,
            105,
            value=1.0,
            step=0.25,
            minimum=0.25,
            maximum=4.0,
            decimals=2
        )

        self.sy = NumericStepper(
            "SY",
            x + 125,
            y + 182,
            105,
            value=1.0,
            step=0.25,
            minimum=0.25,
            maximum=4.0,
            decimals=2
        )

        # ---------------------------------
        # Aplicacao
        # ---------------------------------

        self.translate_button = Button(
            (
                x + 10,
                y + 252,
                220,
                34
            ),
            "Aplicar Translacao"
        )

        self.rotate_button = Button(
            (
                x + 10,
                y + 294,
                220,
                34
            ),
            "Aplicar Rotacao"
        )

        self.scale_button = Button(
            (
                x + 10,
                y + 336,
                220,
                34
            ),
            "Aplicar Escala"
        )

        # ---------------------------------
        # Reflexoes
        # ---------------------------------

        self.reflect_x_button = Button(
            (
                x + 10,
                y + 400,
                68,
                34
            ),
            "Ref. X"
        )

        self.reflect_y_button = Button(
            (
                x + 86,
                y + 400,
                68,
                34
            ),
            "Ref. Y"
        )

        self.reflect_xy_button = Button(
            (
                x + 162,
                y + 400,
                68,
                34
            ),
            "Ref. XY"
        )

        self.reset_button = Button(
            (
                x + 10,
                y + 454,
                220,
                34
            ),
            "Resetar Parametros"
        )

    def reset(self):

        self.tx.set_value(0)
        self.ty.set_value(0)

        self.angle.set_value(15)

        self.sx.set_value(1.0)
        self.sy.set_value(1.0)

    def handle_click(
        self,
        position
    ):

        controls = (
            self.tx,
            self.ty,
            self.angle,
            self.sx,
            self.sy,
        )

        for control in controls:

            if control.handle_click(
                position
            ):
                return "parameter"

        if self.translate_button.contains(position):
            return "translate"

        if self.rotate_button.contains(position):
            return "rotate"

        if self.scale_button.contains(position):
            return "scale"

        if self.reflect_x_button.contains(position):
            return "reflect_x"

        if self.reflect_y_button.contains(position):
            return "reflect_y"

        if self.reflect_xy_button.contains(position):
            return "reflect_xy"

        if self.reset_button.contains(position):
            return "reset"

        return None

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
            "Transformacoes",
            True,
            (40, 40, 40)
        )

        surface.blit(
            title,
            (
                self.rect.x + 10,
                self.rect.y + 8
            )
        )

        for control in (
            self.tx,
            self.ty,
            self.angle,
            self.sx,
            self.sy,
        ):

            control.draw(
                surface,
                normal_font,
                small_font
            )

        self.translate_button.draw(
            surface,
            normal_font
        )

        self.rotate_button.draw(
            surface,
            normal_font
        )

        self.scale_button.draw(
            surface,
            normal_font
        )

        reflection_title = small_font.render(
            "Reflexoes nos eixos do canvas",
            True,
            (65, 65, 65)
        )

        surface.blit(
            reflection_title,
            (
                self.rect.x + 10,
                self.rect.y + 380
            )
        )

        self.reflect_x_button.draw(
            surface,
            small_font
        )

        self.reflect_y_button.draw(
            surface,
            small_font
        )

        self.reflect_xy_button.draw(
            surface,
            small_font
        )

        self.reset_button.draw(
            surface,
            normal_font
        )

        help_lines = [
            "1. Crie os objetos",
            "2. Use Selecionar",
            "3. Ajuste os valores",
            "4. Clique em Aplicar",
        ]

        y = self.rect.y + 510

        for text in help_lines:

            label = small_font.render(
                text,
                True,
                (85, 85, 85)
            )

            surface.blit(
                label,
                (
                    self.rect.x + 12,
                    y
                )
            )

            y += 22
