###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# Title: 0308-02-Explain-dev-todo-app.md
- `title`: Flet ToDoアプリ進化のロードマップ
- `url`  : https://gemini.google.com/share/94d4372969ad

-----
[toTop](#totoppage)
## Q. Flet ToDoアプリのコードを解説して

---
シニアソフトウェアアーキテクトとして、ご提示いただいた一連のコードを解析しました。

このプロジェクトは、PythonベースのUIフレームワーク **Flet** を用いて、シンプルな「Hello World」から、関数型プログラミングやリアクティブ・プログラミングを取り入れた高度な「ToDoアプリ」へと進化していく過程を記録した**技術習得のロードマップ**と言える構成です。

---

## 1. コードの概要と目的（ファインマン・テクニック）

### 1-A. 短い解説（中学生レベル向け）

このコードは、**「やるべきことリスト（ToDoアプリ）」が少しずつ高機能になっていく様子を段階別に分けたもの**です。最初はただ文字を出すだけですが、次第に「文字を入力して追加する」「消去する」「完了したものだけ表示する」といった機能が加わり、最終的にはプロが使うような「効率的で整理された書き方」へとレベルアップしていきます。

### 1-B. 詳細な解説（ITエンジニア向け）

本プロジェクトは、GoogleのFlutterをベースにしたPythonフレームワーク **Flet** を活用し、**命令型UIから宣言型/リアクティブUIへのパラダイムシフト**を実証するコード群です。

* **アーキテクチャ**: 初期段階（`step_1`〜`2`）は**手続き型（Scripting）**ですが、`step_3`以降は**コンポーネント指向（Component-based）**へと移行し、最終的には`todo_reactive.py`において**State Management（状態管理）**と**Hooks（`use_state`）**を利用したリアクティブ・アーキテクチャを採用しています。
* **主要技術**: Python 3.x, Flet (Flutter backend), Python Dataclasses（状態の定義用）。
* **設計上の工夫**: 密結合なGUI操作から、`Task`クラスの独立、さらにはビジネスロジック（`TodoAppState`）とビュー（`TodoAppView`）を分離する**MVVM（Model-View-ViewModel）的なアプローチ**への進化が見て取れます。

---

## 2. コード構成の分析

このプロジェクトは単一ディレクトリ内に段階別のファイルが並ぶ「チュートリアル形式」の構造をとっています。

### フォルダ・ファイルの役割

| ファイル名 | 段階 | 役割・学習目標 |
| --- | --- | --- |
| `hello.py` | 導入 | 最小構成でのウィンドウ表示 |
| `step_1.py` | 基礎 | インプットとイベントハンドリング |
| `step_2.py` | 配置 | レイアウト（Row/Column）の理解 |
| `step_3.py` | 構造化 | クラス化によるアプリケーションのパッケージ化 |
| `step_4.py` | 分離 | 最小単位（Task）の部品化と削除機能の実装 |
| `todo.py` | 発展 | フィルタリング（全表示/未完了/完了）の実装 |
| `todo/todo.py` | 整理 | 非同期処理（async）と一括削除の導入 |
| `todo/todo_reactive.py` | 高度 | **リアクティブ・プログラミング**とHooksの導入 |

### 依存関係とデータの流れ

データは上位コンポーネント（TodoApp）から下位コンポーネント（Task）へ渡される一方で、削除などのアクションは**コールバック関数**（`on_delete`等）を通じて下位から上位へ通知される「単方向データフロー」が基本となっています。

---

## 3. ファイルごとの網羅的な解説

### 1. hello.py 〜 step_2.py：手続き型アプローチ

* **役割**: Fletの基本構文とレイアウトエンジンの理解。
* **主要処理**: `page.add()` を直接呼び出し、グローバルなスコープでUIを構築します。
* **CoT (設計思考)**: 迅速なプロトタイピングを優先。しかし、規模が大きくなると状態の追跡が困難になるため、次のステップでのクラス化を予唆しています。

### 2. step_3.py 〜 step_4.py：コンポーネントの抽出

* **役割**: UI部品の再利用性を高めるための「クラス化」。
* **主要クラス `Task**`: `ft.Column`を継承し、チェックボックスと削除ボタンを1つの単位としてカプセル化。
* **CoT (設計思考)**: **単一責任の原則（SRP）**に基づき、個別のToDo項目（Task）とアプリ全体の管理（TodoApp）を分離。`Task`は自分の見た目に集中し、削除などの「全体に波及する操作」は親に委譲しています。

### 3. todo.py 〜 todo/todo.py：機能の完備

* **役割**: 実用的なToDoアプリとしての完成。
* **主要機能**: `before_update` メソッドでの動的な表示切り替え（フィルタリング）。
* **CoT (設計思考)**: Flet特有のライフサイクルメソッドを活用し、UIが更新される直前に状態（完了/未完了）をチェックして可視性を制御するロジックを統合しています。

### 4. todo/todo_reactive.py：モダンな設計への転換

* **役割**: 最先端の宣言型UI（Hooks & Observable）の実装。
* **主要クラス `TodoAppState**`: ビジネスロジックと状態（State）をUIから完全に切り離したデータクラス。
* **主要関数 `TodoAppView**`: `@ft.component` を使い、状態の変化を検知してUIを自動再描画。
* **CoT (設計思考)**: **「状態がUIを決定する（$UI = f(state)$）」**というモダンフロントエンドの原則を適用。直接的なUI操作（`page.add`等）を排除し、データの変更が自動的に画面に反映される疎結合な設計を実現しています。

---

## 4. 検証と質問（Verifier）

設計思想をより深く反映させるため、以下の点について教えてください。

1. **データの永続化**: 現在、アプリを閉じるとデータは消えてしまいます。SQLiteやJSONファイルなど、データの保存機能を実装する予定はありますか？
2. **実行環境**: このコードはデスクトップアプリ、Webアプリ、あるいはモバイルアプリのどれを主なターゲットとして想定していますか？（Fletはすべてに対応可能ですが、UX設計が変わります）
3. **非同期通信**: 将来的に外部API（ToDo管理サーバーなど）との連携を視野に入れていますか？その場合、認証（Auth）の設計が必要になります。

**次のアクションとして、これらの中から特定の機能を実際のコードに追加・拡張するお手伝いをしましょうか？**

-----
[toTop](#totoppage)
## ToDoアプリコード

---
## ファイル: hello.py
```py
import flet as ft


def main(page: ft.Page):
    page.add(ft.Text(value="Hello, world!"))


ft.run(main)
```
 
---
## ファイル: step_1.py
```py
import flet
from flet import Checkbox, FloatingActionButton, Icons, Page, TextField


def main(page: Page):
    def add_clicked(e):
        page.add(Checkbox(label=new_task.value))
        new_task.value = ""
        page.update()

    new_task = TextField(hint_text="Whats needs to be done?")

    page.add(new_task, FloatingActionButton(icon=Icons.ADD, on_click=add_clicked))


flet.run(main)
```

---
## ファイル: step_2.py
```py
import flet as ft


def main(page: ft.Page):
    def add_clicked(e):
        tasks_view.controls.append(ft.Checkbox(label=new_task.value))
        new_task.value = ""
        view.update()

    new_task = ft.TextField(hint_text="What needs to be done?", expand=True)
    tasks_view = ft.Column()
    view = ft.Column(
        width=600,
        controls=[
            ft.Row(
                controls=[
                    new_task,
                    ft.FloatingActionButton(icon=ft.Icons.ADD, on_click=add_clicked),
                ],
            ),
            tasks_view,
        ],
    )

    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.add(view)


ft.run(main)
 
```
---
## ファイル: step_3.py
```py
import flet as ft


@ft.control
class TodoApp(ft.Column):
    # application's root control is a Column containing all other controls
    def init(self):
        self.new_task = ft.TextField(hint_text="What needs to be done?", expand=True)
        self.tasks_view = ft.Column()
        self.width = 600
        self.controls = [
            ft.Row(
                controls=[
                    self.new_task,
                    ft.FloatingActionButton(
                        icon=ft.Icons.ADD, on_click=self.add_clicked
                    ),
                ],
            ),
            self.tasks_view,
        ]

    def add_clicked(self, e):
        self.tasks_view.controls.append(ft.Checkbox(label=self.new_task.value))
        self.new_task.value = ""
        self.update()


def main(page: ft.Page):
    page.title = "To-Do App"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.update()

    # create application instance
    todo = TodoApp()

    # add application's root control to the page
    page.add(todo)


ft.run(main)
 
```

---
## ファイル: step_4.py
```py
from dataclasses import field
from typing import Callable

import flet as ft


@ft.control
class Task(ft.Column):
    task_name: str = ""
    on_task_delete: Callable[["Task"], None] = field(default=lambda task: None)

    def init(self):
        self.display_task = ft.Checkbox(value=False, label=self.task_name)
        self.edit_name = ft.TextField(expand=1)

        self.display_view = ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                self.display_task,
                ft.Row(
                    spacing=0,
                    controls=[
                        ft.IconButton(
                            icon=ft.Icons.CREATE_OUTLINED,
                            tooltip="Edit To-Do",
                            on_click=self.edit_clicked,
                        ),
                        ft.IconButton(
                            ft.Icons.DELETE_OUTLINE,
                            tooltip="Delete To-Do",
                            on_click=self.delete_clicked,
                        ),
                    ],
                ),
            ],
        )

        self.edit_view = ft.Row(
            visible=False,
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                self.edit_name,
                ft.IconButton(
                    icon=ft.Icons.DONE_OUTLINE_OUTLINED,
                    icon_color=ft.Colors.GREEN,
                    tooltip="Update To-Do",
                    on_click=self.save_clicked,
                ),
            ],
        )
        self.controls = [self.display_view, self.edit_view]

    def edit_clicked(self, e):
        self.edit_name.value = self.display_task.label
        self.display_view.visible = False
        self.edit_view.visible = True
        self.update()

    def save_clicked(self, e):
        self.display_task.label = self.edit_name.value
        self.display_view.visible = True
        self.edit_view.visible = False
        self.update()

    def delete_clicked(self, e):
        self.on_task_delete(self)


@ft.control
class TodoApp(ft.Column):
    # application's root control is a Column containing all other controls
    def init(self):
        self.new_task = ft.TextField(hint_text="What needs to be done?", expand=True)
        self.tasks = ft.Column()
        self.width = 600
        self.controls = [
            ft.Row(
                controls=[
                    self.new_task,
                    ft.FloatingActionButton(
                        icon=ft.Icons.ADD, on_click=self.add_clicked
                    ),
                ],
            ),
            self.tasks,
        ]

    def add_clicked(self, e):
        task = Task(task_name=self.new_task.value, on_task_delete=self.task_delete)
        self.tasks.controls.append(task)
        self.new_task.value = ""
        self.update()

    def task_delete(self, task):
        self.tasks.controls.remove(task)
        self.update()


def main(page: ft.Page):
    page.title = "To-Do App"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.update()

    # create application instance
    app = TodoApp()

    # add application's root control to the page
    page.add(app)


ft.run(main)
 
```

---
## ファイル: todo.py
```py
from dataclasses import field
from typing import Callable

import flet as ft


@ft.control
class Task(ft.Column):
    task_name: str = ""
    on_status_change: Callable[[], None] = field(default=lambda: None)
    on_delete: Callable[["Task"], None] = field(default=lambda task: None)

    def init(self):
        self.completed = False
        self.display_task = ft.Checkbox(
            value=False, label=self.task_name, on_change=self.status_changed
        )
        self.edit_name = ft.TextField(expand=1)

        self.display_view = ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                self.display_task,
                ft.Row(
                    spacing=0,
                    controls=[
                        ft.IconButton(
                            icon=ft.Icons.CREATE_OUTLINED,
                            tooltip="Edit To-Do",
                            on_click=self.edit_clicked,
                        ),
                        ft.IconButton(
                            ft.Icons.DELETE_OUTLINE,
                            tooltip="Delete To-Do",
                            on_click=self.delete_clicked,
                        ),
                    ],
                ),
            ],
        )

        self.edit_view = ft.Row(
            visible=False,
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                self.edit_name,
                ft.IconButton(
                    icon=ft.Icons.DONE_OUTLINE_OUTLINED,
                    icon_color=ft.Colors.GREEN,
                    tooltip="Update To-Do",
                    on_click=self.save_clicked,
                ),
            ],
        )
        self.controls = [self.display_view, self.edit_view]

    def edit_clicked(self, e):
        self.edit_name.value = self.display_task.label
        self.display_view.visible = False
        self.edit_view.visible = True
        self.update()

    def save_clicked(self, e):
        self.display_task.label = self.edit_name.value
        self.display_view.visible = True
        self.edit_view.visible = False
        self.update()

    def status_changed(self, e):
        self.completed = self.display_task.value
        self.on_status_change()

    def delete_clicked(self, e):
        self.on_delete(self)


@ft.control
class TodoApp(ft.Column):
    # application's root control is a Column containing all other controls
    def init(self):
        self.new_task = ft.TextField(hint_text="Whats needs to be done?", expand=True)
        self.tasks = ft.Column()

        self.filter = ft.TabBar(
            scrollable=False,
            tabs=[
                ft.Tab(label="all"),
                ft.Tab(label="active"),
                ft.Tab(label="completed"),
            ],
        )

        self.filter_tabs = ft.Tabs(
            length=3,
            selected_index=0,
            on_change=lambda e: self.update(),
            content=self.filter,
        )

        self.width = 600
        self.controls = [
            ft.Row(
                controls=[
                    self.new_task,
                    ft.FloatingActionButton(
                        icon=ft.Icons.ADD, on_click=self.add_clicked
                    ),
                ],
            ),
            ft.Column(
                spacing=25,
                controls=[
                    self.filter_tabs,
                    self.tasks,
                ],
            ),
        ]

    def add_clicked(self, e):
        task = Task(
            task_name=self.new_task.value,
            on_status_change=self.task_status_change,
            on_delete=self.task_delete,
        )
        self.tasks.controls.append(task)
        self.new_task.value = ""
        self.update()

    def task_status_change(self):
        self.update()

    def task_delete(self, task):
        self.tasks.controls.remove(task)
        self.update()

    def before_update(self):
        status = self.filter.tabs[self.filter_tabs.selected_index].label
        for task in self.tasks.controls:
            task.visible = (
                status == "all"
                or (status == "active" and not task.completed)
                or (status == "completed" and task.completed)
            )

    def tabs_changed(self, e):
        self.update()


def main(page: ft.Page):
    page.title = "To-Do App"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.update()

    # create application instance
    app = TodoApp()

    # add application's root control to the page
    page.add(app)


ft.run(main)
```
 
---
## ファイル: todo/todo.py
```py
import flet as ft


class Task(ft.Column):
    def __init__(self, task_name, task_delete):
        super().__init__()
        self.completed = False
        self.task_name = task_name
        self.task_delete = task_delete

    def build(self):
        self.display_task = ft.Checkbox(
            value=False, label=self.task_name, on_change=self.status_changed
        )
        self.edit_name = ft.TextField(expand=1)

        self.display_view = ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                self.display_task,
                ft.Row(
                    spacing=0,
                    controls=[
                        ft.IconButton(
                            icon=ft.Icons.CREATE_OUTLINED,
                            tooltip="Edit To-Do",
                            on_click=self.edit_clicked,
                        ),
                        ft.IconButton(
                            ft.Icons.DELETE_OUTLINE,
                            tooltip="Delete To-Do",
                            on_click=self.delete_clicked,
                        ),
                    ],
                ),
            ],
        )

        self.edit_view = ft.Row(
            visible=False,
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                self.edit_name,
                ft.IconButton(
                    icon=ft.Icons.DONE_OUTLINE_OUTLINED,
                    icon_color=ft.Colors.GREEN,
                    tooltip="Update To-Do",
                    on_click=self.save_clicked,
                ),
            ],
        )
        self.controls = [self.display_view, self.edit_view]

    def edit_clicked(self, e):
        self.edit_name.value = self.display_task.label
        self.display_view.visible = False
        self.edit_view.visible = True

    def save_clicked(self, e):
        self.display_task.label = self.edit_name.value
        self.display_view.visible = True
        self.edit_view.visible = False

    def status_changed(self, e):
        self.completed = self.display_task.value

    def delete_clicked(self, e):
        self.task_delete(self)


class TodoApp(ft.Column):
    # application's root control is a Column containing all other controls
    def build(self):
        self.new_task = ft.TextField(
            hint_text="What needs to be done?", on_submit=self.add_clicked, expand=True
        )
        self.tasks = ft.Column()

        self.filter_tabs = ft.Tabs(
            length=3,
            selected_index=0,
            on_change=lambda e: self.update(),
            content=self.filter,
        )

        self.filter = ft.TabBar(
            scrollable=False,
            tabs=[
                ft.Tab(label="all"),
                ft.Tab(label="active"),
                ft.Tab(label="completed"),
            ],
        )

        self.items_left = ft.Text("0 items left")

        self.width = 600
        self.controls = [
            ft.Row(
                [ft.Text(value="Todos", theme_style=ft.TextThemeStyle.HEADLINE_MEDIUM)],
                alignment=ft.MainAxisAlignment.CENTER,
            ),
            ft.Row(
                controls=[
                    self.new_task,
                    ft.FloatingActionButton(
                        icon=ft.Icons.ADD, on_click=self.add_clicked
                    ),
                ],
            ),
            ft.Column(
                spacing=25,
                controls=[
                    self.filter_tabs,
                    self.tasks,
                    ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            self.items_left,
                            ft.OutlinedButton(
                                content="Clear completed", on_click=self.clear_clicked
                            ),
                        ],
                    ),
                ],
            ),
        ]

    async def add_clicked(self, e):
        if self.new_task.value:
            task = Task(self.new_task.value, self.task_delete)
            self.tasks.controls.append(task)
            self.new_task.value = ""
            await self.new_task.focus()

    def task_delete(self, task):
        self.tasks.controls.remove(task)

    def clear_clicked(self, e):
        for task in self.tasks.controls[:]:
            if task.completed:
                self.task_delete(task)

    def before_update(self):
        status = self.filter.tabs[self.filter_tabs.selected_index].label
        count = 0
        for task in self.tasks.controls:
            task.visible = (
                status == "all"
                or (status == "active" and not task.completed)
                or (status == "completed" and task.completed)
            )
            if not task.completed:
                count += 1
        self.items_left.value = f"{count} active item(s) left"


def main(page: ft.Page):
    page.title = "ToDo App"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.scroll = ft.ScrollMode.ADAPTIVE

    # create app control and add it to the page
    page.add(TodoApp())


ft.run(main)
 
```
---
## ファイル: todo/todo_reactive.py
```py
import logging
from dataclasses import dataclass, field
from typing import cast

import flet as ft

logging.basicConfig(level=logging.INFO)

TaskID = ft.IdCounter()


@ft.observable
@dataclass
class TaskItem:
    name: str
    completed: bool = False
    id: int = field(default_factory=TaskID)

    def update_task(self, new_name: str):
        self.name = new_name

    def toggle_task_status(self):
        self.completed = not self.completed


@ft.observable
@dataclass
class TodoAppState:
    tasks: list[TaskItem] = field(default_factory=list)
    statuses: list[str] = field(default_factory=lambda: ["all", "active", "completed"])
    status: str = "all"

    def get_tasks(self) -> list[TaskItem]:
        return list(
            filter(
                lambda task: self.status == "all"
                or self.status == "active"
                and not task.completed
                or self.status == "completed"
                and task.completed,
                self.tasks,
            )
        )

    @property
    def active_tasks_number(self) -> int:
        return len([task for task in self.tasks if not task.completed])

    def status_changed(self, e: ft.Event[ft.Tabs]):
        self.status = self.statuses[e.control.selected_index]

    def add_task(self, new_task_event: str):
        self.tasks.append(TaskItem(new_task_event))

    def delete_task(self, task: TaskItem):
        self.tasks.remove(task)

    def clear_completed(self):
        self.tasks = list(filter(lambda task: not task.completed, self.tasks))


@ft.component
def TodoAppView():
    state, _ = ft.use_state(lambda: TodoAppState())
    new_task_name, set_new_task_name = ft.use_state("")
    new_task_field: ft.Ref = ft.Ref()

    async def add_task():
        state.add_task(new_task_name)
        set_new_task_name("")
        await cast(ft.TextField, new_task_field.current).focus()

    return ft.View(
        scroll=ft.ScrollMode.AUTO,
        controls=[
            ft.Column(
                [
                    Header(),
                    ft.Row(
                        controls=[
                            ft.TextField(
                                ref=new_task_field,
                                hint_text="What needs to be done?",
                                on_submit=add_task,
                                value=new_task_name,
                                on_change=lambda e: set_new_task_name(e.control.value),
                                autofocus=True,
                                expand=True,
                            ),
                            ft.FloatingActionButton(
                                icon=ft.Icons.ADD,
                                on_click=add_task,
                            ),
                        ],
                    ),
                    ft.Column(
                        spacing=25,
                        controls=[
                            ft.Tabs(
                                selected_index=state.statuses.index(state.status),
                                length=len(state.statuses),
                                on_change=state.status_changed,
                                content=ft.TabBar(
                                    scrollable=False,
                                    tabs=[ft.Tab(label=tab) for tab in state.statuses],
                                ),
                            ),
                            ft.Column(
                                [
                                    TaskItemView(task, state.delete_task, key=task.id)
                                    for task in state.get_tasks()
                                ]
                            ),
                            Footer(
                                active_tasks_number=state.active_tasks_number,
                                clear_completed=state.clear_completed,
                            ),
                        ],
                    ),
                ]
            )
        ],
    )


@ft.component
def TaskItemView(task: TaskItem, delete_task, key=None) -> ft.Control:
    edit_mode, set_edit_mode = ft.use_state(False)
    new_name, set_new_name = ft.use_state("")

    def edit():
        set_edit_mode(True)
        set_new_name(task.name)

    def complete_edit():
        task.update_task(new_name)
        set_edit_mode(False)

    return (
        ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Checkbox(
                    value=task.completed,
                    label=task.name,
                    on_change=lambda: task.toggle_task_status(),
                ),
                ft.Row(
                    spacing=0,
                    controls=[
                        ft.IconButton(
                            icon=ft.Icons.CREATE_OUTLINED,
                            tooltip="Edit To-Do",
                            on_click=edit,
                        ),
                        ft.IconButton(
                            ft.Icons.DELETE_OUTLINE,
                            tooltip="Delete To-Do",
                            on_click=lambda: delete_task(task),
                        ),
                    ],
                ),
            ],
        )
        if not edit_mode
        else ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.TextField(
                    value=new_name,
                    on_change=lambda e: set_new_name(e.control.value),
                    expand=1,
                ),
                ft.IconButton(
                    icon=ft.Icons.DONE_OUTLINE_OUTLINED,
                    icon_color=ft.Colors.GREEN,
                    tooltip="Update To-Do",
                    on_click=complete_edit,
                ),
            ],
        )
    )


@ft.component
def Header():
    return ft.Row(
        [
            ft.Text(
                value="Todos",
                theme_style=ft.TextThemeStyle.HEADLINE_MEDIUM,
            )
        ],
        alignment=ft.MainAxisAlignment.CENTER,
    )


@ft.component
def Footer(active_tasks_number: int, clear_completed):
    return ft.Row(
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.Text(f"{active_tasks_number} items left"),
            ft.OutlinedButton(
                content="Clear completed",
                on_click=clear_completed,
            ),
        ],
    )


ft.run(lambda page: page.render_views(TodoAppView))
 
```

---


-----
[toTop](#totoppage)
## Q. 


---


-----
[toTop](#totoppage)
## Q. 


---


-----
[toTop](#totoppage)
## Q. 


---


-----
