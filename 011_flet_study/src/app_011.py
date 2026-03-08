import flet as ft

def get_view(page: ft.Page):
    async def go_home(e):
        await page.push_route("/")

    return ft.View(
        "/app011",
        [
            ft.AppBar(title=ft.Text("App 011"), bgcolor=ft.Colors.AMBER_200),
            ft.Text("これは 011_hello_world の画面です"),
            # Elevatedを削除して ft.Button に変更
            ft.Button("ポータルに戻る", on_click=go_home),
        ],
    )