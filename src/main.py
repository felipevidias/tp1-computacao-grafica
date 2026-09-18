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

    running = True

    while running:

        # -----------------------------
        # EVENTOS
        # -----------------------------

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.MOUSEBUTTONDOWN:

                # Botao esquerdo
                if event.button == 1:

                    action = toolbar.handle_click(
                        event.pos
                    )

                    if action == "clear":
                        scene.clear()
                        continue

                    grid_position = canvas.screen_to_grid(
                        event.pos
                    )

                    if grid_position is not None:
                        x, y = grid_position

                        scene.add_point(
                            x,
                            y
                        )

                        print(
                            f"Ponto criado: ({x}, {y})"
                        )

        # -----------------------------
        # DESENHO
        # -----------------------------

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

        canvas.draw(screen)

        scene.draw(
            screen,
            canvas
        )

        toolbar.draw(
            screen,
            title_font,
            normal_font
        )

        instructions = normal_font.render(
            "Clique em uma celula para criar um ponto.",
            True,
            (70, 70, 70)
        )

        screen.blit(
            instructions,
            (810, 190)
        )

        point_counter = normal_font.render(
            f"Pontos: {len(scene.points)}",
            True,
            (70, 70, 70)
        )

        screen.blit(
            point_counter,
            (810, 225)
        )

        pygame.display.flip()

        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()
