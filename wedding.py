import tkinter as tk
from ctypes import windll  # Optional: Makes the window sharp on Windows

# 1. Window Setup
root = tk.Tk()
root.title("Wedding Invitation")
root.geometry("450x550")
root.configure(bg="#FFF9F5") # Soft cream background

# Fix for blurry text on High-Resolution Windows screens
try:
    windll.shcore.SetProcessDpiAwareness(1)
except Exception:
    pass

# 2. Decorative Border (A Frame within the window)
# Using 'highlightbackground' to create the gold border effect
frame = tk.Frame(root, bg="#FFF9F5", highlightbackground="#D4AF37", 
                 highlightthickness=2, bd=0)
frame.place(relx=0.5, rely=0.5, anchor="center", width=400, height=500)

# 3. Content
# Note: Removed "tracking" as it's not a standard Tkinter font attribute
tk.Label(frame, text="SAVE THE DATE", font=("Helvetica", 10), 
         bg="#FFF9F5", fg="#888888").pack(pady=(40, 10))

tk.Label(frame, text="TRAPTI\n&\nAJAY", font=("Times New Roman", 35, "italic"), 
         bg="#FFF9F5", fg="#5A5A5A").pack(pady=20)

tk.Label(frame, text="ARE GETTING MARRIED", font=("Helvetica", 10), 
         bg="#FFF9F5", fg="#888888").pack()

# The Details
details = "SATURDAY, OCTOBER 24TH\nAT 4 O'CLOCK IN THE AFTERNOON\n\nTHE ROSE GARDEN\n123 BLOOM STREET"
tk.Label(frame, text=details, font=("Times New Roman", 12), 
         bg="#FFF9F5", fg="#5A5A5A", justify="center").pack(pady=30)

tk.Label(frame, text="RECEPTION TO FOLLOW", font=("Helvetica", 9, "italic"), 
         bg="#FFF9F5", fg="#D4AF37").pack(pady=10)

# Start the application
root.mainloop()