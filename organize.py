import os
import shutil

SOURCE = r"downloads"
TARGET = r"sorted"
DRY_RUN = False  # 先预览；确认无误改成 False 才真移动

CATEGORY = {
    "图片": [".jpg", ".png", ".jpeg", ".gif"],
    "文档": [".pdf", ".doc", ".docx", ".txt"],
    "代码": [".py", ".js", ".html", ".css"],
    "压缩包": [".zip", ".rar", ".tar", ".gz"],
    "其他": []
}

def get_category(filename):
    ext = os.path.splitext(filename)[1].lower()
    for cat, exts in CATEGORY.items():
        if ext in exts:
            return cat
    return "其他"

def organize():
    if not os.path.exists(TARGET):
        os.makedirs(TARGET)
    for file in os.listdir(SOURCE):
        src_path = os.path.join(SOURCE, file)
        if os.path.isfile(src_path):
            cat = get_category(file)
            cat_dir = os.path.join(TARGET, cat)
            if not os.path.exists(cat_dir):
                os.makedirs(cat_dir)
            dst_path = os.path.join(cat_dir, file)
            if DRY_RUN:
                print(f"[预览] {file} -> {cat}/")
            else:
                shutil.move(src_path, dst_path)
                print(f"移动: {file} -> {cat}/")

if __name__ == "__main__":
    organize()
    print("整理完成！")
