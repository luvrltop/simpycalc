import flet as ft

KEYS = [
    ["7", "8", "9", "/", "C", "√", "π", "exp", "ln"],
    ["4", "5", "6", "*", "E", "^", "ans", "sin", "asin"],
    ["1", "2", "3", "-", "(", ")", "x", "cos", "acos"],
    ["0", ",", "=", "+", "%", "!", "x=", "tan", "atan"],
]

def main(page: ft.Page):
    page.title = "SimpyCalc"
    page.window.width = 900
    page.window.height = 700

    history = ft.ListView(expand=True, auto_scroll=True, spacing=4)
    entry = ft.TextField(autofocus=True)

    def calculate(e):
        expr = entry.value or ""
        result = "?"  # TODO: laske tämä itse
        history.controls.append(ft.Text(expr))
        history.controls.append(ft.Text(f"= {result}"))
        entry.value = ""
        page.update()

    async def key_click(e):
        key = e.control.data
        if key == "=":
            calculate(e)
            return
        if key == "C":
            entry.value = ""
        else:
            entry.value = (entry.value or "") + key
        page.update()
        await entry.focus()

    entry.on_submit = calculate

    def btn(label):
        return ft.Button(
            label, data=label, on_click=key_click, expand=True,
            style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=4)),
            color=ft.Colors.WHITE, bgcolor=ft.Colors.BLUE_GREY
        )

    keypad = ft.Column([ft.Row([btn(k) for k in row]) for row in KEYS])

    async def insert_function(e):
        name = e.control.content.value
        entry.value = (entry.value or "") + name + "("
        page.update()
        await entry.focus()

    menubar = ft.MenuBar(
        controls=[
            ft.SubmenuButton(
                content=ft.Text("functions"),
                controls=[
                    ft.MenuItemButton(content=ft.Text(n), on_click=insert_function)
                    for n in ["abs", "sqrt", "sin", "cos", "tan", "ln", "exp"]
                ],
            ),
        ],
    )

    page.add(
        menubar,
        ft.Column(
            [history, entry, keypad],
            expand=True,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        )
    )



ft.run(main)