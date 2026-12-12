import flet as ft
from components.login_dialog import login_dialog


def main(page: ft.Page):

    page.add(
        login_dialog(
            "Welcome Back",
            "Sign in to your account to continue.",
            lambda e: print("Forgot password clicked"),
            lambda e: print("Login clicked")
        )
    )


ft.run(main)