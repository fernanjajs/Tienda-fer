"""Vista principal de Tienda Fer (solo interfaz visual)."""

import flet as ft
from . import components as C
from . import styles as S


def build(page: ft.Page):
    page.title = "Tienda Fer"
    page.bgcolor = S.BG
    page.padding = 0
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.scroll = ft.ScrollMode.AUTO

    content = ft.Container(
        content=ft.Column(
            [
                C.header(),
                C.hero(),
                ft.Container(content=C.catalog(), padding=20),
            ],
            spacing=0,
        ),
        width=1100,
    )
    page.add(content)