import pygame

from src.core.scene import Scene
from src.ui.canvas import PixelCanvas
from src.ui.toolbar import Toolbar


WINDOW_WIDTH = 1000
WINDOW_HEIGHT = 720

BACKGROUND_COLOR = (245, 246, 248)


def main():

    pygame.init()

    screen = pygame.display.set_mode(
        (WINDOW_WIDTH, WINDOW_HEIGHT)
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

    canvas_rect = pygame.Rect(
        20,
        80,
        760,
        600
    )

    canvas = PixelCanvas(
        canvas_rect,
        cell_size=20
    )

    scene = Scene()

    toolbar = Toolbar()

    current_tool = "point"

    running = True

    while running:

        # =================================
        # EVENTOS
        # =================================

        for event in pygame.event.get():

            if event.type == pygame.QUIT:

                running = False

            if event.type == pygame.MOUSEBUTTONDOWN:

                if event.button != 1:
                    continue

                # =========================
                # TOOLBAR
                # =========================

                action = toolbar.handle_click(
                    event.pos
                )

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
                ):

                    current_tool = action

                    scene.cancel_pending_line()

                    tool_names_terminal = {
                        "point": "Ponto",
                        "dda": "Reta DDA",
                        "bresenham": "Reta Bresenham",
                    }

                    print(
                        "Ferramenta selecionada:",
                        tool_names_terminal[action]
                    )

                    continue

                # =========================
                # CANVAS
                # =========================

                grid_position = (
                    canvas.screen_to_grid(
                        event.pos
                    )
                )

                if grid_position is None:
                    continue

                x, y = grid_position

                # =========================
                # PONTO
                # =========================

                if current_tool == "point":

                    scene.add_point(
                        x,
                        y
                    )

                    print(
                        f"Ponto criado: ({x}, {y})"
                    )

                # =========================
                # DDA / BRESENHAM
                # =========================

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

                    algorithm_name = (
                        "DDA"
                        if current_tool == "dda"
                        else "Bresenham"
                    )

                    if result == "start":

                        print(
                            f"{algorithm_name} inicio: "
                            f"({x}, {y})"
                        )

                    elif result == "finish":

                        if current_tool == "dda":

                            line = (
                                scene.dda_lines[-1]
                            )

                        else:

                            line = (
                                scene.bresenham_lines[-1]
                            )

                        print(
                            f"{algorithm_name} reta criada: "
                            f"({line.start.x}, "
                            f"{line.start.y}) -> "
                            f"({line.end.x}, "
                            f"{line.end.y})"
                        )

        # =================================
        # DESENHO
        # =================================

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

        # =========================
        # FERRAMENTA ATUAL
        # =========================

        tool_names = {
            "point": "Ponto",
            "dda": "Reta DDA",
            "bresenham": "Reta Bresenham",
        }

        active_label = normal_font.render(
            f"Ferramenta: {tool_names[current_tool]}",
            True,
            (30, 90, 180)
        )

        screen.blit(
            active_label,
            (810, 360)
        )

        # =========================
        # INSTRUCOES
        # =========================

        if current_tool == "point":

            instruction_text = [
                "Clique no canvas",
                "para criar pontos."
            ]

        else:

            instruction_text = [
                "Clique no ponto inicial",
                "e depois no ponto final."
            ]

        y_position = 400

        for text in instruction_text:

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

        # =========================
        # ESTATISTICAS
        # =========================

        labels = [
            f"Pontos: {len(scene.points)}",
            f"Retas DDA: {len(scene.dda_lines)}",
            (
                "Retas Bresenham: "
                f"{len(scene.bresenham_lines)}"
            ),
        ]

        y_position = 475

        for text in labels:

            label = normal_font.render(
                text,
                True,
                (70, 70, 70)
            )

            screen.blit(
                label,
                (810, y_position)
            )

            y_position += 30

        # =========================
        # PRIMEIRO PONTO
        # =========================

        if scene.pending_line_start is not None:

            pending = (
                scene.pending_line_start
            )

            pending_label = small_font.render(
                (
                    "Inicio: "
                    f"({pending.x}, "
                    f"{pending.y})"
                ),
                True,
                (200, 120, 20)
            )

            screen.blit(
                pending_label,
                (810, 580)
            )

        pygame.display.flip()

        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()
