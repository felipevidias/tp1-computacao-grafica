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

    # Ferramenta inicial.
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

                # Botao esquerdo
                if event.button == 1:

                    # ---------------------
                    # TOOLBAR
                    # ---------------------

                    action = toolbar.handle_click(
                        event.pos
                    )

                    if action == "clear":
                        scene.clear()

                        print(
                            "Cena limpa."
                        )

                        continue

                    if action == "point":
                        current_tool = "point"

                        scene.cancel_pending_line()

                        print(
                            "Ferramenta selecionada: Ponto"
                        )

                        continue

                    if action == "dda":
                        current_tool = "dda"

                        scene.cancel_pending_line()

                        print(
                            "Ferramenta selecionada: Reta DDA"
                        )

                        continue

                    # ---------------------
                    # CANVAS
                    # ---------------------

                    grid_position = canvas.screen_to_grid(
                        event.pos
                    )

                    if grid_position is None:
                        continue

                    x, y = grid_position

                    # ---------------------
                    # PONTO
                    # ---------------------

                    if current_tool == "point":
                        scene.add_point(
                            x,
                            y
                        )

                        print(
                            f"Ponto criado: ({x}, {y})"
                        )

                    # ---------------------
                    # DDA
                    # ---------------------

                    elif current_tool == "dda":

                        result = scene.add_dda_point(
                            x,
                            y
                        )

                        if result == "start":
                            print(
                                f"DDA inicio: ({x}, {y})"
                            )

                        elif result == "finish":
                            line = scene.lines[-1]

                            print(
                                "DDA reta criada: "
                                f"({line.start.x}, {line.start.y}) "
                                "-> "
                                f"({line.end.x}, {line.end.y})"
                            )

        # =================================
        # DESENHO
        # =================================

        screen.fill(
            BACKGROUND_COLOR
        )

        # ---------------------------------
        # Titulo
        # ---------------------------------

        title = title_font.render(
            "TP1 - Computacao Grafica",
            True,
            (30, 30, 30)
        )

        screen.blit(
            title,
            (20, 25)
        )

        # ---------------------------------
        # Canvas
        # ---------------------------------

        canvas.draw(
            screen
        )

        scene.draw(
            screen,
            canvas
        )

        # ---------------------------------
        # Toolbar
        # ---------------------------------

        toolbar.draw(
            screen,
            title_font,
            normal_font
        )

        tool_names = {
            "point": "Ponto",
            "dda": "Reta DDA"
        }

        active_label = normal_font.render(
            f"Ferramenta: {tool_names[current_tool]}",
            True,
            (30, 90, 180)
        )

        screen.blit(
            active_label,
            (810, 305)
        )

        # ---------------------------------
        # Instrucoes
        # ---------------------------------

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

        y_position = 345

        for line_text in instruction_text:
            label = small_font.render(
                line_text,
                True,
                (70, 70, 70)
            )

            screen.blit(
                label,
                (810, y_position)
            )

            y_position += 22

        # ---------------------------------
        # Estatisticas
        # ---------------------------------

        point_counter = normal_font.render(
            f"Pontos: {len(scene.points)}",
            True,
            (70, 70, 70)
        )

        screen.blit(
            point_counter,
            (810, 420)
        )

        line_counter = normal_font.render(
            f"Retas DDA: {len(scene.lines)}",
            True,
            (70, 70, 70)
        )

        screen.blit(
            line_counter,
            (810, 450)
        )

        # Primeiro extremo selecionado.
        if scene.pending_line_start is not None:
            pending = scene.pending_line_start

            pending_label = small_font.render(
                f"Inicio: ({pending.x}, {pending.y})",
                True,
                (200, 120, 20)
            )

            screen.blit(
                pending_label,
                (810, 490)
            )

        pygame.display.flip()

        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()
