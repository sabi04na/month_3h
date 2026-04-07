import flet as ft 

def main_page(page: ft.Page):
    page.title = 'Мое первое приложение'
    page.theme_mode = ft.ThemeMode.LIGHT
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    greeting_history = []
    favorite_names = []

    greeting_text = ft.Text('История заполнения:')
    favorite_text = ft.Text("Любимые имена:", color = ft.Colors.PINK_500)

    def text_name(e):
        name = text_input.value.strip()

        if name:
           text_hello.value = f"Привет! {name}"
           text_hello.color = ft.Colors.BLUE
           text_input.value = ""
           greeting_history.append(name)
           greeting_history[:] = greeting_history[-5:]
           greeting_text.value = f'История приветсвия: \n' + "\n".join(greeting_history)

        else:
            text_hello.value = "Введите корректное имя!" 
            text_hello.color = ft.Colors.RED_900

        page.update()

    def add_fav(e):
        if greeting_history:
            last_name = greeting_history[-1]
            if last_name not in favorite_names:
                favorite_names.append(last_name)
                favorite_text.value =f"Любимые имена: \n" + "\n".join(favorite_names)
                page.update()
       

    def thememode(e):
        if page.theme_mode == ft.ThemeMode.DARK:
            page.theme_mode = ft.ThemeMode.LIGHT
        else:
            page.theme_mode = ft.ThemeMode.DARK
        
        page.update()


    text_hello = ft.Text('Как тебя зовут?', size=20)
    text_input = ft.TextField(label='Ваше имя', on_submit=text_name, expand=False)
    btn = ft.ElevatedButton('send', icon=ft.Icons.SEND, on_click=text_name)


    theme_btn = ft.IconButton(icon=ft.Icons.BRIGHTNESS_7, on_click=thememode)

    def clear_history(e):
        greeting_history.clear()
        greeting_text.value = "История приветсвия:"
        page.update()


    clear_button = ft.IconButton(icon=ft.Icons.DELETE, on_click=clear_history)
    favorite_button = ft.IconButton(icon= ft.Icons.STAR,on_click=add_fav,)

    main_object = ft.Row(
        controls=[text_input, btn, clear_button],
        alignment=ft.MainAxisAlignment.CENTER
        ) 

    page.add(text_hello, main_object, theme_btn, greeting_text,favorite_button,favorite_text)


ft.app(main_page, view=ft.AppView.WEB_BROWSER)



