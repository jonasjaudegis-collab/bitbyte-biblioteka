import flet as ft
from input_field import input_field

def main(page):
    page.add(
        input_field(
            label="Email",
            placeholder ="Labas rytas",
        )
    ) 
    pass

ft.run(main)