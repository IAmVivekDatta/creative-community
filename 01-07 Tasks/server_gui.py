import socket
import threading
import tkinter as tk
from tkinter import scrolledtext
from tkinter import messagebox

# --- GUI Setup ---
# The main application window for the server
root = tk.Tk()
root.title("Server Chat")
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
    """Retrieves text from the entry box and sends it to the client."""
    message = message_entry.get()
    if message:
        try:
            # Check if a client is connected before sending
            if conn:
                conn.sendall(message.encode('utf-8'))
                append_message(f"Server: {message}")
                message_entry.delete(0, tk.END)
            else:
                messagebox.showerror("Error", "No client connected.")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to send message: {e}")

send_button = tk.Button(input_frame, text="Send", command=send_message_from_gui, font=("Arial", 10, "bold"), bg="#4CAF50", fg="white", activebackground="#45a049", relief=tk.RAISED, bd=3)
send_button.pack(side="right")

# --- Socket & Threading Logic ---
HOST = '127.0.0.1'
PORT = 65432
conn = None
server_socket = None

def append_message(message):
    """Updates the GUI message display thread-safely."""
    message_display.config(state="normal")
    message_display.insert(tk.END, message + "\n")
    message_display.config(state="disabled")
    message_display.yview(tk.END)

def handle_client_connection():
    """Handles all communication with the client."""
    global conn
    append_message("Waiting for a client connection...")
    try:
        conn, addr = server_socket.accept()
        append_message(f"Connected by {addr}")
        while True:
            data = conn.recv(1024)
            if not data:
                break
            # Display received message in the GUI
            append_message(f"Client: {data.decode('utf-8')}")
    except socket.error as e:
        if "Bad file descriptor" not in str(e):
            append_message(f"Client connection error: {e}")
    finally:
        if conn:
            conn.close()
        conn = None
        append_message("Client disconnected.")

def start_server():
    """Initializes and starts the server in a separate thread."""
    global server_socket
    try:
        server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server_socket.bind((HOST, PORT))
        server_socket.listen()
        server_thread = threading.Thread(target=handle_client_connection, daemon=True)
        server_thread.start()
    except Exception as e:
        messagebox.showerror("Error", f"Could not start server: {e}")
        root.quit()

def on_closing():
    """Handles window closing event to properly shut down the server."""
    global server_socket
    if conn:
        conn.close()
    if server_socket:
        server_socket.close()
    root.destroy()

# Start the server when the GUI is ready
root.protocol("WM_DELETE_WINDOW", on_closing)
start_server()

# Start the GUI event loop
root.mainloop()
