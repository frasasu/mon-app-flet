import flet as ft

def main(page: ft.Page):
    page.title = "Flet Mobile Test"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.scroll = ft.ScrollMode.ADAPTIVE

    def add_clicked(e):
        if new_task.value:
            tasks_view.controls.append(ft.Checkbox(label=new_task.value))
            new_task.value = ""
            page.update()

    new_task = ft.TextField(hint_text="Qu'y a-t-il à faire ?", expand=True)
    tasks_view = ft.Column()

    page.add(
        ft.AppBar(title=ft.Text("Mon App Flet Mobile"), bgcolor=ft.Colors.PRIMARY_CONTAINER),
        ft.Row(
            controls=[
                new_task,
                ft.FloatingActionButton(icon=ft.Icons.ADD, on_click=add_clicked),
            ],
        ),
        tasks_view,
    )

ft.app(target=main)