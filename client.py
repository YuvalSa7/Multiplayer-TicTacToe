import socket
import threading
import tkinter as tk

IP = '127.0.0.1'
PORT = 5555

class TicTacToeClient:
    def __init__(self, r=3):
        self.board_size = r + 1 # גודל הלוח: (r+1)^2 
        self.client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        
        self.root = tk.Tk()
        self.root.title("Tic-Tac-Toe Online")
        
        # יצירת לוח כפתורים דינמי [cite: 435, 437]
        self.buttons = [[None for _ in range(self.board_size)] for _ in range(self.board_size)]
        for i in range(self.board_size):
            for j in range(self.board_size):
                btn = tk.Button(self.root, text="", font=('Arial', 20), width=5, height=2,
                                command=lambda r=i, c=j: self.send_move(r, c))
                btn.grid(row=i, column=j)
                self.buttons[i][j] = btn

    def send_move(self, row, col):
        move = f"{row},{col}"
        self.client.send(move.encode('utf-8')) # שליחת נתונים [cite: 326]

    def receive_messages(self):
        while True:
            try:
                # קבלת נתונים ב-Thread נפרד למניעת חסימה 
                data = self.client.recv(1024).decode('utf-8')
                if data: print(f"[SERVER]: {data}")
                else: break
            except: break

    def start(self):
        try:
            self.client.connect((IP, PORT)) # חיבור לשרת [cite: 326, 378]
            threading.Thread(target=self.receive_messages, daemon=True).start()
            self.root.mainloop() # לולאת ה-GUI
        finally:
            self.client.close() # ניתוק מסודר [cite: 327, 438]

if __name__ == "__main__":
    TicTacToeClient().start()