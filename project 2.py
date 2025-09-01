import tkinter as tk
import random
import pygame
from PIL import Image, ImageTk
import cv2

pygame.init()

collision_sound = pygame.mixer.Sound("mixkit-cartoon-kitty-begging-meow-92.wav")

def play_sound():
    collision_sound.play()

def play_video():
    cap = cv2.VideoCapture("istockphoto-1425772254-640_adpp_is.mp4")
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        img = Image.fromarray(frame)
        img = img.resize((600, 400))
        imgtk = ImageTk.PhotoImage(image=img)

        canvas.create_image(0, 0, anchor=tk.NW, image=imgtk)
        canvas.imgtk = imgtk
        canvas.update()
    cap.release()

class DodgeGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Dodge the Obstacles!")

        self.width = 600
        self.height = 400

        global canvas
        canvas = tk.Canvas(self.root, width=self.width, height=self.height, bg="#FADADD")
        canvas.pack()

        player_image = Image.open("Picture1.jpg")
        player_image = player_image.resize((50, 50))
        self.player_photo = ImageTk.PhotoImage(player_image)

        self.player = canvas.create_image(self.width // 2, self.height - 50, image=self.player_photo)
        self.player_speed = 20

        self.obstacles = []
        self.obstacle_speed = 5

        self.root.bind("<Left>", self.move_left)
        self.root.bind("<Right>", self.move_right)

        self.running = True
        self.game_loop()

    def move_left(self, event):
        x, y = canvas.coords(self.player)
        if x > 25:
            canvas.move(self.player, -self.player_speed, 0)

    def move_right(self, event):
        x, y = canvas.coords(self.player)
        if x < self.width - 25:
            canvas.move(self.player, self.player_speed, 0)

    def create_obstacle(self):
        x_position = random.randint(20, self.width - 20)
        obstacle = canvas.create_rectangle(x_position - 20, 0, x_position + 20, 40, fill="red")
        self.obstacles.append(obstacle)

    def move_obstacles(self):
        for obstacle in self.obstacles:
            canvas.move(obstacle, 0, self.obstacle_speed)
            x1, y1, x2, y2 = canvas.coords(obstacle)
            if y2 > self.height:
                canvas.delete(obstacle)
                self.obstacles.remove(obstacle)

            px, py = canvas.coords(self.player)
            if x1 < px < x2 and y1 < py < y2:
                self.running = False
                play_sound()
                self.end_game()

    def game_loop(self):
        if self.running:
            if random.randint(1, 50) == 1:
                self.create_obstacle()
            self.move_obstacles()
            self.root.after(50, self.game_loop)

    def end_game(self):
        canvas.create_text(self.width // 2, self.height // 2, text="Game Over!", font=("Arial", 24), fill="black")
        self.root.after(500, play_video)  
def main():
    root = tk.Tk()
    game = DodgeGame(root)
    root.mainloop()

if __name__ == "__main__":
    main()
