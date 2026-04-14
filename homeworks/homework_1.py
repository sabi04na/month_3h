import flet as ft

def main(page: ft.Page):
    page.title = "Счётчик нажатий"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER


    count = 0  

    text_hello = ft.Text("Нажато: 0 раз", size=20)

    def on_click(e):
        nonlocal count
        count += 1
        text_hello.value = f"Нажато: {count} раз"
        page.update()

    button = ft.ElevatedButton("Нажми меня!", on_click=on_click)

    page.add(text_hello, button)

ft.app(target=main)
