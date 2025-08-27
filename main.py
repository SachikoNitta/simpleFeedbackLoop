import json
from datetime import datetime

# 擬似的に小説を生成する関数（後でLLMに差し替え可）
def generate_story():
    samples = [
        "夜の街に灯りがともり、猫たちは影のようにすり抜けていった。",
        "夜の街に灯りがともる。――その瞬間、猫たちはスッと影みたいに路地を横切っていった。まるで誰かに見られるのを嫌がってるみたいに。",
        "街灯がポツポツ点きはじめると、黒猫の群れが影のようにすり抜けていった。……いや、ホントに影かと思ったわ。",
        "夜の街に光が点じられる頃、猫たちは影そのものとなり人目を避けて消えた。",
        "Yo 光と闇のborderline、catはsilent crime、影でshine。",
        "ぱっと点いた街灯に、影のような猫のシルエットが走る。――ねぇ、どうしてこんなに切なく見えるの？",
        "夜の街に明かりがともる――次の瞬間、猫たちは黒い残像となって走り抜けていたッ！！"
    ]
    import random
    return random.choice(samples)

# 評価を保存する
def save_feedback(text, score, comment=""):
    record = {
        "text": text,
        "score": score,
        "comment": comment,
        "timestamp": datetime.now().isoformat()
    }
    with open("feedback.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")

def main():
    while True:
        # 1. 小説生成
        story = generate_story()
        print("\n=== 生成された小説 ===")
        print(story)

        # 2. スコア入力
        try:
            score = int(input("この作品のスコアは？ (1〜5, スキップ=9, 終了=0): "))
        except ValueError:
            print("数字で入力してね！")
            continue

        if score == 0:
            print("終了します。")
            break
        elif score == 9:
            print("スキップしました ↩️")
            continue

        comment = input("コメント（任意）: ")

        # 3. 保存
        save_feedback(story, score, comment)
        print("保存しました ✅")

if __name__ == "__main__":
    main()
