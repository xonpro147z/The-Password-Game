import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import string
import time
import pygame

class PasswordGame:
    def __init__(self, root):
        self.root = root
        self.root.title("The Password Game")
        self.root.geometry("500x500")
        pygame.mixer.init()

        self.selected_character = None
        self.character_images = ["pic5.png", "pic6.png", "pic7.png", "pic8.png", "pic9.png"]

        self.show_character_selection()

    def show_character_selection(self):
        self.clear_window()
        tk.Label(self.root, text="Chọn nhân vật", font=("Georgia", 14, "bold")).pack(pady=10)
        frame_select = tk.Frame(self.root)
        frame_select.pack()

        for img_name in self.character_images:
            img = Image.open(img_name).resize((80, 80))
            img = ImageTk.PhotoImage(img)
            btn = tk.Button(frame_select, image=img, command=lambda name=img_name: self.choose_character(name))
            btn.image = img
            btn.pack(side="left", padx=5)

    def choose_character(self, img_name):
        self.selected_character = img_name
        messagebox.showinfo("Chọn xong!", "Bạn đã chọn nhân vật!")
        self.show_game_screen()

    def show_game_screen(self):
        self.clear_window()

        bg_image = Image.open("pic1.png").resize((500, 500))
        self.bg_photo = ImageTk.PhotoImage(bg_image)
        self.canvas = tk.Canvas(self.root, width=500, height=500)
        self.canvas.pack(fill="both", expand=True)
        self.canvas.create_image(0, 0, image=self.bg_photo, anchor="nw")

        guide_frame = tk.Frame(self.root, bg="#333", padx=5, pady=5)
        guide_frame.place(x=100, y=50)
        guide_text = """- Chứa ít nhất một chữ cái in hoa (A-Z)
- Chứa ít nhất một chữ số (0-9)
- Chứa ít nhất một ký tự đặc biệt (@, #, $, %,...)
- Tổng các chữ số trong mật khẩu phải bằng 25
- Không chứa từ 'password'
- Phải có đúng 25 ký tự, không thiếu không dư"""
        guide_label = tk.Label(guide_frame, text=guide_text, fg="yellow", bg="#333", font=("Georgia", 10))
        guide_label.pack()

        self.entry_password = tk.Entry(self.root, width=30, font=("Georgia", 12))
        self.entry_password.place(x=150, y=200)
        self.btn_check = tk.Button(self.root, text="Kiểm tra", command=self.check_rules)
        self.btn_check.place(x=220, y=240)

    def check_rules(self):
        password = self.entry_password.get()

        rules = {
            "Ít nhất một chữ hoa": any(c.isupper() for c in password),
            "Ít nhất một số": any(c.isdigit() for c in password),
            "Ít nhất một ký tự đặc biệt": any(c in string.punctuation for c in password),
            "Tổng các chữ số phải bằng 25": sum(int(c) for c in password if c.isdigit()) == 25,
            "Không chứa từ 'password'": "password" not in password.lower(),
        }
        
        failed_rules = [rule for rule, passed in rules.items() if not passed]
        if failed_rules:
            pygame.mixer.Sound("sound1.mp3").play()
            self.show_lose_screen()
        else:
            pygame.mixer.Sound("sound2.mp3").play()
            self.show_win_screen()

    def show_win_screen(self):
        self.clear_window()
        pic4_img = Image.open("pic4.png").resize((500, 500))
        self.pic4_photo = ImageTk.PhotoImage(pic4_img)
        win_label = tk.Label(self.root, image=self.pic4_photo)
        win_label.image = self.pic4_photo
        win_label.place(x=0, y=0)

    def show_lose_screen(self):
        self.clear_window()

        img2 = Image.open("pic2.png")
        new_size = (500, 500)
        img2 = img2.resize(new_size)
        self.img2_photo = ImageTk.PhotoImage(img2)
        error_label = tk.Label(self.root, image=self.img2_photo)
        error_label.image = self.img2_photo
        error_label.place(x=0, y=0)
        self.root.update()
        time.sleep(2)

    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = PasswordGame(root)
    root.mainloop()
