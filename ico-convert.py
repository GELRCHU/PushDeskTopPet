from PIL import Image, ImageTk
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import os
import sys


class ImageToIconConverter:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("图片转图标工具")
        self.root.geometry("500x500")
        self.setup_ui()

    def setup_ui(self):
        # 主框架
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)

        # 标题
        title_label = ttk.Label(main_frame, text="图片转图标工具", font=("Arial", 16, "bold"))
        title_label.pack(pady=10)

        # 选择文件按钮
        select_btn = ttk.Button(main_frame, text="选择图片文件", command=self.select_file)
        select_btn.pack(pady=10)

        # 文件路径显示
        self.file_label = ttk.Label(main_frame, text="未选择文件", wraplength=400)
        self.file_label.pack(pady=5)

        # 预览区域
        self.preview_label = ttk.Label(main_frame, text="图片预览将显示在这里")
        self.preview_label.pack(pady=10)

        # 尺寸选择框架
        size_frame = ttk.LabelFrame(main_frame, text="选择图标尺寸", padding="10")
        size_frame.pack(fill=tk.X, pady=10)

        self.size_vars = {}
        sizes = [(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)]

        for i, size in enumerate(sizes):
            var = tk.BooleanVar(value=True)
            self.size_vars[size] = var
            cb = ttk.Checkbutton(size_frame, text=f"{size[0]}x{size[1]}", variable=var)
            cb.grid(row=i // 3, column=i % 3, sticky=tk.W, padx=5, pady=2)

        # 转换按钮
        convert_btn = ttk.Button(main_frame, text="转换为图标", command=self.convert_to_icon)
        convert_btn.pack(pady=20)

        # 进度条
        self.progress = ttk.Progressbar(main_frame, mode='indeterminate')
        self.progress.pack(fill=tk.X, pady=5)

        # 状态标签
        self.status_label = ttk.Label(main_frame, text="就绪")
        self.status_label.pack(pady=5)

    def select_file(self):
        file_path = filedialog.askopenfilename(
            title="选择图片文件",
            filetypes=[
                ("图片文件", "*.png *.jpg *.jpeg *.bmp *.gif"),
                ("所有文件", "*.*")
            ]
        )

        if file_path:
            self.file_path = file_path
            self.file_label.config(text=f"已选择: {os.path.basename(file_path)}")
            self.show_preview(file_path)
            self.status_label.config(text="图片已加载，请选择保存位置")

    def show_preview(self, file_path):
        try:
            img = Image.open(file_path)
            # 调整预览大小
            img.thumbnail((150, 150))
            photo = ImageTk.PhotoImage(img)
            self.preview_label.config(image=photo)
            self.preview_label.image = photo  # 保持引用
        except Exception as e:
            self.preview_label.config(text=f"预览加载失败: {str(e)}")

    def convert_to_icon(self):
        if not hasattr(self, 'file_path'):
            messagebox.showwarning("警告", "请先选择图片文件")
            return

        try:
            # 获取选中的尺寸
            selected_sizes = [size for size, var in self.size_vars.items() if var.get()]

            if not selected_sizes:
                messagebox.showwarning("警告", "请至少选择一个图标尺寸")
                return

            output_path = filedialog.asksaveasfilename(
                title="保存图标文件",
                defaultextension=".ico",
                filetypes=[("图标文件", "*.ico")],
                initialfile=os.path.splitext(os.path.basename(self.file_path))[0] + ".ico"
            )

            if output_path:
                self.progress.start()
                self.status_label.config(text="正在转换...")
                self.root.update()  # 更新界面

                self.convert_to_ico(self.file_path, output_path, selected_sizes)

                self.progress.stop()
                self.status_label.config(text="转换完成！")
                messagebox.showinfo("成功", f"图标已保存至:\n{output_path}")

        except Exception as e:
            self.progress.stop()
            self.status_label.config(text="转换失败")
            messagebox.showerror("错误", f"转换失败:\n{str(e)}")

    def convert_to_ico(self, input_image, output_ico, sizes):
        """转换图片为图标"""
        img = Image.open(input_image)

        # 转换为RGBA模式
        if img.mode != 'RGBA':
            img = img.convert('RGBA')

        # 保存为ico格式
        img.save(output_ico, format='ICO', sizes=sizes)

    def run(self):
        self.root.mainloop()


# 创建并运行应用
def main():
    try:
        converter = ImageToIconConverter()
        converter.run()
    except Exception as e:
        print(f"程序运行出错: {e}")
        input("按回车键退出...")


if __name__ == "__main__":
    main()