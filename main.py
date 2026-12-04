import tkinter as tk
import encrypt as e
import decrypt as d

def on_click():
    print("Test")

def encrypt():
    #will be moved to encrypt.py
    text_content = input.get("1.0", "end-1c")
    text_content = e.encrypt(text_content,1,1)
    output.config(text=text_content)
    return

def decrypt():
    text_content = input.get("1.0", "end-1c")
    text_content = d.decrypt(text_content,1,1)
    output.config(text=text_content)
    return

#Tkinter formatting
root = tk.Tk()
root.geometry("1000x600")
root.config(bg="light blue")
entry = tk.Entry(root)

title = tk.Label(root, text="Encryption", font=("Lucida Handwriting", 24),bg="light blue")
title.pack(anchor="center")

#input box
input_frame_border = tk.Frame(
    root,
    width=800,
    height=200,
    borderwidth=2,
    relief="groove",
    bg="cornflower blue"
)
input_frame_border.pack_propagate(False)
input_frame_border.pack(pady=30)
input_frame = tk.Frame(
    input_frame_border,
    width=800,
    height=200,
    bg="white",
    relief="groove",
    borderwidth=2
)
input_frame.pack_propagate(False)
input_frame.pack(pady=2)

input = tk.Text(input_frame, font=("Arial", 18), fg="gray", height=2, width=40, bd=0, bg="white")
    #input box placeholder
input.insert("1.0", "Type your placeholder here...")
input.pack(anchor="center", pady=20, padx=20)
input.bind("<FocusIn>", lambda e: [input.delete("1.0", tk.END), input.config(fg="black")] if input.get("1.0", "end-1c") == "Type your placeholder here..." else None)
input.bind("<FocusOut>", lambda e: [input.insert("1.0", "Type your placeholder here..."), input.config(fg="grey")] if not input.get("1.0", "end-1c").strip() else None)

#buttons
button_frame = tk.Frame(root)
button_frame.config(bg="light blue")
button_frame.pack(pady=10)

en_button = tk.Button(button_frame, text="Encrypt")
en_button.config(bg="cornflower blue", command=encrypt)
en_button.pack(side="left", padx=5)

de_button = tk.Button(button_frame, text="Decrypt")
de_button.config(bg="cornflower blue", command=decrypt)
de_button.pack(side="left", padx=5)

#output box
output_frame_border = tk.Frame(
    root,
    width=800,
    height=200,
    borderwidth=2,
    relief="groove",
    bg="cornflower blue"
)
output_frame_border.pack_propagate(False)
output_frame_border.pack(pady=30)
output_frame = tk.Frame(
    output_frame_border,
    width=800,
    height=200,
    borderwidth=2,
    relief="groove"
)
output_frame.pack_propagate(False)
output_frame.pack(pady=3)

output = tk.Label(output_frame, text="The quick brown fox jumps over the lazy dog.", font=("Arial", 18), fg="gray")
output.pack(anchor="center", pady=20, padx=20)

root.mainloop()
#Tkinter Formatting END

"""
words starts with a basic quote
by altering buttons underneath and pressing 'load', a new set or new quote will apear
keystrokes are compared to the letters on screen using a loop
loop i++ if keystroke == expected(i)
"""