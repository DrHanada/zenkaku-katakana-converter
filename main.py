import tkinter as tk
from tkinter import scrolledtext

__version__ = "0.1.0"


def create_kana_mapping():
    return {
        'ア': 'ｱ', 'イ': 'ｲ', 'ウ': 'ｳ', 'エ': 'ｴ', 'オ': 'ｵ',
        'カ': 'ｶ', 'キ': 'ｷ', 'ク': 'ｸ', 'ケ': 'ｹ', 'コ': 'ｺ',
        'サ': 'ｻ', 'シ': 'ｼ', 'ス': 'ｽ', 'セ': 'ｾ', 'ソ': 'ｿ',
        'タ': 'ﾀ', 'チ': 'ﾁ', 'ツ': 'ﾂ', 'テ': 'ﾃ', 'ト': 'ﾄ',
        'ナ': 'ﾅ', 'ニ': 'ﾆ', 'ヌ': 'ﾇ', 'ネ': 'ﾈ', 'ノ': 'ﾉ',
        'ハ': 'ﾊ', 'ヒ': 'ﾋ', 'フ': 'ﾌ', 'ヘ': 'ﾍ', 'ホ': 'ﾎ',
        'マ': 'ﾏ', 'ミ': 'ﾐ', 'ム': 'ﾑ', 'メ': 'ﾒ', 'モ': 'ﾓ',
        'ヤ': 'ﾔ', 'ユ': 'ﾕ', 'ヨ': 'ﾖ',
        'ラ': 'ﾗ', 'リ': 'ﾘ', 'ル': 'ﾙ', 'レ': 'ﾚ', 'ロ': 'ﾛ',
        'ワ': 'ﾜ', 'ヲ': 'ｦ', 'ン': 'ﾝ',
        'ァ': 'ｧ', 'ィ': 'ｨ', 'ゥ': 'ｩ', 'ェ': 'ｪ', 'ォ': 'ｫ',
        'ャ': 'ｬ', 'ュ': 'ｭ', 'ョ': 'ｮ', 'ッ': 'ｯ',
        'ー': 'ｰ', 'ヴ': 'ｳﾞ', 'ガ': 'ｶﾞ', 'ギ': 'ｷﾞ', 'グ': 'ｸﾞ',
        'ゲ': 'ｹﾞ', 'ゴ': 'ｺﾞ', 'ザ': 'ｻﾞ', 'ジ': 'ｼﾞ', 'ズ': 'ｽﾞ',
        'ゼ': 'ｾﾞ', 'ゾ': 'ｿﾞ', 'ダ': 'ﾀﾞ', 'ヂ': 'ﾁﾞ', 'ヅ': 'ﾂﾞ',
        'デ': 'ﾃﾞ', 'ド': 'ﾄﾞ', 'バ': 'ﾊﾞ', 'ビ': 'ﾋﾞ', 'ブ': 'ﾌﾞ',
        'ベ': 'ﾍﾞ', 'ボ': 'ﾎﾞ', 'パ': 'ﾊﾟ', 'ピ': 'ﾋﾟ', 'プ': 'ﾌﾟ',
        'ペ': 'ﾍﾟ', 'ポ': 'ﾎﾟ', 'ヷ': 'ﾜﾞ', 'ヸ': 'ｲﾞ', 'ヹ': 'ｴﾞ',
        'ヺ': 'ｦﾞ', 'ヽ': 'ヽ', 'ヾ': 'ヾ'
    }


def convert_zenkaku_to_hankaku(text, mapping):
    return ''.join(mapping.get(char, char) for char in text)


def create_gui(mapping):
    def convert():
        input_text = input_area.get("1.0", tk.END).rstrip('\n')
        output = convert_zenkaku_to_hankaku(input_text, mapping)

        output_area.config(state=tk.NORMAL)
        output_area.delete("1.0", tk.END)
        output_area.insert(tk.END, output)
        output_area.config(state=tk.DISABLED)

        root.clipboard_clear()
        root.clipboard_append(output)
        root.update()

    def clear_input():
        input_area.delete("1.0", tk.END)

    root = tk.Tk()
    root.title("全角カタカナ変換ツール")

    tk.Label(root, text="入力テキスト:").grid(row=0, column=0, sticky="w")
    input_area = scrolledtext.ScrolledText(root, width=50, height=10)
    input_area.grid(row=1, column=0, columnspan=2, padx=5, pady=5)

    button_frame = tk.Frame(root)
    button_frame.grid(row=2, column=0, columnspan=2, pady=5)

    convert_btn = tk.Button(button_frame, text="変換実行", command=convert)
    convert_btn.pack(side=tk.LEFT, padx=5)

    clear_btn = tk.Button(button_frame, text="入力消去", command=clear_input)
    clear_btn.pack(side=tk.LEFT, padx=5)

    tk.Label(root, text="変換結果（自動でクリップボードにコピーされます）:").grid(row=3, column=0, sticky="w")
    output_area = scrolledtext.ScrolledText(root, width=50, height=10, state=tk.DISABLED)
    output_area.grid(row=4, column=0, columnspan=2, padx=5, pady=5)

    root.mainloop()


if __name__ == "__main__":
    kana_mapping = create_kana_mapping()
    create_gui(kana_mapping)
