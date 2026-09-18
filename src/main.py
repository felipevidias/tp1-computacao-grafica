import pygame

from src.core.scene import Scene
from src.ui.canvas import PixelCanvas
from src.ui.toolbar import Toolbar


WINDOW_WIDTH = 1000
WINDOW_HEIGHT = 720

BACKGROUND_COLOR = (
    245,
    246,
    248
)


def main():

    pygame.init()

    screen = pygame.display.set_mode(
        (
            WINDOW_WIDTH,
            WINDOW_HEIGHT
        )
    )

    pygame.display.set_caption(
        "TP1 - Computacao Grafica"
    )

    clock = pygame.time.Clock()

    title_font = pygame.font.SysFont(
        "Arial",
        26,
        bold=True
    )

    normal_font = pygame.font.SysFont(
        "Arial",
        17
    )

    small_font = pygame.font.SysFont(
        "Arial",
        15
    )

    canvas = PixelCanvas(
        pygame.Rect(
            20,
            80,
            760,
            600
        ),
        cell_size=20
    )

    scene = Scene()

    toolbar = Toolbar()

    current_tool = "point"

    running = True

    while running:

        for event in pygame.event.get():

            if event.type == pygame.QUIT:

                running = False

            if event.type != pygame.MOUSEBUTTONDOWN:
                continue

            if event.button != 1:
                continue

            action = toolbar.handle_click(
                event.pos
            )

            # =============================
            # TOOLBAR
            # =============================

            if action == "clear":

                scene.clear()

                print(
                    "Cena limpa."
                )

                continue

            if action in (
                "point",
                "dda",
                "bresenham",
                "circle",
            ):

                current_tool = action

                scene.cancel_pending()

                tool_names = {
                    "point": "Ponto",
                    "dda": "Reta DDA",
                    "bresenham": "Reta Bresenham",
                    "circle": "Circunferencia Bresenham",
                }

                print(
                    "Ferramenta selecionada:",
                    tool_names[action]
                )

                continue

            # =============================
            # CANVAS
            # =============================

            grid_position = (
                canvas.screen_to_grid(
                    event.pos
                )
            )

            if grid_position is None:
                continue

            x, y = grid_position

            # =============================
            # PONTO
            # =============================

            if current_tool == "point":

                scene.add_point(
                    x,
                    y
                )

                print(
                    f"Ponto criado: ({x}, {y})"
                )

            # =============================
            # RETAS
            # =============================

            elif current_tool in (
                "dda",
                "bresenham",
            ):

                result = (
                    scene.start_or_finish_line(
                        x,
                        y,
                        current_tool
                    )
                )

                name = (
                    "DDA"
                    if current_tool == "dda"
                    else "Bresenham"
                )

                if result == "start":

                    print(
                        f"{name} inicio: ({x}, {y})"
                    )

                else:

                    print(
                        f"{name}: reta concluida."
                    )

            # =============================
            # CIRCUNFERENCIA
            # =============================

            elif current_tool == "circle":

                result = (
                    scene.start_or_finish_circle(
                        x,
                        y
                    )
                )

                if result == "center":

                    print(
                        "Centro da circunferencia:",
                        f"({x}, {y})"
                    )

                else:

                    circle = (
                        scene.circles[-1]
                    )

                    print(
                        "Circunferencia criada:",
                        f"centro=({circle.center.x}, "
                        f"{circle.center.y}), "
                        f"raio={circle.radius}"
                    )

        # =============================
        # DESENHO
        # =============================

        screen.fill(
            BACKGROUND_COLOR
        )

        title = title_font.render(
            "TP1 - Computacao Grafica",
            True,
            (30, 30, 30)
        )

        screen.blit(
            title,
            (20, 25)
        )

        canvas.draw(
            screen
        )

        scene.draw(
            screen,
            canvas
        )

        toolbar.draw(
            screen,
            title_font,
            normal_font
        )

        tool_names = {
            "point": "Ponto",
            "dda": "Reta DDA",
            "bresenham": "Reta Bresenham",
            "circle": "Circunferencia",
        }

        active = normal_font.render(
            f"Ferramenta: {tool_names[current_tool]}",
            True,
            (30, 90, 180)
        )

        screen.blit(
            active,
            (810, 380)
        )

        if current_tool == "circle":

            instructions = [
                "1o clique: centro",
                "2o clique: raio"
            ]

        elif current_tool in (
            "dda",
            "bresenham",
        ):

            instructions = [
                "1o clique: inicio",
                "2o clique: fim"
            ]

        else:

            instructions = [
                "Clique no canvas",
                "para criar um ponto."
            ]

        y_position = 420

        for text in instructions:

            label = small_font.render(
                text,
                True,
                (70, 70, 70)
            )

            screen.blit(
                label,
                (810, y_position)
            )

            y_position += 22

        statistics = [
            f"Pontos: {len(scene.points)}",
            f"DDA: {len(scene.dda_lines)}",
            f"Bresenham: {len(scene.bresenham_lines)}",
            f"Circulos: {len(scene.circles)}",
        ]

        y_position = 490

        for text in statistics:

            label = normal_font.render(
                text,
                True,
                (70, 70, 70)
            )

            screen.blit(
                label,
                (810, y_position)
            )

            y_position += 28

        pygame.display.flip()

        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()
