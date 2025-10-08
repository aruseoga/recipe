# ライブラリのインポート
import requests
from bs4 import BeautifulSoup
import pandas as pd

# 調べたい料理名
food_name = "カレー"

# クックパッドの検索結果のURL
base_url = "https://cookpad.com/search/" + food_name

# レシピのURLとタイトルを格納するリスト
recipe_urls = []
recipe_titles = []

# レシピの材料と分量を格納するリスト
recipe_ingredients = []
recipe_quantities = []

# 最初の10ページ分のレシピを取得する
for page in range(1, 11):
    # ページ番号を指定したURL
    url = base_url + "?page=" + str(page)
    # URLにアクセスしてHTMLを取得
    response = requests.get(url)
    # HTMLを解析してBeautifulSoupオブジェクトを作成
    soup = BeautifulSoup(response.text, "html.parser")
    # レシピ一覧の範囲を選択
    recipes = soup.find_all("div", class_="recipe-preview")
    # 各レシピについて処理する
    for recipe in recipes:
        # レシピのURLを取得してリストに追加
        recipe_url = recipe.find("a", class_="recipe-title")["href"]
        recipe_urls.append(recipe_url)
        # レシピのタイトルを取得してリストに追加
        recipe_title = recipe.find("a", class_="recipe-title").text.strip()
        recipe_titles.append(recipe_title)
        # レシピのURLにアクセスしてHTMLを取得
        response = requests.get(recipe_url)
        # HTMLを解析してBeautifulSoupオブジェクトを作成
        soup = BeautifulSoup(response.text, "html.parser")
        # 材料一覧の範囲を選択
        ingredients = soup.find_all("div", class_="ingredient_row")
        # 材料と分量を格納する辞書
        ingredient_dict = {}
        # 各材料について処理する
        for ingredient in ingredients:
            # 材料名を取得
            ingredient_name = ingredient.find("div", class_="ingredient_name").text.strip()
            # 分量を取得
            ingredient_quantity = ingredient.find("div", class_="ingredient_quantity").text.strip()
            # 辞書に材料名と分量を追加
            ingredient_dict[ingredient_name] = ingredient_quantity
        # リストに辞書を追加
        recipe_ingredients.append(ingredient_dict)
        # 分量のリストを作成
        quantity_list = list(ingredient_dict.values())
        # リストに分量のリストを追加
        recipe_quantities.append(quantity_list)

# レシピのデータをDataFrameに変換
df = pd.DataFrame({
    "URL": recipe_urls,
    "タイトル": recipe_titles,
    "材料": recipe_ingredients
})

# 分量のデータをDataFrameに変換
df_quantity = pd.DataFrame(recipe_quantities)

# データをExcelに書き込む
with pd.ExcelWriter("cookpad.xlsx") as writer:
    df.to_excel(writer, sheet_name="レシピ", index=False)
    df_quantity.to_excel(writer, sheet_name="分量", index=False)

