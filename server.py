import socket
import threading    

# הגדרות רשת בסיסיות
# Loopback - localhost
IP = '127.0.0.1' 
PORT = 5555


def handle_client(client_socket, client_address):
    print(f"[THREAD] Started for {client_address}")

    try:
        msg = "Welcome to Tic-Tac-Toe! You are connected."
    
        # שליחת הודעת קבלת פנים ללקוח [cite: 326]
        client_socket.send(msg.encode('utf-8')) 
    
        # לולאת התקשורת - כאן ה-recv נמצא בתוך while True
        while True:
            # השרת מחכה למידע מהלקוח הספציפי הזה [cite: 366, 380]
            data = client_socket.recv(1024).decode('utf-8')
                
            if not data:
                # אם הלקוח סגר את הקשר מרצונו [cite: 252, 438]
                break
                    
            print(f"[{client_address}] sent: {data}")
            # כאן נשלח חזרה תשובה או נעדכן את הלוח
            
    except Exception as e:
        print(f"[ERROR] with {client_address}: {e}")
    
    finally:
        client_socket.close() # סגירת ה-Socket בסיום [cite: 256, 368]
        print(f"[DISCONNECTED] {client_address} left.")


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
            
            # לכל שחקן חדש, נפתח "תהליכון" (Thread) נפרד 
            thread = threading.Thread(target=handle_client, args=(client_socket, client_address))
            thread.start()

            print(f"[ACTIVE CONNECTIONS] {threading.active_count() - 1}")

            
    except Exception as e:
        print(f"[ERROR] {e}")
    
    finally:
        server.close() # סגירת ה-Socket הראשי בסיום [cite: 368]

if __name__ == "__main__":
    start_server()