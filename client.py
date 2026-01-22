import socket
import threading
import tkinter as tk
from tkinter import messagebox

# הגדרות חיבור [cite: 132]
IP = '127.0.0.1'
PORT = 5555

class TicTacToeClient:
    def __init__(self):
        # 1. יצירת Socket [cite: 320, 333]
        self.client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        
        # 2. הקמת ממשק גרפי (Tkinter)
        self.root = tk.Tk()
        self.root.title("Tic-Tac-Toe Online")
        
        # יצירת לוח 3x3 (לשני שחקנים בתור התחלה) [cite: 419]
        self.buttons = [[None for _ in range(3)] for _ in range(3)]
        for r in range(3):
            for c in range(3):
                self.buttons[r][c] = tk.Button(self.root, text="", font=('Arial', 20), 
                                             width=5, height=2,
                                             command=lambda row=r, col=c: self.send_move(row, col))
                self.buttons[r][c].grid(row=r, column=c)

    def start(self):
        try:
            # התחברות לשרת [cite: 326, 378]
            self.client.connect((IP, PORT))
            print(f"[SUCCESS] Connected to server at {IP}:{PORT}")
            # הפעלת Thread לקבלת הודעות כדי לא לחסום את החלון 
            receive_thread = threading.Thread(target=self.receive_messages, daemon=True)
            receive_thread.start()
            
            self.root.mainloop() # לולאת ה-GUI הראשית
        except Exception as e:
            print(f"Connection error: {e}")
        finally:
            #self.client.close() [cite: 368]
            messagebox.showerror("Connection Error", f"Could not connect to server: {e}")
            self.root.destroy() # סגירת החלון אם אין חיבור

    def send_move(self, r, c):
        # שליחת הקואורדינציות לשרת [cite: 326]
        move = f"{r},{c}"
        self.client.send(move.encode('utf-8'))

    def receive_messages(self):
        while True:
            try:
                # קבלת נתונים מהשרת [cite: 366, 380]
                data = self.client.recv(1024).decode('utf-8')
                if not data:
                    print("Server disconnected.")
                    break
                print(f"Message from server: {data}")
                # כאן נוסיף בעתיד לוגיקה לעדכון הלוח על המסך [cite: 437]
            except:
                break

if __name__ == "__main__":
    client_game = TicTacToeClient()
    client_game.start()