import flet as ft
import app_011, app_012

async def main(page: ft.Page):
    page.title = "アプリポータル"

    # 遷移用のハンドラ（ここを追加）
    async def go_app011(e):
        await page.push_route("/app011")

    async def go_app012(e):
        await page.push_route("/app012")

    # ルート変更時の処理
    async def route_change(e):
        print(f"DEBUG: Changing route to {page.route}")
        
        troute = ft.TemplateRoute(page.route)
        page.views.clear()

        # ホーム画面の構築
        page.views.append(
            ft.View(
                route="/",
                controls=[
                    ft.AppBar(title=ft.Text("メインメニュー"), bgcolor=ft.Colors.SURFACE_CONTAINER_HIGHEST),
                    ft.Text("実行したいアプリを選んでください", size=20),
                    # lambda ではなく、定義した async 関数を渡す
                    ft.ListTile(
                        title=ft.Text("011: Hello World"),
                        on_click=go_app011,
                    ),
                    ft.ListTile(
                        title=ft.Text("012: Hello World"),
                        on_click=go_app012,
                    ),
                ],
            )
        )

        # 個別アプリの追加
        if troute.match("/app011"):
            page.views.append(app_011.get_view(page))
        elif troute.match("/app012"):
            page.views.append(app_012.get_view(page))
            
        page.update() 

    async def view_pop(e: ft.ViewPopEvent):
        if len(page.views) > 1:
            page.views.pop()
            top_view = page.views[-1]
            # ここも非同期ハンドラ経由にするのが最も確実です
            await page.push_route(top_view.route)

    page.on_route_change = route_change
    page.on_view_pop = view_pop
    
    await route_change(None)

if __name__ == "__main__":
    ft.run(main)