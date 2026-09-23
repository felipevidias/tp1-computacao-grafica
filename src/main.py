import pygame

from src.core.scene import Scene

from src.core.transform_controller import (
    reflect_selected,
    rotate_selected,
    scale_selected,
    translate_selected,
)

from src.ui.canvas import PixelCanvas
from src.ui.toolbar import Toolbar
from src.ui.transform_panel import TransformPanel
from src.ui.clipping_tool import ClippingTool
from src.core.history import HistoryManager
from src.core.persistence import load_scene, save_scene
from src.ui.project_actions import ProjectActions
from src.ui.help_panel import HelpPanel
from src.ui.fill_panel import FillPanel
from src.ui.paint_panel import PaintPanel
from src.core.fill_controller import apply_fill


WINDOW_WIDTH = 1470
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

    if (
        start is None
        or end is None
    ):
        return

    x0, y0 = start
    x1, y1 = end

    min_x = min(
        x0,
        x1
    )

    max_x = max(
        x0,
        x1
    )

    min_y = min(
        y0,
        y1
    )

    max_y = max(
        y0,
        y1
    )

    screen_x = (
        canvas.rect.x
        + min_x
        * canvas.cell_size
    )

    screen_y = (
        canvas.rect.y
        + min_y
        * canvas.cell_size
    )

    width = (
        max_x
        - min_x
        + 1
    ) * canvas.cell_size

    height = (
        max_y
        - min_y
        + 1
    ) * canvas.cell_size

    overlay = pygame.Surface(
        (
            width,
            height
        ),
        pygame.SRCALPHA
    )

    overlay.fill(
        (
            30,
            120,
            230,
            45
        )
    )

    surface.blit(
        overlay,
        (
            screen_x,
            screen_y
        )
    )

    pygame.draw.rect(
        surface,
        (
            30,
            120,
            230
        ),
        pygame.Rect(
            screen_x,
            screen_y,
            width,
            height
        ),
        width=2
    )


