import flet as ft
from components.inputs.input_field import input_field


def login_dialog(pavadinimas, aprasymas, pamirsus, prisijungus):
    return ft.Container(
        content=ft.Column(
            [
                # Header section
                ft.Column(
                    [
                        ft.Text(
                            pavadinimas,
                            size=26,
                            weight=ft.FontWeight.BOLD
                        ),
                        ft.Text(
                            aprasymas,
                            size=14,
                            color=ft.Colors.ON_SURFACE_VARIANT
                        )
                    ]
                ),
                # Input fields
                ft.Column(
                    [
                        input_field("Email", "Email", type="EMAIL"),
                        input_field("Password", "Password", type="PASSWORD"),
                    ]
                )
            ]
        )
    )