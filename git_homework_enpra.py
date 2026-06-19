import math

def calculate_lcm(x, y):
    """2つの整数の最小公倍数計算"""
    return abs(x * y) // math.gcd(x, y)

def main():
    print("=== 四則演算＋最小公倍数の計算プログラム ===")
    
    try:
        num1 = int(input("1つ目の整数を入力してください: "))
        num2 = int(input("2つ目の整数を入力してください: "))
    except ValueError:
        print("エラー: 整数を入力してください。")
        return

    print("\n--- 計算結果 ---")

    print(f"足し算 ({num1} + {num2}) = {num1 + num2}")
    print(f"引き算 ({num1} - {num2}) = {num1 - num2}")
    print(f"掛け算 ({num1} × {num2}) = {num1 * num2}")
    
    if num2 != 0:
        print(f"割り算 ({num1} ÷ {num2}) = {num1 / num2}")
    else:
        print("割り算: 0で割ることはできません。")

    lcm_result = calculate_lcm(num1, num2)
    print(f"追加機能（最小公倍数）: {num1} と {num2} の最小公倍数は {lcm_result} です")

if __name__ == "__main__":
    main()