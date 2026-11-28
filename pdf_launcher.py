import ctypes
import os

# 初期設定のPDFパス
PDF_PATH = (
    r"C:\Users\鵜澤　昂生\Downloads\minecraft_datapack_learning_plan (1).pdf"
)


def show_message_box(title, text, style):
  """Windows標準のメッセージボックスを表示する"""
  # style: 0=OKのみ, 4=はい/いいえ, 16=エラーアイコン, 64=情報アイコン
  return ctypes.windll.user32.MessageBoxW(0, text, title, style)


def main():
  # 「はい / いいえ」のUIダイアログを表示 (4: はい/いいえ + 64: 情報アイコン = 68)
  msg = (
      "Minecraft Datapack 学習プランを開きますか？\n\n"
      f"対象ファイル:\n{os.path.basename(PDF_PATH)}"
  )
  result = show_message_box("PDF Launcher", msg, 4 | 64)

  # 「はい (ID: 6)」が押された場合
  if result == 6:
    if os.path.exists(PDF_PATH):
      try:
        os.startfile(PDF_PATH)
      except Exception as e:
        show_message_box("起動エラー", f"起動に失敗しました:\n{e}", 0 | 16)
    else:
      show_message_box(
          "エラー", f"ファイルが見つかりません:\n{PDF_PATH}", 0 | 16
      )


if __name__ == "__main__":
  main()
