###### [toTopPage](../README.md)
###### [toREADME](./README.md)
# 0308-01-Guide-Start-Flet-dev
- `title`: Flet学習ロードマップと実践ガイド by Gemini-3
- `url`  : https://gemini.google.com/share/fd3def3fda6b

---
[toTop](#totoppage)
## Q. Python `flets`を学びたいと思います。

解説をした上で、最速の学習をしたいので、ステップバイステップのガイドを教えて下さい。

---
Fletは、Flutterという強力なUIツールキットをベースにしつつ、**「Pythonだけで」**フロントエンドからバックエンドまで完結できる非常にモダンなフレームワークです。

ご提示いただいた資料に基づき、最短でFletをマスターするための**4ステップ・ロードマップ**を作成しました。

---

## ステップ1：環境構築と「型」の理解（15分）

まずは動く環境を作り、Flet特有の作法（ボイラープレート）を指に覚えさせます。

1. **インストール:**
```bash
pip install flet

```


2. **基本構造の理解:**
Fletアプリは常に `ft.app(target=main)` で始まり、`main(page: ft.Page)` 関数の中で画面を作ります。

**ここがポイント：**

* `page` オブジェクトはブラウザやウィンドウそのものです。
* `page.add()` で部品（Control）を追加します。
* 値を書き換えたら `page.update()` を呼ぶのがFletのルールです。

---

## ステップ2：主要なコントロール（部品）の配置（30分）

HTML/CSSを知らなくても、Fletには「並べ方」のルールがあります。

| カテゴリ | コントロール名 | 用途 |
| --- | --- | --- |
| **入力** | `ft.TextField` | ユーザーの文字入力 |
| **表示** | `ft.Text` | 文字の表示 |
| **操作** | `ft.ElevatedButton`, `ft.IconButton` | クリックイベントの発生 |
| **配置(横)** | `ft.Row` | 要素を横に並べる |
| **配置(縦)** | `ft.Column` | 要素を縦に並べる |

**練習課題：**
資料にある「カウンターアプリ」をベースに、`ft.Column` を使って「自分の名前を入力すると挨拶を返してくれるアプリ」を作ってみてください。

---

## ステップ3：イベントハンドリングの習得（45分）

「ボタンを押したら何かが起きる」仕組みをマスターします。

* **イベント引数 `e`:** `on_click=minus_click` のように関数を渡すと、Fletはその関数にイベント情報（`e`）を渡します。
* **動的な更新:**
```python
def button_clicked(e):
    my_text.value = "クリックされました！"
    page.update() # これを忘れると画面が変わらない

```



---

## ステップ4：実践！逆引き逆引き学習（1時間〜）

一通り動かせるようになったら、公式ドキュメント（docs.flet.dev）の **Cookbook** や **API Reference** を使い倒しましょう。

1. **レイアウトを整える:** `Alignment` や `padding` を使って、見た目をカッコよくする。
2. **マルチページ化:** `page.go("/next")` で画面遷移を実装してみる。
3. **公開:** 最後に `flet run --web counter.py` でWeb版の挙動を確認する。

---

## 最速で進めるためのアドバイス

資料でも述べられていた通り、**「コードの丸暗記」は不要**です。

> **「何ができるパーツ（Control）があるか」を把握し、必要なときに公式ドキュメントからサンプルをコピペして、自分のやりたいように書き換える。**

このサイクルがFlet学習において最も効率的です。

### 次のステップとして、私と一緒に具体的なアプリを作ってみませんか？

例えば、**「簡易的なToDoアプリ」**のコード構成を一緒に考えてみるのはいかがでしょうか。必要であれば、最初のコードの枠組みを提示します。

-----
[toTop](#totoppage)
## Q. `poetry`を使ってセットアップしたいです。環境作成から起動とパッケージ作成までの手順をしめしてくださ

---
Poetryを使用した`flet`環境のセットアップは、依存関係の管理が非常にクリーンになるため、本格的な開発には最適な選択です。

以下のステップで、プロジェクトの作成から起動、そして配布可能なパッケージ（実行ファイル）の作成まで進めていきましょう。

---

## ステップ1：プロジェクトの初期化とインストール

まずはプロジェクトディレクトリを作成し、Poetryで環境を構築します。

1. **プロジェクトの作成:**
```bash
poetry new flet-study
cd flet-study

```


2. **Fletの追加:**
最新のFletを依存関係に追加します。
```bash
poetry add flet

```


3. **仮想環境の有効化:**
```bash
# poetry shell
eval $(poetry env activate)
```



---

## ステップ2：アプリケーションの実装

Poetryのデフォルト構成では、`flet_study/main.py` にコードを書くのが一般的です。

1. **ディレクトリへ移動:** `cd flet_study`
2. **`main.py` の作成:** 以下の最小構成コードを記述します。

```python
import flet as ft

def main(page: ft.Page):
    page.title = "Hello Wold"
    # page.add(ft.Text("Poetry環境でFletが動いています！"))
    page.add(ft.Text("Hello World"))

if __name__ == "__main__":
    # ft.run(target=main)
    ft.run(main)

```

### 下のファイル構成で配置
```sh
# tree src
src
└── 011_hello_world
    ├── __init__.py
    └── main.py
```

---

## ステップ3：アプリの起動（開発モード）

Fletには便利な「ホットリロード（コード変更の即時反映）」機能があります。

* **通常起動:**
```bash
# if not run virtual env. with `eval` command
poetry run flet src/011_hello_world/main.py 

# under python virtual environment:
flet src/011_hello_world/main.py 
```


* **ホットリロード有効化（推奨）:**
```bash
# poetry run flet main.py -d
flet src/011_hello_world/main.py -d
```


> `-d` (development) オプションを付けると、ファイルを保存するたびにアプリが自動再起動します。



---

## ステップ4：パッケージ作成（実行ファイルのビルド）

PythonがインストールされていないPCでも動かせるように、OSネイティブのパッケージ（.exeや.app）を作成します。これには `flet build` コマンドを使用します。

1. **ビルド用ツールのインストール:**
ビルドには内部でFlutter SDKが利用されますが、Fletが自動で管理してくれます。
```bash
# Windows用の実行ファイルを作成する場合
# poetry run flet build windows
flet build windows

# macOS用の場合
# poetry run flet build macos
flet build macos

# Webアプリとしてビルドする場合
# poetry run flet build web
flet build web

```


2. **成果物の確認:**
ビルドが完了すると、プロジェクト内に `build` フォルダが生成され、その中に配布可能なファイルが格納されます。

---

## Tips: Poetryでのスクリプト登録

`pyproject.toml` に以下を追記しておくと、`poetry run start` だけでアプリを起動できるようになり、さらに便利になります。

```toml
[tool.poetry.scripts]
start = "flet_study.main:main"

```

これで環境は完璧です！

**次は、Fletの「UIコンポーネント」を組み合わせて、具体的な画面レイアウトを作ってみますか？** それとも、ビルドエラーなどのトラブルシューティングについて詳しく知りたいでしょうか？

-----
[toTop](#totoppage)
## Q. 複数のページを操作する方法を教えてください

---
Fletで複数のページ（画面遷移）を扱うには、**「ルーティング（Routing）」**という機能を使います。
Fletのルーティングは、ブラウザのURL（`/` や `/settings` など）と同期して動くため、Webアプリのような感覚でページを切り替えることができます。

最速で理解するために、以下の3つのポイントを押さえた実装例を紹介します。

---

### 1. ルーティングの仕組み

Fletは以下の流れで画面を切り替えます。

1. **`page.on_route_change`**: URLが変わったときに実行される関数を登録する。
2. **`page.views`**: ページ（View）を積み上げるリスト。末尾のViewが画面に表示される。
3. **`page.go("/url")`**: URLを書き換えて遷移を開始する。

---

### 2. 実装コード例 (`src/flet_study/main.py`)

Poetry環境の `src` レイアウトに合わせた書き方です。

```python
import flet as ft

def main(page: ft.Page):
    page.title = "Flet Multi-Page App"

    # 1. ルート変更時の処理
    def route_change(route):
        page.views.clear()
        
        # ホーム画面
        page.views.append(
            ft.View(
                "/",
                [
                    ft.AppBar(title=ft.Text("ホーム"), bgcolor=ft.Colors.SURFACE_VARIANT),
                    ft.Text("ここはホーム画面です", size=30),
                    ft.ElevatedButton("設定へ行く", on_click=lambda _: page.go("/settings")),
                ],
            )
        )
        
        # 設定画面
        if page.route == "/settings":
            page.views.append(
                ft.View(
                    "/settings",
                    [
                        ft.AppBar(title=ft.Text("設定"), bgcolor=ft.Colors.SURFACE_VARIANT),
                        ft.Text("ここは設定画面です"),
                        ft.ElevatedButton("ホームに戻る", on_click=lambda _: page.go("/")),
                    ],
                )
            )
        page.update()

    # 2. 「戻る」ボタンを押した時の処理（ブラウザの戻る等）
    def view_pop(view):
        page.views.pop()
        top_view = page.views[-1]
        page.go(top_view.route)

    page.on_route_change = route_change
    page.on_view_pop = view_pop
    
    # 3. 初期画面の読み込み
    page.go(page.route)

if __name__ == "__main__":
    ft.app(target=main)

```

---

### 3. 解説：なぜ `page.views` を使うのか？

Fletのページ遷移は**スタック（積み上げ）形式**になっています。

* **`page.views.append()`**: 新しい画面を上に重ねる（遷移）。
* **`page.views.pop()`**: 一番上の画面を取り除く（戻る）。

これにより、モバイルアプリのようなスムーズなスライド遷移や、ブラウザの「戻る」ボタンへの対応が簡単になります。

---

### ステップアップ：より大規模な開発をするなら

アプリが大きくなってきたら、`main.py` にすべての画面を書くのではなく、以下のようにファイルを分けると管理しやすくなります。

* `src/flet_study/views/home.py`
* `src/flet_study/views/settings.py`

各ファイルで `ft.View` を返す関数を作り、`main.py` でそれを呼び出す構成です。

**次は、ページ間での「データの受け渡し（例：ログイン画面で入力した名前を次の画面で表示する）」についてやってみますか？**

-----
[toTop](#totoppage)
## Q. `src/011_hello_world src/11_hello_world` の２アプリをルーティングするページを作りたいです。


---
現在のディレクトリ構成（`src/011_hello_world` と `src/11_hello_world`）を活かしつつ、それらを「2つの別アプリ」としてではなく、**1つの大きなアプリ内の「2つのページ」**として統合して切り替える方法を解説します。

Poetryの `src` レイアウトとPythonのインポートルールに則り、以下のように整理しましょう。

---

## 1. ディレクトリ構成の整理

Pythonのインポートで数字から始まる名前はエラーの元になりやすいため、パッケージ名としてのディレクトリはアンダースコアで繋ぐ形（`app_011`など）に合わせるのがベストです。

```text
src/
└── flet_study/
    ├── __init__.py
    ├── main.py          # 全体の入り口（ポータル）
    ├── app_011.py       # 旧 011_hello_world の中身
    └── app_11.py        # 旧 11_hello_world の中身

```

---

## 2. 各アプリの書き換え

それぞれのアプリを `ft.app()` で起動する形から、**「ページの中身（View）を返す関数」**に書き換えます。

### `src/flet_study/app_011.py`

```python
import flet as ft

def get_view(page: ft.Page):
    return ft.View(
        "/app011",
        [
            ft.AppBar(title=ft.Text("App 011"), bgcolor=ft.Colors.AMBER_200),
            ft.Text("これは 011_hello_world の画面です"),
            ft.ElevatedButton("ポータルに戻る", on_click=lambda _: page.go("/")),
        ],
    )

```

### `src/flet_study/app_11.py`

```python
import flet as ft

def get_view(page: ft.Page):
    return ft.View(
        "/app11",
        [
            ft.AppBar(title=ft.Text("App 11"), bgcolor=ft.Colors.BLUE_200),
            ft.Text("これは 11_hello_world の画面です"),
            ft.ElevatedButton("ポータルに戻る", on_click=lambda _: page.go("/")),
        ],
    )

```

---

## 3. 全体を統括する `main.py`

ここでURL（ルート）に応じて表示するファイルを切り替えます。

```python
import flet as ft
from flet_study import app_011, app_11  # 作成したファイルをインポート

def main(page: ft.Page):
    page.title = "アプリポータル"

    def route_change(route):
        page.views.clear()
        
        # ホーム（ポータル）画面
        page.views.append(
            ft.View(
                "/",
                [
                    ft.AppBar(title=ft.Text("メインメニュー"), bgcolor=ft.Colors.SURFACE_VARIANT),
                    ft.Text("実行したいアプリを選んでください", size=20),
                    ft.ListTile(
                        title=ft.Text("011: Hello World アプリ"),
                        on_click=lambda _: page.go("/app011"),
                    ),
                    ft.ListTile(
                        title=ft.Text("11: Hello World アプリ"),
                        on_click=lambda _: page.go("/app11"),
                    ),
                ],
            )
        )

        # 各アプリ画面の呼び出し
        if page.route == "/app011":
            page.views.append(app_011.get_view(page))
        elif page.route == "/app11":
            page.views.append(app_11.get_view(page))
            
        page.update()

    def view_pop(view):
        page.views.pop()
        top_view = page.views[-1]
        page.go(top_view.route)

    page.on_route_change = route_change
    page.on_view_pop = view_pop
    page.go(page.route)

if __name__ == "__main__":
    ft.app(target=main)

```

---

## 4. 実行方法

Poetryを使っている場合、以下のコマンドで起動できます。

```bash
# Script登録している場合
poetry run start

# 直接ファイルを指定してホットリロードで起動する場合
poetry run flet run src/flet_study/main.py -d

```

---

## なぜこの方法が良いのか？

* **管理が楽:** 各アプリが独立したファイルなので、コードが長くならず見通しが良いです。
* **拡張性:** `app_12.py`, `app_13.py` と新しいアプリを作った際も、`main.py` にインポートと1行の `if` 文を追加するだけで済みます。
* **共通化:** ナビゲーションバーやテーマ設定を `main.py` で一括管理できます。

**次は、各アプリ間で「共通のユーザー設定」などのデータを共有する方法を学びますか？それとも画面のデザイン（レイアウト）を凝ってみますか？**


-----
[toTop](#totoppage)
## Q. 下のように言われました。解決策を教えてください。
---
```sh
$ poetry run flet src/main.py
/home/shogo/work/idea/2026_ideas/260308_crafting-Flet-apps/011_flet_study/src/main.py:48: DeprecationWarning: app() is deprecated since version 0.80.0. Use run() instead.
  ft.app(target=main)
/home/shogo/work/idea/2026_ideas/260308_crafting-Flet-apps/011_flet_study/src/main.py:45: DeprecationWarning: go() is deprecated since version 0.80.0 and will be removed in version 0.90.0. Use push_route() instead.
  page.go(page.route)
```


---
Fletのバージョンアップ（v0.80.0以降）に伴い、古い書き方が「非推奨（DeprecationWarning）」として警告されています。これは「まだ動くけれど、もうすぐ使えなくなるから新しい書き方に変えてね」という合図です。

以下の通り、推奨される最新の書き方に修正しましょう。

---

### 1. 修正が必要な2つのポイント

| 箇所 | 旧い書き方（非推奨） | **新しい書き方（推奨）** |
| --- | --- | --- |
| **アプリ起動** | `ft.app(target=main)` | **`ft.run(main)`** |
| **画面遷移** | `page.go("/path")` | **`page.push_route("/path")`** |

---

### 2. 修正後のコード例 (`src/main.py`)

警告が出ないように修正した全体の構成です。

```python
import flet as ft
# 必要に応じて sub-app をインポート
# from flet_study import app_011, app_11 

def main(page: ft.Page):
    page.title = "アプリポータル"

    def route_change(e): # e.route で新しいパスが取れます
        page.views.clear()
        
        # ホーム画面
        page.views.append(
            ft.View(
                "/",
                [
                    ft.AppBar(title=ft.Text("メインメニュー")),
                    ft.ElevatedButton(
                        "011へ", 
                        on_click=lambda _: page.push_route("/app011") # push_routeを使用
                    ),
                ],
            )
        )

        # 画面遷移のロジック
        if page.route == "/app011":
            # page.views.append(app_011.get_view(page)) などを追加
            pass
            
        page.update()

    # 戻るボタンの処理
    def view_pop(e):
        page.views.pop()
        top_view = page.views[-1]
        page.push_route(top_view.route) # push_routeを使用

    page.on_route_change = route_change
    page.on_view_pop = view_pop
    
    # 初回起動時のルート設定
    page.push_route(page.route) 

if __name__ == "__main__":
    # ft.app ではなく ft.run を使う
    ft.run(main)

```

---

### 3. なぜ変更されたのか？（豆知識）

* **`ft.run(main)`**: 他のPythonフレームワーク（FastAPIなど）に近い命名規則に合わせ、よりシンプルにするためです。
* **`page.push_route()`**: ブラウザの履歴スタックに新しいルートを「押し込む（Push）」という動作を明示的に表現するためです。将来的に「履歴を置き換える（replace_route）」などの機能と区別しやすくされています。

### 補足：実行コマンドについて

警告メッセージで `poetry run flet src/main.py` を使用されていますが、もしホットリロード（開発中の自動更新）を使いたい場合は、以下のように `run` を挟むのが一般的です。

```bash
# ホットリロードありで起動
poetry run flet run src/main.py

```

これで警告は消えるはずです！

**次は、実際に画面上にボタンやテキストをきれいに並べる「レイアウト（RowやColumn）」のコツについて解説しましょうか？**

-----
[toTop](#totoppage)
## Q. 下のように言われました。Web上の最新情報を確認した上で、解決策を教えてください。
---
```sh
$ poetry run flet src/main.py
/home/shogo/work/idea/2026_ideas/260308_crafting-Flet-apps/011_flet_study/src/main.py:48: DeprecationWarning: app() is deprecated since version 0.80.0. Use run() instead.
  ft.app(target=main)
/home/shogo/work/idea/2026_ideas/260308_crafting-Flet-apps/011_flet_study/src/main.py:45: DeprecationWarning: go() is deprecated since version 0.80.0 and will be removed in version 0.90.0. Use push_route() instead.
  page.go(page.route)
```


---
Flet 0.80.0 以降、APIの整理が進み、古い書き方に警告が出るようになりました。
「解決策」はシンプルで、警告メッセージに従って**メソッド名を新しいものに書き換えるだけ**でOKです。

現在の `main.py` を以下のように修正してください。

---

### 修正のポイント

| 旧メソッド (非推奨) | **新メソッド (推奨)** | 理由 |
| --- | --- | --- |
| `ft.app(target=main)` | **`ft.run(main)`** | より直感的で簡潔な命名に変更されました。 |
| `page.go("/route")` | **`page.push_route("/route")`** | ブラウザの履歴に「追加（Push）」することを明確にするためです。 |

---

### 修正後のコード例 (`src/flet_study/main.py`)

警告が出ない最新の書き方です。

```python
import flet as ft
from flet_study import app_011, app_11

def main(page: ft.Page):
    page.title = "アプリポータル"

    def route_change(e): # 引数は route ではなく event(e) を受け取るのが標準的
        page.views.clear()
        
        # ホーム（ポータル）画面
        page.views.append(
            ft.View(
                "/",
                [
                    ft.AppBar(title=ft.Text("メインメニュー"), bgcolor=ft.Colors.SURFACE_VARIANT),
                    ft.Text("実行したいアプリを選んでください", size=20),
                    # page.go ではなく page.push_route を使用
                    ft.ListTile(
                        title=ft.Text("011: Hello World アプリ"),
                        on_click=lambda _: page.push_route("/app011"),
                    ),
                    ft.ListTile(
                        title=ft.Text("11: Hello World アプリ"),
                        on_click=lambda _: page.push_route("/app11"),
                    ),
                ],
            )
        )

        # 各アプリ画面の表示
        if page.route == "/app011":
            page.views.append(app_011.get_view(page))
        elif page.route == "/app11":
            page.views.append(app_11.get_view(page))
            
        page.update()

    def view_pop(view):
        page.views.pop()
        top_view = page.views[-1]
        # 戻る際も push_route を使う（または履歴を戻る操作にする）
        page.push_route(top_view.route)

    page.on_route_change = route_change
    page.on_view_pop = view_pop
    
    # 初期画面への遷移も push_route
    page.push_route(page.route)

if __name__ == "__main__":
    # ft.app ではなく ft.run を使用
    ft.run(main)

```

---

### なぜこの変更が起きたのか？

Fletはバージョン1.0（正式版）に向けて、内部構造を整理しています。

* **`ft.run()`**: 他のPythonフレームワーク（FastAPIなど）の起動方法と足並みを揃えています。
* **`push_route()`**: Webブラウザで動かす際、`go` という曖昧な言葉よりも「履歴スタックに積む（Push）」というWeb標準の概念に近づけるための変更です。

### 実行方法の確認

Poetry経由で実行する場合も、中身が書き換わっていれば警告は消えます。

```bash
poetry run python src/flet_study/main.py

```

これで警告なしに動くはずです！

**次は、作成した複数の画面（011, 11）の間で「共通のテーマ色」をボタン一つで一括変更するような機能を実装してみますか？**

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
