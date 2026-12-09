# Punto de entrada de Tech Store

import flet as ft

from frontend.main_view import build


def main(page: ft.Page):
    build(page)


ft.run(main, assets_dir="assets")