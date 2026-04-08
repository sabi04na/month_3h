import flet as ft

def main(page: ft.Page):
    page.title = "возраст"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    result_text = ft.Text("Ведите свой возраст",size = 20)

    def check_age(e):
        age = input_field.value.strip()


        if not age or not age.isdigit():
            result_text.value = "Введите правильный возраст"
            result_text.color = ft.Colors.YELLOW_700

        else:

            age_num = int(age)

            if age_num >= 18:
                result_text.value = "Доступ разрешён"
                result_text.color = ft.Colors.GREEN

            else:
                result_text.value = "Доступ запрещен"
                result_text.color = ft.Colors.RED

        page.update()

    input_field = ft.TextField(
       label = "年龄",
       on_submit = check_age,
       width = 200

    )  

    btn = ft.ElevatedButton("查看",on_click = check_age)

    page.add(input_field, btn,result_text)

ft.app(target=main, view=ft.AppView.WEB_BROWSER,)


                 