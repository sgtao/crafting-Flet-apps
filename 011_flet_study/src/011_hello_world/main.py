import flet as ft

def main(page: ft.Page):
    page.title = "Hello Wold"
    # page.add(ft.Text("Poetry環境でFletが動いています！"))
    page.add(ft.Text("Hello World"))

if __name__ == "__main__":
    # ft.run(target=main)
    ft.run(main)
