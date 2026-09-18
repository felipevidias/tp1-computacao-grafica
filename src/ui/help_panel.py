import pygame


class HelpPanel:
    def __init__(self):
        self.visible = False

    def toggle(self):
        self.visible = not self.visible

    def draw(
        self,
        surface,
        title_font,
        normal_font,
        small_font
    ):
        if not self.visible:
            return

        overlay = pygame.Surface(
            surface.get_size(),
            pygame.SRCALPHA
        )

        overlay.fill((0, 0, 0, 125))
        surface.blit(overlay, (0, 0))

        width = 900
        height = 520

        x = (
            surface.get_width() - width
        ) // 2

        y = (
            surface.get_height() - height
        ) // 2

        panel = pygame.Rect(
            x,
            y,
            width,
            height
        )

        pygame.draw.rect(
            surface,
            (250, 251, 253),
            panel,
            border_radius=12
        )

        pygame.draw.rect(
            surface,
            (75, 85, 100),
            panel,
            width=2,
            border_radius=12
        )

        title = title_font.render(
            "Ajuda - TP1 Computacao Grafica",
            True,
            (30, 30, 35)
        )

        surface.blit(
            title,
            (x + 25, y + 20)
        )

        lines = [
            ("CRIACAO", True),
            ("Ponto: clique em uma celula.", False),
            ("DDA/Bresenham: clique no inicio e no fim.", False),
            ("Circunferencia: clique no centro e depois no raio.", False),
            ("Poligono: clique nos vertices e finalize.", False),

            ("SELECAO E TRANSFORMACOES", True),
            ("Arraste uma regiao com a ferramenta Selecionar.", False),
            ("Selecionados aparecem em vermelho.", False),
            ("Ajuste TX, TY, angulo, SX e SY pelos botoes.", False),
            ("Aplique translacao, rotacao, escala ou reflexao.", False),

            ("RECORTE", True),
            ("Defina a Janela Recorte arrastando no canvas.", False),
            ("Execute Cohen-Sutherland ou Liang-Barsky.", False),
            ("O segmento aceito aparece destacado.", False),

            ("EXTRAS", True),
            ("Desfazer e Refazer controlam o historico.", False),
            ("Salvar grava data/scene.json.", False),
            ("Carregar restaura a cena salva.", False),
            ("Clique em Ajuda novamente para fechar.", False),
        ]

        cursor_y = y + 65

        for text, heading in lines:
            font = (
                normal_font
                if heading
                else small_font
            )

            color = (
                (35, 90, 175)
                if heading
                else (55, 55, 60)
            )

            rendered = font.render(
                text,
                True,
                color
            )

            surface.blit(
                rendered,
                (
                    x + (30 if heading else 48),
                    cursor_y
                )
            )

            cursor_y += (
                26
                if heading
                else 21
            )
