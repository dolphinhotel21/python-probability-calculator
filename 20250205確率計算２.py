import math
import time
import matplotlib.pyplot as plt
import tkinter as tk
from matplotlib import rcParams

# ✅ 日本語フォントの設定（matplotlib用）
rcParams['font.family'] = 'MS Gothic'  # Windows用

# ✅ 確率計算関数（順列・組み合わせ）
def permutation(n, r):
    """ 順列 P(n, r) = n! / (n-r)! """
    return math.factorial(n) // math.factorial(n - r)

def combination(n, r):
    """ 組み合わせ C(n, r) = n! / (r!(n-r)!) """
    return math.factorial(n) // (math.factorial(r) * math.factorial(n - r))

def expand_factorial(n, r, is_permutation=True):
    """ 計算式を展開表示する関数 """
    terms = [str(i) for i in range(n, n-r, -1)]
    expanded_expr = " × ".join(terms)
    
    if is_permutation:
        return f"{n}! / ({n}-{r})! = {expanded_expr}"
    else:
        denom_terms = [str(i) for i in range(r, 0, -1)]
        expanded_denom = " × ".join(denom_terms)
        return f"{n}! / ({r}!({n}-{r})!) = ({expanded_expr}) / ({expanded_denom})"

# ✅ ユーザー入力（全体数, 選択数, 計算方法）
print("確率計算には以下の2種類があります。")
print("🔹 順列 (P): 順番を考慮する場合。例えば、100人から3人を順番に選ぶケース。")
print("🔹 組み合わせ (C): 順番を考慮しない場合。例えば、100人から3人を選ぶケース。")

n = int(input("\n全体の要素数 n を入力してください: "))
r = int(input("選択する要素数 r を入力してください: "))
calc_type = input("順列 (P) か 組み合わせ (C) を選択してください (P/C): ").strip().upper()

# ✅ 計算処理
if calc_type == "P":
    result = permutation(n, r)
    explanation = f"順列 P({n}, {r}) は、{n}個の要素から{r}個を**順番を考慮して**選ぶ方法です。\n"
    expanded_formula = expand_factorial(n, r, True)
    explanation += f"計算式: {expanded_formula} = {result}通り"
elif calc_type == "C":
    result = combination(n, r)
    explanation = f"組み合わせ C({n}, {r}) は、{n}個の要素から{r}個を**順番を考慮せず**に選ぶ方法です。\n"
    expanded_formula = expand_factorial(n, r, False)
    explanation += f"計算式: {expanded_formula} = {result}通り"
else:
    print("無効な入力です。P か C を選択してください。")
    exit()

# ✅ 計算結果の表示
print("\n🔹 計算結果 🔹")
print(explanation)

# ✅ グラフ描画
plt.figure(figsize=(6, 4))
plt.bar(["全体数 (n)", "選択数 (r)"], [n, r], color=["blue", "green"])
plt.title(f"確率計算: {calc_type}({n}, {r})", fontsize=14)
plt.ylabel("値", fontsize=12)
plt.xticks(fontsize=12)
plt.show()

# ✅ Tkinter で結果表示
root = tk.Tk()
root.title("確率計算結果")

font_name = "MS Gothic"
label = tk.Label(root, text=explanation, font=(font_name, 12), padx=20, pady=20, justify="left")
label.pack()

root.mainloop()
