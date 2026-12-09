"""Componentes visuales reutilizables de Tienda Fer (sin logica)."""

import flet as ft
from . import styles as S


def _pill(text, bg, color, border=None):
    return ft.Container(
        content=ft.Text(text, size=10, weight=ft.FontWeight.BOLD, color=color, max_lines=1, no_wrap=True),
        bgcolor=bg,
        border=border,
        border_radius=8,
        padding=8,
    )


def _stars():
    return ft.Row(
        [ft.Icon(ft.Icons.STAR, size=12, color=S.STAR) for _ in range(5)],
        spacing=1,
    )


def header():
    links = ["INICIO", "TERNURINES", "MOBILIARIO", "ACCESORIOS", "OFERTAS"]
    left = ft.Row(
        [ft.Text(l, size=13, weight=ft.FontWeight.BOLD, color=S.WHITE) for l in links],
        spacing=18,
    )
    search = ft.Row(
        [
            ft.Container(
                content=ft.TextField(
                    hint_text="Buscar Ternurines o accesorios...",
                    bgcolor=S.INPUT_BG,
                    border_radius=20,
                    height=40,
                ),
                expand=True,
            ),
            ft.IconButton(ft.Icons.SEARCH, icon_color=S.WHITE),
        ],
        spacing=6,
    )
    right = ft.Row(
        [
            ft.IconButton(ft.Icons.PERSON, icon_color=S.WHITE),
            ft.Stack(
                [
                    ft.IconButton(ft.Icons.SHOPPING_BAG, icon_color=S.WHITE),
                    ft.Container(
                        content=ft.Text("0", size=10, color=S.WHITE),
                        bgcolor=S.TERRA,
                        border_radius=10,
                        width=16,
                        height=16,
                        left=34,
                        top=4,
                    ),
                ]
            ),
            ft.Button("INICIAR SESIÓN", bgcolor=S.WHITE, color=S.HEADER),
        ],
        spacing=8,
    )
    return ft.Container(
        content=ft.Row([left, search, right], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
        bgcolor=S.HEADER,
        padding=16,
    )


def hero():
    left = ft.Container(
        content=ft.Column(
            [
                ft.Image(
                    src="images/logo_tienda_fer.png",
                    width=140,
                    height=140,
                    fit=ft.BoxFit.CONTAIN,
                ),
                ft.Text("Tienda Fer", size=32, weight=ft.FontWeight.BOLD, color=S.WHITE),
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=10,
        ),
        bgcolor=S.HERO_LEFT,
        expand=1,
        padding=20,
    )
    right = ft.Container(
        content=ft.Stack(
            [
                ft.Image(src="images/banner_aldea.png", expand=True, fit=ft.BoxFit.COVER),
                ft.Container(
                    bgcolor="#00000066",
                    expand=True,
                ),
                ft.Container(
                    content=ft.Column(
                        [
                            ft.Text(
                                "¡LA ALDEA SILVANIANA LLEGA A TI!",
                                size=28,
                                weight=ft.FontWeight.BOLD,
                                color=S.WHITE,
                            ),
                            ft.Text("DESCUBRE EL MUNDO DE LOS TERNURINES", size=16, weight=ft.FontWeight.BOLD, color=S.WHITE),
                            ft.Text("NUEVOS PERSONAJES DISPONIBLES", size=16, weight=ft.FontWeight.BOLD, color=S.WHITE),
                            ft.Button("EXPLORAR LA COLECCIÓN", bgcolor=S.TERRA, color=S.WHITE),
                        ],
                        spacing=8,
                    ),
                    bgcolor="#00000099",
                    border_radius=12,
                    padding=24,
                ),
            ]
        ),
        expand=2,
    )
    return ft.Row([left, right], height=400, spacing=0)


def filter_panel():
    def title(t):
        return ft.Text(t, size=13, weight=ft.FontWeight.BOLD, color=S.TEXT_DARK)

    categorias = ft.Column(
        [ft.Text(c, size=13, color=S.TEXT_DARK) for c in ["• Familias", "• Bebés", "• Vehículos", "• Ropa"]],
        spacing=4,
    )
    precio = ft.Column(
        [
            ft.Row(
                [
                    ft.Container(width=48, height=28, bgcolor=S.INPUT_BG, border_radius=6),
                    ft.Slider(min=0, max=120, value=60, divisions=12, expand=True),
                    ft.Container(width=48, height=28, bgcolor=S.INPUT_BG, border_radius=6),
                ],
                alignment=ft.MainAxisAlignment.CENTER,
            )
        ]
    )
    marca = ft.Column(
        [ft.Checkbox(label=m, value=False) for m in ["Sylvanian Families", "Epoch", "Calico Critters"]],
        spacing=2,
    )
    disponibilidad = ft.Column(
        [ft.Checkbox(label="en stock", value=True), ft.Checkbox(label="preventa", value=False)],
        spacing=2,
    )
    return ft.Container(
        content=ft.Column(
            [
                title("CATEGORÍAS"),
                categorias,
                ft.Divider(height=8),
                title("PRECIO"),
                precio,
                ft.Divider(height=8),
                title("MARCA"),
                marca,
                ft.Divider(height=8),
                title("DISPONIBILIDAD"),
                disponibilidad,
            ],
            spacing=6,
            scroll=ft.ScrollMode.AUTO,
        ),
        bgcolor=S.FILTER_BG,
        border=ft.Border.all(1, S.CARD_BORDER),
        border_radius=S.RADIUS,
        padding=14,
        width=230,
    )


def product_card(title, price, image):
    return ft.Container(
        content=ft.Column(
            [
                ft.Image(
                    src=image,
                    width=180,
                    height=135,
                    fit=ft.BoxFit.CONTAIN,
                ),
                ft.Text(
                    title,
                    size=12,
                    weight=ft.FontWeight.BOLD,
                    color=S.TEXT_DARK,
                    max_lines=2,
                    overflow=ft.TextOverflow.ELLIPSIS,
                ),
                ft.Text(price, size=14, weight=ft.FontWeight.BOLD, color=S.TEXT_DARK),
                _stars(),
                ft.Row(
                    [
                        _pill("AÑADIR AL CARRITO", S.BTN_DARK, S.WHITE),
                        _pill("VER DETALLES", S.WHITE, S.TEXT_DARK, ft.Border.all(1, "#4A4A4A")),
                    ],
                    spacing=6,
                ),
            ],
            spacing=6,
        ),
        bgcolor=S.WHITE,
        border=ft.Border.all(1, S.CARD_BORDER),
        border_radius=S.RADIUS,
        padding=10,
        width=200,
    )


def catalog():
    rows = [
        [
            ("FAMILIA CONEJO CHOCOLATE", "$34.99", "images/prod_familia_conejo.png"),
            ("BEBÉ GATO PERSA", "$14.99", "images/prod_bebe_gato.png"),
            ("CASA CON LUCES DE LA CIUDAD", "$119.99", "images/prod_casa_luces.png"),
            ("SET DE DESAYUNO MATUTINO", "$24.99", "images/prod_set_desayuno.png"),
        ],
        [
            ("CUNA DÚO", "$18.99", "images/prod_cuna_duo.png"),
            ("GEMELOS PERRITO TOFFEE", "$16.99", "images/prod_gemelos_perrito.png"),
            ("TIENDA DE HELADOS COQUETA", "$42.99", "images/prod_tienda_helados.png"),
            ("CAMIONETA DE VIAJE FAMILIAR", "$49.99", "images/prod_camioneta_viaje.png"),
        ],
    ]
    grid = ft.Column(
        [
            ft.Row([product_card(t, p, i) for (t, p, i) in row], wrap=True, spacing=10, run_spacing=10)
            for row in rows
        ],
        spacing=10,
    )
    return ft.Column(
        [
            ft.Text("CATÁLOGO | ESPECIAL TERNURINES", size=22, weight=ft.FontWeight.BOLD, color=S.TEXT_DARK),
            ft.Row(
                [filter_panel(), ft.Container(content=grid, expand=True, padding=4)],
                spacing=16,
                vertical_alignment=ft.CrossAxisAlignment.START,
            ),
        ],
        spacing=12,
    )