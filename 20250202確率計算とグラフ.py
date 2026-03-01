import math
import time
import matplotlib.pyplot as plt
import tkinter as tk
from matplotlib import rcParams

# ✅ **日本語フォントの設定（matplotlib用）**
rcParams['font.family'] = 'MS Gothic'  # Windows用
# rcParams['font.family'] = 'Noto Sans CJK JP'  # Mac/Linuxならこれ

# ✅ **確率計算関数（順列・組み合わせ）**
def permutation(n, r):
    """ 順列 P(n, r) = n! / (n-r)! """
    return math.factorial(n) // math.factorial(n - r)

def combination(n, r):
    """ 組み合わせ C(n, r) = n! / (r!(n-r)!) """
    return math.factorial(n) // (math.factorial(r) * math.factorial(n - r))

# ✅ **ユーザー入力（全体数, 選択数, 計算方法）**
n = int(input("全体数 n を入力してください: "))
r = int(input("選択数 r を入力してください: "))
calc_type = input("順列 (P) か 組み合わせ (C) を選択してください (P/C): ").strip().upper()

# ✅ **計算処理**
if calc_type == "P":
    result = permutation(n, r)
    explanation = f"順列 P({n}, {r}) は、{n}個の要素から{r}個を順番を考慮して選ぶ方法です。\n"
    explanation += f"計算式: P({n}, {r}) = {n}! / ({n}-{r})! = {result}"
elif calc_type == "C":
    result = combination(n, r)
    explanation = f"組み合わせ C({n}, {r}) は、{n}個の要素から{r}個を順番を考慮せずに選ぶ方法です。\n"
    explanation += f"計算式: C({n}, {r}) = {n}! / ({r}!({n}-{r})!) = {result}"
else:
    print("無効な入力です。P か C を選択してください。")
    exit()

# ✅ **計算結果の表示**
print("\n🔹 計算結果 🔹")
print(explanation)

# ✅ **グラフ描画**
plt.figure(figsize=(6, 4))
plt.bar(["全体数 (n)", "選択数 (r)"], [n, r], color=["blue", "green"])
plt.title(f"確率計算: {calc_type}({n}, {r})", fontsize=14)
plt.ylabel("値", fontsize=12)
plt.xticks(fontsize=12)
plt.show()

# ✅ **Tkinter で結果表示**
root = tk.Tk()
root.title("確率計算結果")

font_name = "MS Gothic"  # Windowsなら "Meiryo" でもOK
label = tk.Label(root, text=explanation, font=(font_name, 12), padx=20, pady=20)
label.pack()

root.mainloop()
