import math
import time
import os

# 画面クリア
def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

# 一文字ずつ表示する関数
def type_out(text, delay=0.05):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

# 安全な数値入力 (float)
def safe_float_input(prompt):
    while True:
        try:
            value = float(input(prompt))
            return value
        except ValueError:
            type_out("⚠ 数値を入力してください。", 0.05)

# 順列の計算
def permutation(n, r):
    return math.factorial(n) // math.factorial(n - r)

# 組み合わせの計算
def combination(n, r):
    return math.factorial(n) // (math.factorial(r) * math.factorial(n - r))

# 確率の計算 (単純な事象の確率)
def probability():
    clear_screen()
    type_out("確率計算 (成功確率) を計算します。", 0.05)
    favorable_outcomes = safe_float_input("成功する場合の数を入力してください: ")
    total_outcomes = safe_float_input("全体の試行回数を入力してください: ")

    if total_outcomes == 0:
        type_out("⚠ 全体の試行回数は 0 にはできません。", 0.05)
        return

    result = favorable_outcomes / total_outcomes
    type_out(f"P(成功) = {favorable_outcomes} / {total_outcomes} = {result:.4f}", 0.05)
    input("\nEnterキーを押して続ける...")

# 少なくとも1回成功する確率
def at_least_one_success():
    clear_screen()
    type_out("少なくとも1回成功する確率を計算します。", 0.05)
    success_prob = safe_float_input("1回の試行で成功する確率 (0～1) を入力してください: ")
    trials = safe_float_input("試行回数を入力してください: ")

    if not (0 <= success_prob <= 1):
        type_out("⚠ 確率は 0 以上 1 以下である必要があります。", 0.05)
        return

    result = 1 - (1 - success_prob) ** trials
    type_out(f"少なくとも1回成功する確率 = 1 - (1 - {success_prob})^{trials} = {result:.4f}", 0.05)
    input("\nEnterキーを押して続ける...")

# 条件付き確率 P(A|B) = P(A∩B) / P(B)
def conditional_probability():
    clear_screen()
    type_out("条件付き確率 P(A|B) を計算します。", 0.05)
    pa_b = safe_float_input("P(A ∩ B) (AとB両方が発生する確率) を入力してください: ")
    pb = safe_float_input("P(B) (Bが発生する確率) を入力してください: ")

    if pb == 0:
        type_out("⚠ P(B) は 0 にはできません。", 0.05)
        return

    result = pa_b / pb
    type_out(f"P(A|B) = {pa_b} / {pb} = {result:.4f}", 0.05)
    input("\nEnterキーを押して続ける...")

# ベイズの定理 P(A|B) = (P(B|A) * P(A)) / P(B)
def bayes_theorem():
    clear_screen()
    type_out("ベイズの定理 P(A|B) を計算します。", 0.05)
    p_b_given_a = safe_float_input("P(B|A) (Aが起こったときのBの確率) を入力してください: ")
    p_a = safe_float_input("P(A) (Aが発生する確率) を入力してください: ")
    p_b = safe_float_input("P(B) (Bが発生する確率) を入力してください: ")

    if p_b == 0:
        type_out("⚠ P(B) は 0 にはできません。", 0.05)
        return

    result = (p_b_given_a * p_a) / p_b
    type_out(f"P(A|B) = (P(B|A) × P(A)) / P(B) = {result:.4f}", 0.05)
    input("\nEnterキーを押して続ける...")

# メイン処理
def main():
    clear_screen()
    type_out("確率計算ツールへようこそ！", 0.05)
    time.sleep(1)

    while True:
        clear_screen()
        type_out("以下の計算が可能です:", 0.05)
        type_out("1. 順列 (Permutation: P(n, r))", 0.05)
        type_out("2. 組み合わせ (Combination: C(n, r))", 0.05)
        type_out("3. 確率計算 (成功確率)", 0.05)
        type_out("4. 少なくとも1回成功する確率", 0.05)
        type_out("5. 条件付き確率 P(A|B)", 0.05)
        type_out("6. ベイズの定理", 0.05)
        type_out("7. 終了", 0.05)

        choice = input("\n計算したい番号を入力してください: ")

        if choice == "1":
            clear_screen()
            type_out("順列 (Permutation) を計算します。", 0.05)
            n = safe_float_input("全体の要素数 (n) を入力してください: ")
            r = safe_float_input("選択する要素数 (r) を入力してください: ")
            result = permutation(int(n), int(r))
            type_out(f"P({int(n)}, {int(r)}) = {int(n)}! / ({int(n)}-{int(r)})! = {result} 通り", 0.05)
            input("\nEnterキーを押して続ける...")

        elif choice == "2":
            clear_screen()
            type_out("組み合わせ (Combination) を計算します。", 0.05)
            n = safe_float_input("全体の要素数 (n) を入力してください: ")
            r = safe_float_input("選択する要素数 (r) を入力してください: ")
            result = combination(int(n), int(r))
            type_out(f"C({int(n)}, {int(r)}) = {int(n)}! / ({int(r)}! × ({int(n)}-{int(r)})!) = {result} 通り", 0.05)
            input("\nEnterキーを押して続ける...")

        elif choice == "3":
            probability()

        elif choice == "4":
            at_least_one_success()

        elif choice == "5":
            conditional_probability()

        elif choice == "6":
            bayes_theorem()

        elif choice == "7":
            clear_screen()
            type_out("プログラムを終了します。", 0.05)
            break

        else:
            type_out("⚠ 無効な入力です。1～7を選んでください。", 0.05)
            time.sleep(1)

if __name__ == "__main__":
    main()
