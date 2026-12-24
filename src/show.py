import flet as ft

def show_scene(page, image, title, text, buttons, status=""):
    page.controls.clear()
    page.padding = 0


    title_text = ft.Text(title, size=40, color="white")
    story_text = ft.Text(text, size=20, color="white", text_align=ft.TextAlign.CENTER)
    button_row= ft.Row(buttons, wrap=True, alignment=ft.MainAxisAlignment.CENTER)


    box = ft.Container(
        content=ft.Column(
            [title_text, story_text, button_row],
            tight=True, # tvingar en Row/Column att krympa ihop 
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        width= 600,
        bgcolor="#80000000",
        padding=30,
        border_radius=20,
    )

    background = ft.Container(
        left=0, top=0, right=0, bottom=0,  # Fäster lådan 0 pixlar från alla fyra kanter
        image=ft.DecorationImage(src=image, fit=ft.BoxFit.COVER),
        content=box, # ovanpå bakgrundsbilden
        alignment=ft.Alignment.CENTER,
    )

    status_box = ft.Container(
        content=ft.Text(status, size=18, color="white"),
        bgcolor= "black",
        padding=15,
        border_radius=10,
        top=20,
        left=20,
        visible=status != "",  # syns inte på startsidan
    )

    # Stack lägger statusrutan ovanpå bakgrunden
    page.add(ft.Stack([background, status_box], expand=True))
    page.update()
