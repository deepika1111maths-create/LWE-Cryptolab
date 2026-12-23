# -*- coding: utf-8 -*-
"""
Created on Wed Dec 23 12:36:42 2026

@author: Deepika
"""

# -*- coding: utf-8 -*-
"""
Created on Wed Dec 23 11:49:01 2026

@author: Deepika
"""


# =====================================================
# PROJECT: LWE BASED POST-QUANTUM CRYPTOGRAPHY
# Educational Demonstration using Python
# Author: Deepika
# =====================================================

import numpy as np
import tkinter as tk
from tkinter import messagebox, scrolledtext, simpledialog 
# -----------------------------------------------------
# DAY 1: MODULAR ARITHMETIC
# -----------------------------------------------------

def modular_arithmetic():
    q = 7
    numbers = [15, 23, 18, 25, 29, 35]

    result = "\nDAY 1 - MODULAR ARITHMETIC\n"
    for num in numbers:
        result += f"{num} mod {q} = {num % q}\n"

    result += f"\nAddition: {(5 + 6) % 7}"
    result += f"\nMultiplication: {(4 * 5) % 7}"
    result += f"\nSubtraction: {(4 - 9) % 7}"

    a = 3
    for i in range(1, q):
        if (a * i) % q == 1:
            result += f"\nModular inverse of 3 = {i}"
            break

    return result


# -----------------------------------------------------
# DAY 2: MATRICES AND VECTORS
# -----------------------------------------------------

def matrix_demo():
    A = np.array([[1, 2], [3, 4]])
    s = np.array([[2], [1]])

    result = "\nDAY 2 - MATRICES AND VECTORS\n"
    result += f"\nMatrix A:\n{A}"
    result += f"\nSecret vector s:\n{s}"
    result += f"\nMatrix multiplication A.s:\n{np.dot(A, s)}"
    result += f"\nTranspose of A:\n{A.T}"
    result += f"\nDeterminant of A: {np.linalg.det(A):.0f}"

    return result


# -----------------------------------------------------
# DAY 3: LWE MATHEMATICAL MODEL
# b = A.s + e (mod q)
# -----------------------------------------------------

def lwe_demo():
    A = np.array([[1, 2], [3, 4]])
    s = np.array([[2], [1]])
    e = np.array([[1], [2]])
    q = 7

    b = (np.dot(A, s) + e) % q

    result = "\nDAY 3 - LWE MODEL\n"
    result += "\nA:\n" + str(A)
    result += "\ns:\n" + str(s)
    result += "\ne:\n" + str(e)
    result += "\nb = A.s + e mod q:\n" + str(b)

    return result


# -----------------------------------------------------
# DAY 4: LWE KEY GENERATION DEMONSTRATION
# -----------------------------------------------------

def generate_keys():
    q = 7

    A = np.random.randint(0, q, size=(2, 2))
    s = np.random.randint(0, q, size=(2, 1))
    e = np.random.randint(-1, 2, size=(2, 1))

    b = (np.dot(A, s) + e) % q

    result = "\nDAY 4 - KEY GENERATION DEMONSTRATION\n"
    result += "\nPUBLIC KEY - A:\n" + str(A)
    result += "\nPUBLIC KEY - b:\n" + str(b)
    result += "\nSECRET KEY - s:\n" + str(s)
    result += "\n\nEducational example only."

    return result


# -----------------------------------------------------
# DAY 5: MESSAGE CONVERSION AND TOY ENCRYPTION
# -----------------------------------------------------

def toy_encrypt(message):
    numbers = [ord(char) for char in message]
    key = 3

    ciphertext = []
    for num in numbers:
        ciphertext.append((num + key) % 127)

    result = "\nDAY 5 - TOY ENCRYPTION\n"
    result += f"\nOriginal message: {message}"
    result += f"\nNumerical message: {numbers}"
    result += f"\nCiphertext: {ciphertext}"

    return result, ciphertext


# -----------------------------------------------------
# DAY 6: TOY DECRYPTION
# -----------------------------------------------------

def toy_decrypt(ciphertext):
    key = 3
    decrypted_numbers = []

    for num in ciphertext:
        decrypted_numbers.append((num - key) % 127)

    message = ""
    for num in decrypted_numbers:
        message += chr(num)

    result = "\nDAY 6 - TOY DECRYPTION\n"
    result += f"\nCiphertext: {ciphertext}"
    result += f"\nDecrypted numbers: {decrypted_numbers}"
    result += f"\nOriginal message: {message}"

    return result


# -----------------------------------------------------
# GUI: LWE CRYPTOLAB
# -----------------------------------------------------

def show_output(text):
    output_box.delete("1.0", tk.END)
    output_box.insert(tk.END, text)


