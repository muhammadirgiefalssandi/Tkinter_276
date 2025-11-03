import tkinter as tk
from tkinter import ttk

def hasil_prediksi():
    hasil_label.config(text="Prodi Pilihan: Teknologi Informasi")

    root = tk.Tk()
root.title("Aplikasi Prediksi Prodi Pilihan")
root.geometry("400x600")
root.configure(bg="white")

judul = tk.Label(root, text="Aplikasi Prediksi Prodi Pilihan", 
                 font=("Arial", 14, "bold"), bg="white")
judul.pack(pady=10)

frame_input = tk.Frame(root, bg="white")
frame_input.pack(pady=10)

entries = []
for i in range(1, 11):
    label = tk.Label(frame_input, text=f"Nilai Mata Pelajaran {i}:", bg="white")
    label.grid(row=i, column=0, padx=5, pady=5, sticky="e")
    entry = tk.Entry(frame_input, width=10)
    entry.grid(row=i, column=1, padx=5, pady=5)
    entries.append(entry)

    tombol = ttk.Button(root, text="Hasil Prediksi", command=hasil_prediksi)
tombol.pack(pady=20)

hasil_label = tk.Label(root, text="", font=("Arial", 12, "italic"), bg="white", fg="blue")
hasil_label.pack(pady=10)

root.mainloop()