def perform_transformation(
    action,
    scene,
    canvas,
    transform_panel
):

    if action == "reset":

        transform_panel.reset()

        return (
            "Parametros restaurados."
        )

    if action == "parameter":

        return (
            "Parametro alterado."
        )

    if scene.selected_count() == 0:

        return (
            "Selecione pelo menos um objeto."
        )

    if action == "translate":

        affected = translate_selected(
            scene,
            transform_panel.tx.value,
            transform_panel.ty.value
        )

        return (
            "Translacao aplicada "
            f"(TX={transform_panel.tx.formatted_value()}, "
            f"TY={transform_panel.ty.formatted_value()}). "
            f"Elementos: {affected}"
        )

    if action == "rotate":

        affected = rotate_selected(
            scene,
            transform_panel.angle.value
        )

        return (
            "Rotacao aplicada: "
            f"{transform_panel.angle.formatted_value()} graus. "
            f"Elementos: {affected}"
        )

    if action == "scale":

        result = scale_selected(
            scene,
            transform_panel.sx.value,
            transform_panel.sy.value
        )

        message = (
            "Escala aplicada "
            f"(SX={transform_panel.sx.formatted_value()}, "
            f"SY={transform_panel.sy.formatted_value()})."
        )

        if (
            result["skipped_circles"]
            > 0
        ):

            message += (
                " Circunferencia ignorada "
                "em escala nao uniforme."
            )

        return message

    origin_x, origin_y = (
        canvas.axis_origin()
    )

    axis_map = {
        "reflect_x": "x",
        "reflect_y": "y",
        "reflect_xy": "xy",
    }

    if action in axis_map:

        axis = axis_map[action]

        affected = reflect_selected(
            scene,
            axis,
            origin_x,
            origin_y
        )

        return (
            f"Reflexao {axis.upper()} aplicada. "
            f"Elementos: {affected}"
        )

    return None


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
        25,
        bold=True
    )

    normal_font = pygame.font.SysFont(
        "Arial",
        15
    )

    small_font = pygame.font.SysFont(
        "Arial",
        13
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

    transform_panel = (
        TransformPanel()
    )

    clipping_tool = ClippingTool()

    history = HistoryManager(scene)
    project_actions = ProjectActions()
    help_panel = HelpPanel()

    fill_panel = FillPanel()

    paint_panel = PaintPanel()

    current_tool = "point"

    selection_start = None
    selection_end = None

    selecting = False

    status_message = (
        "Crie objetos e utilize "
        "a selecao retangular."
    )

    running = True

    while running:

        for event in pygame.event.get():

            # ==================================
            # SAIR
            # ==================================

            if event.type == pygame.QUIT:

                running = False

                continue

            # ==================================
            # ACOES GLOBAIS
            # ==================================

            if (
                event.type == pygame.MOUSEBUTTONDOWN
                and event.button == 1
            ):

                history.observe(scene)

                project_action = (
                    project_actions.handle_click(
                        event.pos
                    )
                )

                if project_action is not None:

                    if project_action == "undo":
                        restored = history.undo()

                        if restored is None:
                            status_message = "Nada para desfazer."
                        else:
                            scene = restored
                            clipping_tool.clear_result()
                            status_message = "Desfazer aplicado."

                    elif project_action == "redo":
                        restored = history.redo()

                        if restored is None:
                            status_message = "Nada para refazer."
                        else:
                            scene = restored
                            clipping_tool.clear_result()
                            status_message = "Refazer aplicado."

                    elif project_action == "save":
                        saved = save_scene(scene)
                        status_message = (
                            f"Cena salva em {saved}."
                        )

                    elif project_action == "load":
                        try:
                            scene = load_scene()
                            history.observe(scene)
                            clipping_tool.clear_result()
                            status_message = "Cena carregada."

                        except FileNotFoundError:
                            status_message = "Nenhuma cena salva."

                        except Exception as error:
                            status_message = (
                                f"Erro ao carregar: {error}"
                            )

                    elif project_action == "help":
                        help_panel.toggle()

                        status_message = (
                            "Ajuda aberta."
                            if help_panel.visible
                            else "Ajuda fechada."
                        )

                    print(status_message)
                    continue

                if help_panel.visible:
                    continue

            elif help_panel.visible:
                continue

            # ==================================
            # PAINT LIVRE
            # ==================================

            (
                paint_consumed,
                paint_message,
                paint_changed
            ) = paint_panel.handle_event(
                event,
                canvas,
                scene
            )

            if paint_message:

                status_message = (
                    paint_message
                )

                print(
                    status_message
                )

            if paint_changed:

                history.observe(
                    scene
                )

            if paint_consumed:

                if (
                    paint_panel.active_tool
                    is not None
                ):

                    fill_panel.active_mode = None

                continue

            # ==================================
            # PREENCHIMENTO
            # ==================================

            if (
                event.type
                == pygame.MOUSEBUTTONDOWN
                and event.button == 1
            ):

                fill_action = (
                    fill_panel.handle_click(
                        event.pos
                    )
                )

                if fill_action == "mode":

                    paint_panel.active_tool = None

                    status_message = (
                        "Modo de preenchimento: "
                        + fill_panel.mode_name()
                        + ". Clique na regiao."
                    )

                    print(status_message)
                    continue

                if fill_action == "clear":

                    scene.fills.clear()

                    status_message = (
                        "Preenchimentos removidos."
                    )

                    print(status_message)
                    continue

                if fill_action == "disable":

                    status_message = (
                        "Preenchimento desativado."
                    )

                    print(status_message)
                    continue

                if (
                    fill_panel.active_mode
                    is not None
                ):

                    grid_position = (
                        canvas.screen_to_grid(
                            event.pos
                        )
                    )

                    if grid_position is not None:

                        algorithm, connectivity = (
                            fill_panel.active_mode
                        )

                        seed_x, seed_y = (
                            grid_position
                        )

                        count = apply_fill(
                            scene,
                            seed_x,
                            seed_y,
                            canvas.cols,
                            canvas.rows,
                            algorithm,
                            connectivity,
                            color=paint_panel.current_color
                        )

                        algorithm_name = (
                            "Flood Fill"
                            if algorithm == "flood"
                            else "Boundary Fill"
                        )

                        status_message = (
                            f"{algorithm_name} "
                            f"{connectivity}: "
                            f"{count} pixel(s) "
                            "preenchido(s)."
                        )

                        print(status_message)

                        continue

            # ==================================
            # RECORTE GRAFICO
            # ==================================

            (
                clipping_consumed,
                clipping_message
            ) = clipping_tool.handle_event(
                event,
                canvas,
                scene
            )

            if clipping_message:

                status_message = (
                    clipping_message
                )

                print(
                    status_message
                )

            if clipping_consumed:
                continue

            # ==================================
            # ARRASTAR SELECAO
            # ==================================

            if (
                event.type
                == pygame.MOUSEMOTION
                and selecting
            ):

                position = (
                    canvas.screen_to_grid(
                        event.pos
                    )
                )

                if position is not None:

                    selection_end = (
                        position
                    )

                continue

            # ==================================
            # FINALIZAR SELECAO
            # ==================================

            if (
                event.type
                == pygame.MOUSEBUTTONUP
                and event.button == 1
                and selecting
            ):

                position = (
                    canvas.screen_to_grid(
                        event.pos
                    )
                )

                if position is not None:

                    selection_end = (
                        position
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

                continue

            if (
                event.type
                != pygame.MOUSEBUTTONDOWN
            ):

                continue

            # ==================================
            # CLIQUE DIREITO
            # ==================================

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
                        "3 vertices."
                    )

                print(
                    status_message
                )

                continue

            if event.button != 1:
                continue

            # ==================================
            # PAINEL DE TRANSFORMACOES
            # ==================================

            transform_action = (
                transform_panel.handle_click(
                    event.pos
                )
            )

            if transform_action is not None:

                message = perform_transformation(
                    transform_action,
                    scene,
                    canvas,
                    transform_panel
                )

                if message:

                    status_message = message

                    print(
                        status_message
                    )

                continue

            # ==================================
            # TOOLBAR
            # ==================================

            action = toolbar.handle_click(
                event.pos
            )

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

            if action in (
                "point",
                "dda",
                "bresenham",
                "circle",
                "polygon",
                "select",
            ):

                scene.cancel_pending()

                current_tool = action

                selection_start = None
                selection_end = None

                selecting = False

                names = {
                    "point": "Ponto",
                    "dda": "Reta DDA",
                    "bresenham": "Reta Bresenham",
                    "circle": "Circunferencia",
                    "polygon": "Poligono",
                    "select": "Selecao Retangular",
                }

                status_message = (
                    "Ferramenta: "
                    f"{names[action]}"
                )

                print(
                    status_message
                )

                continue

            # ==================================
            # CANVAS
            # ==================================

            grid_position = (
                canvas.screen_to_grid(
                    event.pos
                )
            )

            if grid_position is None:
                continue

            x, y = grid_position

            # ----------------------------------
            # PONTO
            # ----------------------------------

            if current_tool == "point":

                scene.add_point(
                    x,
                    y
                )

                status_message = (
                    f"Ponto criado: ({x}, {y})"
                )

            # ----------------------------------
            # RETAS
            # ----------------------------------

            elif current_tool in (
                "dda",
                "bresenham"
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

                    status_message = (
                        f"{name}: escolha o fim."
                    )

                else:

                    target_lines = (
                        scene.dda_lines
                        if current_tool == "dda"
                        else scene.bresenham_lines
                    )

                    if target_lines:
                        target_lines[-1].color = (
                            paint_panel.current_color
                        )

                    status_message = (
                        f"Reta {name} criada."
                    )

            # ----------------------------------
            # CIRCUNFERENCIA
            # ----------------------------------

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
                        "Escolha o raio."
                    )

                else:

                    circle = (
                        scene.circles[-1]
                    )

                    circle.color = (
                        paint_panel.current_color
                    )

                    status_message = (
                        "Circunferencia criada. "
                        f"Raio={circle.radius}"
                    )

            # ----------------------------------
            # POLIGONO
            # ----------------------------------

            elif current_tool == "polygon":

                scene.add_polygon_vertex(
                    x,
                    y
                )

                status_message = (
                    "Vertice adicionado: "
                    f"{len(scene.pending_polygon_vertices)}"
                )

            # ----------------------------------
            # SELECAO
            # ----------------------------------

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
                    "Arraste a regiao "
                    "de selecao."
                )

            print(
                status_message
            )

        history.observe(scene)

        # ======================================
        # RENDERIZACAO
        # ======================================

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

        # Eixos de referencia.
        canvas.draw_axes(
            screen
        )

        scene.draw(
            screen,
            canvas
        )

        clipping_tool.draw(
            screen,
            canvas,
            scene,
            small_font
        )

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

        transform_panel.draw(
            screen,
            title_font,
            normal_font,
            small_font
        )

        # ======================================
        # INFORMACOES
        # ======================================

        tool_names = {
            "point": "Ponto",
            "dda": "DDA",
            "bresenham": "Bresenham",
            "circle": "Circunferencia",
            "polygon": "Poligono",
            "select": "Selecionar",
        }

        current_label = normal_font.render(
            (
                "Atual: "
                f"{tool_names[current_tool]}"
            ),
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
            (205, 55, 55)
        )

        screen.blit(
            selected_label,
            (810, 513)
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

            y_position += 21

        # Status completo na parte inferior.
        status = small_font.render(
            status_message[:115],
            True,
            (55, 55, 55)
        )

        screen.blit(
            status,
            (20, 695)
        )

        fill_panel.draw(
            screen,
            title_font,
            normal_font,
            small_font
        )

        paint_panel.draw(
            screen,
            title_font,
            normal_font,
            small_font
        )

        help_panel.draw(
            screen,
            title_font,
            normal_font,
            small_font
        )

        project_actions.draw(
            screen,
            small_font
        )

        pygame.display.flip()

        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()