def run_modular():
    show_output(modular_arithmetic())


def run_matrix():
    show_output(matrix_demo())


def run_lwe():
    show_output(lwe_demo())


def run_key_generation():
    show_output(generate_keys())


def run_encryption():
    message = message_entry.get()

    if not message:
        messagebox.showwarning("Input required", "Enter a message first.")
        return

    result, ciphertext = toy_encrypt(message)
    show_output(result)


def run_decryption():
    message = message_entry.get()

    if not message:
        messagebox.showwarning("Input required", "Enter the same message first.")
        return

    _, ciphertext = toy_encrypt(message)
    result = toy_decrypt(ciphertext)
    show_output(result)


# -----------------------------------------------------
# MAIN GUI WINDOW
# -----------------------------------------------------

root = tk.Tk()
root.title("LWE CryptoLab - Post Quantum Cryptography")
root.geometry("750x650")
root.configure(bg="#172033")
def show_about_lwe():
    messagebox.showinfo(
        "About LWE",
        "Learning With Errors (LWE)\n\n"
        "LWE is a mathematical problem used in "
        "post-quantum cryptography.\n\n"
        "Main Equation:\n"
        "b = A.s + e (mod q)\n\n"
        "A = Public Matrix\n"
        "s = Secret Vector\n"
        "e = Error Vector\n"
        "b = Public Vector\n"
        "q = Modulus\n\n"
        "Educational Demonstration Only."
    )
def show_project_info():
    messagebox.showinfo(
        "Project Information",
        "Project Title:\nLWE Based Post-Quantum Cryptography\n\n"
        "Aim:\nTo understand the Learning With Errors (LWE) problem.\n\n"
        "Objectives:\n"
        "1. Understand modular arithmetic.\n"
        "2. Learn matrices and vectors.\n"
        "3. Understand the LWE mathematical model.\n"
        "4. Demonstrate toy encryption and decryption.\n\n"
        "Methodology:\n"
        "Python, NumPy and Tkinter are used "
        "for an educational demonstration.\n\n"
        "Limitations:\n"
        "This is a toy educational project, "
        "not secure real-world encryption."
    )
def parameter_explorer():
    q = simpledialog.askinteger(
        "Parameter Explorer",
        "Enter modulus q (between 2 and 100):",
        minvalue=2,
        maxvalue=100
    )

    if q is None:
        return

    numbers = [15, 23, 18, 25, 29, 35]

    result = "PARAMETER EXPLORER\n\n"
    result += f"Selected modulus q = {q}\n\n"

    for num in numbers:
        result += f"{num} mod {q} = {num % q}\n"

    messagebox.showinfo("Parameter Explorer", result)
heading = tk.Label(
    root,
    text="LWE CRYPTOLAB",
    font=("Arial", 24, "bold"),
    bg="#172033",
    fg="white"
)
heading.pack(pady=15)

subtitle = tk.Label(
    root,                      
    text="Learning With Errors - Educational Demonstration",
    font=("Arial", 11),
    bg="#172033",
    fg="#9db5d8"
)
subtitle.pack(pady=5)

button_frame = tk.Frame(root, bg="#172033")
button_frame.pack(pady=15)
                                                                                                                         
buttons = [   
    ("Day 1: Modular Arithmetic", run_modular),
    ("Day 2: Matrices & Vectors", run_matrix),
    ("Day 3: LWE Model", run_lwe),    
    ("Day 4: Generate Keys", run_key_generation),
("About LWE", show_about_lwe),
("Project Information", show_project_info),("Parameter Explorer", parameter_explorer)
]
    
for i, (label, command) in enumerate(buttons):    

    tk.Button(
        button_frame,
        text=label,
        command=command,
        width=25,
        bg="#315b91",
        fg="white",
        font=("Arial", 10, "bold")
    ).grid(row=i // 2, column=i % 2, padx=8, pady=8)

message_label = tk.Label(
    root,
    text="Enter a message for the toy demonstration:",
    bg="#172033",
    fg="white",
    font=("Arial", 10)
)
message_label.pack(pady=5)

message_entry = tk.Entry(root, width=35, font=("Arial", 12))
message_entry.pack(pady=5)

tk.Button(
    root,
    text="Day 5: Toy Encryption",
    command=run_encryption,
    bg="#287b68",
    fg="white",
    width=25
).pack(pady=5)

tk.Button(
    root,
    text="Day 6: Toy Decryption",
    command=run_decryption,
    bg="#287b68",
    fg="white",
    width=25
).pack(pady=5)

output_box = scrolledtext.ScrolledText(
    root,
    width=78,
    height=17,
    font=("Consolas", 10),
    bg="#101827",
    fg="#d7e6ff"
)
output_box.pack(padx=15, pady=15)

root.mainloop()



