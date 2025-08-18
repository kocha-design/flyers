import socket
import threading
import tkinter as tk
from tkinter import simpledialog, scrolledtext

# ------------------ CONNECTION SETUP ------------------
host = '127.0.0.1'  # Server IP
port = 5555
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((host, port))

# ------------------ GUI SETUP ------------------
root = tk.Tk()
root.title("Chat App")
root.geometry("400x500")

# Chat messages area
messages_frame = scrolledtext.ScrolledText(root, state='disabled')
messages_frame.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

# Input box
input_user = tk.StringVar()
input_field = tk.Entry(root, text=input_user)
input_field.pack(padx=10, pady=(0,10), fill=tk.X)

# Send button
def write():
    message = input_user.get()
    if message:
        client.send(f'{nickname}: {message}'.encode('utf-8'))
        input_user.set('')

send_button = tk.Button(root, text="Send", command=write)
send_button.pack(pady=(0,10))

# Send message with Enter key
input_field.bind("<Return>", lambda event: write())

# ------------------ RECEIVE MESSAGES ------------------
def receive():
    while True:
        try:
            message = client.recv(1024).decode('utf-8')
            if message == 'NICK':
                client.send(nickname.encode('utf-8'))
            else:
                messages_frame.config(state='normal')
                messages_frame.insert(tk.END, message + '\n')
                messages_frame.yview(tk.END)
                messages_frame.config(state='disabled')
        except:
            print("Connection lost!")
            client.close()
            break

# ------------------ NICKNAME ------------------
nickname = simpledialog.askstring("Nickname", "Ingiza nickname yako:", parent=root)

# ------------------ START RECEIVE THREAD ------------------
receive_thread = threading.Thread(target=receive)
receive_thread.daemon = True
receive_thread.start()

# ------------------ RUN GUI ------------------
root.mainloop()
