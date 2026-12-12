import flet as ft

def input_field(label, placeholder, type="TEXT"):
    icons = {
        "EMAIL": ft.Icons.EMAIL_OUTLINED,
        "PASSWORD": ft.Icons.LOCK_OUTLINE,
        "TEXT":None
    }

    keyboard_types = {
        "EMAIL": ft.KeyboardType.EMAIL,
        "PASSWORD": ft.KeyboardType.TEXT,
        "TEXT":ft.KeyboardType.TEXT
    }

    return ft.TextField(
        label=label,
        hint_text=placeholder,
        prefix_icon=icons[type],
        keyboard_type=keyboard_types[type],
        password=True if type == "PASSWORD" else False,
        border_radius=10,
    )
    # keyboard_type=ft.KeyboardType.EMAIL