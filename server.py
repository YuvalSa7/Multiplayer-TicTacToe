import socket

import socket
import threading

# הגדרות רשת בסיסיות
# Loopback - localhost
IP = '127.0.0.1' 
PORT = 5555

def start_server():
    # 1. יצירת Socket חדש מסוג IPv4 ופרוטוקול TCP [cite: 333, 334]
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    
    try:
        # 2. שיוך ה-Socket לכתובת ה-IP ולפורט שהגדרנו [cite: 321, 335]
        server.bind((IP, PORT))
        
        # 3. העברת השרת למצב "האזנה" לחיבורים נכנסים [cite: 323, 338]
        server.listen()
        print(f"[SERVER] Listening on {IP}:{PORT}")
        
        while True:
            # 4. המתנה לחיבור חדש (פונקציה חוסמת) [cite: 324, 393]
            client_socket, client_address = server.accept()
            print(f"[NEW CONNECTION] {client_address} connected.")
            
            # כאן נשלב בהמשך Multi-threading לטיפול בכמה שחקנים במקביל [cite: 399]
            client_socket.close() # סגירה זמנית רק לצורך הבדיקה הראשונית [cite: 327]
            
    except Exception as e:
        print(f"[ERROR] {e}")
    finally:
        server.close() # סגירת ה-Socket הראשי בסיום [cite: 368]

if __name__ == "__main__":
    start_server()