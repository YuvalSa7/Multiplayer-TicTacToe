import socket

IP = '127.0.0.1'
PORT = 5555
SIZE = 1024 # גודל מקסימלי של הודעה לקבלה 

def start_client():
    # 1. יצירת Socket ללקוח [cite: 320]
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    try:
        # 2. ניסיון התחברות לשרת (מבצע 3-way handshake) [cite: 228, 378]
        client.connect((IP, PORT))
        
        # 3. קבלת הודעה מהשרת [cite: 366, 380]
        # הפונקציה "חוסמת" (Blocks) עד שהמידע מגיע [cite: 380]
        data = client.recv(SIZE).decode('utf-8')
        print(f"[SERVER SAYS]: {data}")
        
    except Exception as e:
        print(f"[ERROR] Could not connect: {e}")
        
    finally:
        # 4. סגירת הקשר [cite: 327]
        client.close()

if __name__ == "__main__":
    start_client()