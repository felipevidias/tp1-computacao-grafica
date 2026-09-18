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


def draw_selection_rectangle(
    surface,
    canvas,
    start,
    end
):
    """
    Desenha apenas a representacao visual
    da regiao de selecao.

    Nao participa dos algoritmos de rasterizacao.
    """

    if start is None or end is None:
        return

    x0, y0 = start
    x1, y1 = end

    min_x = min(x0, x1)
    max_x = max(x0, x1)

    min_y = min(y0, y1)
    max_y = max(y0, y1)

    screen_x = (
        canvas.rect.x
        + min_x * canvas.cell_size
    )

    screen_y = (
        canvas.rect.y
        + min_y * canvas.cell_size
    )

    width = (
        max_x - min_x + 1
    ) * canvas.cell_size

    height = (
        max_y - min_y + 1
    ) * canvas.cell_size

    overlay = pygame.Surface(
        (width, height),
        pygame.SRCALPHA
    )

    overlay.fill(
        (30, 120, 230, 45)
    )

    surface.blit(
        overlay,
        (screen_x, screen_y)
    )

    pygame.draw.rect(
        surface,
        (30, 120, 230),
        pygame.Rect(
            screen_x,
            screen_y,
            width,
            height
        ),
        width=2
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
        16
    )

    small_font = pygame.font.SysFont(
        "Arial",
        14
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

    # Selecao retangular.
    selection_start = None
    selection_end = None
    selecting = False

    status_message = (
        "Selecione uma ferramenta."
    )

    running = True

    while running:

        for event in pygame.event.get():

            # =================================
            # FECHAR
            # =================================

            if event.type == pygame.QUIT:

                running = False

            # =================================
            # MOVIMENTO DURANTE SELECAO
            # =================================

            elif (
                event.type
                == pygame.MOUSEMOTION
                and selecting
            ):

                grid_position = (
                    canvas.screen_to_grid(
                        event.pos
                    )
                )

                if grid_position is not None:

                    selection_end = (
                        grid_position
                    )

            # =================================
            # SOLTAR MOUSE
            # =================================

            elif (
                event.type
                == pygame.MOUSEBUTTONUP
            ):

                if (
                    event.button == 1
                    and selecting
                ):

                    grid_position = (
                        canvas.screen_to_grid(
                            event.pos
                        )
                    )

                    if grid_position is not None:

                        selection_end = (
                            grid_position
                        )

                    if (
                        selection_start
                        is not None
                        and selection_end
                        is not None
                    ):

                        scene.select_rectangle(
                            selection_start[0],
                            selection_start[1],
                            selection_end[0],
                            selection_end[1]
                        )

                        status_message = (
                            "Selecao concluida: "
                            f"{scene.selected_count()} "
                            "objeto(s)."
                        )

                        print(
                            status_message
                        )

                    selecting = False

            # =================================
            # CLIQUE
            # =================================

            elif (
                event.type
                == pygame.MOUSEBUTTONDOWN
            ):

                # -----------------------------
                # Clique direito:
                # finalizar poligono rapidamente
                # -----------------------------

                if (
                    event.button == 3
                    and current_tool == "polygon"
                ):

                    if scene.finish_polygon():

                        status_message = (
                            "Poligono finalizado."
                        )

                    else:

                        status_message = (
                            "Poligono precisa de "
                            "pelo menos 3 vertices."
                        )

                    print(
                        status_message
                    )

                    continue

                if event.button != 1:
                    continue

                # =================================
                # TOOLBAR
                # =================================

                action = toolbar.handle_click(
                    event.pos
                )

                # -----------------------------
                # LIMPAR
                # -----------------------------

                if action == "clear":

                    scene.clear()

                    selection_start = None
                    selection_end = None
                    selecting = False

                    status_message = (
                        "Cena limpa."
                    )

                    print(
                        status_message
                    )

                    continue

                # -----------------------------
                # FINALIZAR POLIGONO
                # -----------------------------

                if action == "finish_polygon":

                    if scene.finish_polygon():

                        status_message = (
                            "Poligono finalizado."
                        )

                    else:

                        status_message = (
                            "Adicione pelo menos "
                            "3 vertices."
                        )

                    print(
                        status_message
                    )

                    continue

                # -----------------------------
                # MUDAR FERRAMENTA
                # -----------------------------

                if action in (
                    "point",
                    "dda",
                    "bresenham",
                    "circle",
                    "polygon",
                    "select",
                ):

                    # Se trocar de ferramenta no meio
                    # de uma operacao, cancela a operacao.
                    scene.cancel_pending()

                    current_tool = action

                    selection_start = None
                    selection_end = None
                    selecting = False

                    tool_names = {
                        "point": "Ponto",
                        "dda": "Reta DDA",
                        "bresenham": "Reta Bresenham",
                        "circle": "Circunferencia Bresenham",
                        "polygon": "Poligono",
                        "select": "Selecao Retangular",
                    }

                    status_message = (
                        "Ferramenta: "
                        f"{tool_names[action]}"
                    )

                    print(
                        status_message
                    )

                    continue

                # =================================
                # CANVAS
                # =================================

                grid_position = (
                    canvas.screen_to_grid(
                        event.pos
                    )
                )

                if grid_position is None:
                    continue

                x, y = grid_position

                # =================================
                # PONTO
                # =================================

                if current_tool == "point":

                    scene.add_point(
                        x,
                        y
                    )

                    status_message = (
                        f"Ponto criado: ({x}, {y})"
                    )

                # =================================
                # RETAS
                # =================================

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

                    algorithm = (
                        "DDA"
                        if current_tool == "dda"
                        else "Bresenham"
                    )

                    if result == "start":

                        status_message = (
                            f"{algorithm}: "
                            "selecione o ponto final."
                        )

                    else:

                        status_message = (
                            f"Reta {algorithm} criada."
                        )

                # =================================
                # CIRCUNFERENCIA
                # =================================

                elif current_tool == "circle":

                    result = (
                        scene.start_or_finish_circle(
                            x,
                            y
                        )
                    )

                    if result == "center":

                        status_message = (
                            "Centro definido. "
                            "Clique para definir o raio."
                        )

                    else:

                        circle = (
                            scene.circles[-1]
                        )

                        status_message = (
                            "Circunferencia criada. "
                            f"Raio = {circle.radius}"
                        )

                # =================================
                # POLIGONO
                # =================================

                elif current_tool == "polygon":

                    scene.add_polygon_vertex(
                        x,
                        y
                    )

                    status_message = (
                        "Vertice adicionado. "
                        f"Total: "
                        f"{len(scene.pending_polygon_vertices)}"
                    )

                # =================================
                # SELECAO RETANGULAR
                # =================================

                elif current_tool == "select":

                    selection_start = (
                        x,
                        y
                    )

                    selection_end = (
                        x,
                        y
                    )

                    selecting = True

                    status_message = (
                        "Arraste para selecionar."
                    )

                print(
                    status_message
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

        # Grade.
        canvas.draw(
            screen
        )

        # Objetos.
        scene.draw(
            screen,
            canvas
        )

        # Retangulo sendo arrastado.
        if selecting:

            draw_selection_rectangle(
                screen,
                canvas,
                selection_start,
                selection_end
            )

        toolbar.draw(
            screen,
            title_font,
            normal_font
        )

        # =================================
        # INFORMACOES
        # =================================

        tool_names = {
            "point": "Ponto",
            "dda": "DDA",
            "bresenham": "Bresenham",
            "circle": "Circunferencia",
            "polygon": "Poligono",
            "select": "Selecionar",
        }

        current_label = normal_font.render(
            f"Atual: {tool_names[current_tool]}",
            True,
            (30, 90, 180)
        )

        screen.blit(
            current_label,
            (810, 485)
        )

        selected_label = normal_font.render(
            (
                "Selecionados: "
                f"{scene.selected_count()}"
            ),
            True,
            (
                200,
                55,
                55
            )
        )

        screen.blit(
            selected_label,
            (810, 515)
        )

        statistics = [
            f"Pontos: {len(scene.points)}",
            (
                "Retas: "
                f"{len(scene.dda_lines) + len(scene.bresenham_lines)}"
            ),
            f"Circulos: {len(scene.circles)}",
            f"Poligonos: {len(scene.polygons)}",
        ]

        y_position = 545

        for text in statistics:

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

        # =================================
        # STATUS
        # =================================

        status_title = small_font.render(
            "Status:",
            True,
            (60, 60, 60)
        )

        screen.blit(
            status_title,
            (810, 645)
        )

        # Limita visualmente o tamanho.
        display_status = (
            status_message
            if len(status_message) <= 24
            else status_message[:21] + "..."
        )

        status_label = small_font.render(
            display_status,
            True,
            (70, 70, 70)
        )

        screen.blit(
            status_label,
            (810, 668)
        )

        pygame.display.flip()

        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()
