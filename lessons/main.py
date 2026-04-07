import flet as ft

def main_page(page: ft.Page):
    page.title = "первое приложение"


    def text_name(e):  # e - event "_"
        text_hello.value = f"добро пожаловать {text_input.value}"
        text_hello.color = ft.Colors.GREEN_900
        name = text_input.value.strip()
        text_hello.value = None

        if name:
            text_hello.value = f"hello {name}"
            text_hello.color = None
        else:
            text_hello.value = "Введите имя быстро"
            text_hello.color = ft.Colors.RED_900



        page.update()
        
    text_hello = ft.Text("hello",color = ft.Colors.RED)
    text_input = ft.TextField(label = "ВВедите свое имя")
    btn = ft.ElevatedButton("send",icon = ft.Icons.SEND, on_click = text_name)
  
    def thememode(e):
        if page.theme_mode == ft.ThemeMode.DARK:
            page.theme_mode = ft.ThemeMode.LIGHT
        else:

    theme_btn = ft.IconButton(icon=ft.Icon)
    
    page.add(text_hello,text_input, btn)

   

ft.app(main_page,view =ft.AppView.WEB_BROWSER )


сделать кнопку которая меняет нашу тему не просто менять а имено переключать 