import socket
import threading
import tkinter as tk
from tkinter import scrolledtext
from tkinter import messagebox

# --- GUI Setup ---
# The main application window for the client
root = tk.Tk()
root.title("Client Chat")
root.geometry("500x400")
root.configure(bg="#f0f0f0")
root.resizable(False, False)

# Main frame for padding and layout
main_frame = tk.Frame(root, padx=10, pady=10, bg="#f0f0f0")
main_frame.pack(fill="both", expand=True)

# Scrolled text widget for displaying messages
message_display = scrolledtext.ScrolledText(main_frame, state="disabled", wrap=tk.WORD, height=15, font=("Arial", 10), bd=2, relief=tk.GROOVE, bg="#ffffff")
message_display.pack(padx=5, pady=5, fill="both", expand=True)

# Frame for the input field and send button
input_frame = tk.Frame(main_frame, bg="#f0f0f0")
input_frame.pack(fill="x", pady=5)

message_entry = tk.Entry(input_frame, width=40, font=("Arial", 10), bd=2, relief=tk.SUNKEN)
message_entry.pack(side="left", padx=(0, 5), fill="x", expand=True)

def send_message_from_gui():
    """Retrieves text from the entry box and sends it to the server."""
    message = message_entry.get()
    if message:
        try:
            # Check if connected before sending
            if client_socket:
                client_socket.sendall(message.encode('utf-8'))
                append_message(f"Client: {message}")
                message_entry.delete(0, tk.END)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to send message: {e}")

send_button = tk.Button(input_frame, text="Send", command=send_message_from_gui, font=("Arial", 10, "bold"), bg="#2196F3", fg="white", activebackground="#1e88e5", relief=tk.RAISED, bd=3)
send_button.pack(side="right")

# --- Socket & Threading Logic ---
HOST = '127.0.0.1'
PORT = 65432
client_socket = None

def append_message(message):
    """Updates the GUI message display thread-safely."""
    message_display.config(state="normal")
    message_display.insert(tk.END, message + "\n")
    message_display.config(state="disabled")
    message_display.yview(tk.END)

def receive_messages():
    """Listens for and displays messages from the server."""
    global client_socket
    try:
        while True:
            data = client_socket.recv(1024)
            if not data:
                break
            # Display received message in the GUI
            append_message(f"Server: {data.decode('utf-8')}")
    except socket.error as e:
        append_message(f"Server connection lost: {e}")
    finally:
        if client_socket:
            client_socket.close()
            client_socket = None

def start_client():
    """Connects to the server and starts a receive thread."""
    global client_socket
    try:
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client_socket.connect((HOST, PORT))
        append_message("Connected to server.")
        receive_thread = threading.Thread(target=receive_messages, daemon=True)
        receive_thread.start()
    except Exception as e:
        messagebox.showerror("Error", f"Could not connect to server: {e}")
        root.quit()

def on_closing():
    """Handles window closing event to properly shut down the client."""
    global client_socket
    if client_socket:
        client_socket.close()
    root.destroy()

# Start the client connection when the GUI is ready
root.protocol("WM_DELETE_WINDOW", on_closing)
start_client()

# Start the GUI event loop
root.mainloop()
