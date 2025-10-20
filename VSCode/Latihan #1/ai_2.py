import tkinter as tk  # Mengimpor library tkinter untuk membuat GUI

class Calculator(tk.Tk):  # Membuat kelas Calculator yang mewarisi dari Tk
    def __init__(self):  # Konstruktor kelas Calculator
        super().__init__()  # Memanggil konstruktor dari kelas induk Tk
        self.title("Kalkulator")  # Mengatur judul jendela aplikasi
        self.geometry("300x400")  # Mengatur ukuran jendela aplikasi
        self.resizable(False, False)  # Membuat jendela tidak bisa diubah ukurannya
        self.expression = ""  # Menyimpan ekspresi matematika yang dimasukkan
        self.create_widgets()  # Memanggil fungsi untuk membuat komponen GUI

    def create_widgets(self):  # Fungsi untuk membuat komponen GUI kalkulator
        # Membuat kotak teks untuk menampilkan ekspresi dan hasil
        self.display = tk.Entry(self, font=("Arial", 24), borderwidth=2, relief="ridge", justify="right")
        self.display.grid(row=0, column=0, columnspan=4, sticky="nsew", padx=10, pady=10)  # Menempatkan kotak teks di grid

        # Daftar tombol kalkulator beserta posisi baris dan kolomnya
        buttons = [
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
            ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
            ('0', 4, 0), ('.', 4, 1), ('C', 4, 2), ('+', 4, 3),
            ('=', 5, 0, 4)
        ]

        # Membuat dan menempatkan tombol-tombol kalkulator
        for btn in buttons:
            text = btn[0]  # Teks pada tombol
            row = btn[1]   # Posisi baris tombol
            col = btn[2]   # Posisi kolom tombol
            colspan = btn[3] if len(btn) > 3 else 1  # Jumlah kolom yang digabung (default 1)
            action = lambda x=text: self.on_button_click(x)  # Fungsi yang dipanggil saat tombol ditekan
            tk.Button(self, text=text, font=("Arial", 18), command=action, height=2, width=6)\
                .grid(row=row, column=col, columnspan=colspan, sticky="nsew", padx=2, pady=2)  # Menempatkan tombol di grid

        # Mengatur bobot baris agar tampilan proporsional
        for i in range(6):
            self.grid_rowconfigure(i, weight=1)
        # Mengatur bobot kolom agar tampilan proporsional
        for i in range(4):
            self.grid_columnconfigure(i, weight=1)

    def on_button_click(self, char):  # Fungsi yang menangani event klik tombol
        if char == 'C':  # Jika tombol 'C' ditekan, hapus ekspresi dan tampilan
            self.expression = ""
            self.display.delete(0, tk.END)
        elif char == '=':  # Jika tombol '=' ditekan, evaluasi ekspresi
            try:
                result = str(eval(self.expression))  # Evaluasi ekspresi matematika
                self.display.delete(0, tk.END)  # Hapus tampilan sebelumnya
                self.display.insert(tk.END, result)  # Tampilkan hasil
                self.expression = result  # Simpan hasil sebagai ekspresi baru
            except Exception:  # Jika terjadi error saat evaluasi
                self.display.delete(0, tk.END)  # Hapus tampilan
                self.display.insert(tk.END, "Error")  # Tampilkan pesan error
                self.expression = ""  # Reset ekspresi
        else:  # Jika tombol angka/operator ditekan, tambahkan ke ekspresi
            self.expression += str(char)
            self.display.delete(0, tk.END)  # Hapus tampilan sebelumnya
            self.display.insert(tk.END, self.expression)  # Tampilkan ekspresi terbaru

if __name__ == "__main__":  # Program utama
    app = Calculator()  # Membuat objek kalkulator
    app.mainloop()