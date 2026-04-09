import tkinter as tk
from tkinter import filedialog, messagebox
from dac import encrypt_text, decrypt_text
from utils import read_file, write_file


class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Подвійний афінний шифр")

        self.file_path = ""

        # Кнопки
        tk.Button(root, text="Обрати файл", command=self.load_file).pack(pady=5)

        # Ключі
        self.a1 = self.create_entry("a1")
        self.b1 = self.create_entry("b1")
        self.a2 = self.create_entry("a2")
        self.b2 = self.create_entry("b2")

        tk.Button(root, text="Зашифрувати", command=self.encrypt).pack(pady=5)
        tk.Button(root, text="Розшифрувати", command=self.decrypt).pack(pady=5)

    def create_entry(self, label):
        frame = tk.Frame(self.root)
        frame.pack()
        tk.Label(frame, text=label).pack(side=tk.LEFT)
        entry = tk.Entry(frame)
        entry.pack(side=tk.LEFT)
        return entry

    def load_file(self):
        self.file_path = filedialog.askopenfilename()
        messagebox.showinfo("Файл", f"Обрано: {self.file_path}")

    def get_keys(self):
        return (
            int(self.a1.get()),
            int(self.b1.get()),
            int(self.a2.get()),
            int(self.b2.get())
        )

    def encrypt(self):
        try:
            text = read_file(self.file_path)
            a1, b1, a2, b2 = self.get_keys()
            result = encrypt_text(text, a1, b1, a2, b2)

            output = self.file_path.replace(".txt", "_enc.txt")
            write_file(output, result)

            messagebox.showinfo("Успіх", f"Зашифровано в {output}")
        except Exception as e:
            messagebox.showerror("Помилка", str(e))

    def decrypt(self):
        try:
            text = read_file(self.file_path)
            a1, b1, a2, b2 = self.get_keys()
            result = decrypt_text(text, a1, b1, a2, b2)

            output = self.file_path.replace(".txt", "_dec.txt")
            write_file(output, result)

            messagebox.showinfo("Успіх", f"Розшифровано в {output}")
        except Exception as e:
            messagebox.showerror("Помилка", str(e))
