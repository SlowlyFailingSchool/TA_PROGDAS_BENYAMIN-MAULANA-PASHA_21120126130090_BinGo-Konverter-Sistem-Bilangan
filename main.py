import tkinter as tk
from tkinter import ttk

from konverter import Biner, Oktal, Desimal, Heksa, Teks
from riwayat import Riwayat

# warna tema gelap sederhana
BG = "#1e1e2e"
PANEL = "#2a2a3d"
TEKS = "#e6e6f0"
AKSEN = "#4cc9f0"
ERROR = "#ff6b6b"

# warna kotak pilihan (dropdown Dari dan Ke), ganti di sini kalau mau warna lain
PILIHAN_BG = "#3a2f5b"
PILIHAN_TEKS = "#ffffff"
PILIHAN_AKSEN = "#f72585"


def singkat(teks, batas=12):
    """Memotong teks panjang untuk ditampilkan di daftar riwayat."""
    if len(teks) > batas:
        return teks[:batas] + "..."
    return teks


class AplikasiBinGo:
    def __init__(self, root):
        self.root = root
        self.root.title("BinGo - Konverter Sistem Bilangan")
        self.root.configure(bg=BG)
        self.root.resizable(False, False)

        # semua perhitungan ada di class Konverter, GUI hanya memanggil
        self.daftar_konverter = {
            "Biner": Biner(),
            "Oktal": Oktal(),
            "Desimal": Desimal(),
            "Heksadesimal": Heksa(),
            "Teks": Teks(),
        }
        self.riwayat = Riwayat()
        self.riwayat_tampil = False

        self.buat_widget()

    # ---------- tampilan ----------
    def buat_widget(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TCombobox", fieldbackground=PILIHAN_BG, background=PILIHAN_BG,
                        foreground=PILIHAN_TEKS, arrowcolor=PILIHAN_AKSEN,
                        bordercolor=PILIHAN_AKSEN, lightcolor=PILIHAN_BG,
                        darkcolor=PILIHAN_BG)
        style.map("TCombobox",
                  fieldbackground=[("readonly", PILIHAN_BG)],
                  foreground=[("readonly", PILIHAN_TEKS)],
                  selectbackground=[("readonly", PILIHAN_BG)],
                  selectforeground=[("readonly", PILIHAN_TEKS)])
        # daftar yang muncul saat dropdown dibuka
        self.root.option_add("*TCombobox*Listbox.background", PILIHAN_BG)
        self.root.option_add("*TCombobox*Listbox.foreground", PILIHAN_TEKS)
        self.root.option_add("*TCombobox*Listbox.selectBackground", PILIHAN_AKSEN)
        self.root.option_add("*TCombobox*Listbox.selectForeground", "#ffffff")
        style.configure("Aksen.TButton", background=AKSEN, foreground="#101018",
                        font=("Segoe UI", 10, "bold"), padding=6)
        style.map("Aksen.TButton", background=[("active", "#7fdcf5")])
        style.configure("Biasa.TButton", background=PANEL, foreground=TEKS,
                        padding=6)
        style.map("Biasa.TButton", background=[("active", "#3a3a55")])

        # frame kiri (utama) dan kanan (riwayat)
        self.frame_utama = tk.Frame(self.root, bg=BG, padx=16, pady=14)
        self.frame_utama.grid(row=0, column=0, sticky="n")

        self.frame_riwayat = tk.Frame(self.root, bg=PANEL, padx=12, pady=14)
        self.frame_riwayat.grid(row=0, column=1, sticky="ns")

        self.buat_bagian_utama()
        self.buat_bagian_riwayat()
        self.frame_riwayat.grid_remove()  # awalnya tertutup

    def buat_bagian_utama(self):
        f = self.frame_utama

        # judul dan tombol riwayat
        atas = tk.Frame(f, bg=BG)
        atas.grid(row=0, column=0, columnspan=2, sticky="ew")
        judul = tk.Frame(atas, bg=BG)
        judul.pack(side="left")
        tk.Label(judul, text="BinGo", font=("Segoe UI", 18, "bold"),
                 bg=BG, fg=AKSEN).pack(anchor="w")
        tk.Label(judul, text="Konversi bilangan dan teks, lengkap dengan langkahnya",
                 font=("Segoe UI", 9), bg=BG, fg="#9a9ab5").pack(anchor="w")
        self.tombol_riwayat = ttk.Button(atas, text="Riwayat >>",
                                         style="Biasa.TButton",
                                         command=self.toggle_riwayat)
        self.tombol_riwayat.pack(side="right")

        nama_basis = list(self.daftar_konverter.keys())

        tk.Label(f, text="Input", bg=BG, fg=TEKS).grid(row=1, column=0, sticky="w", pady=(10, 2))
        self.entry_bilangan = tk.Entry(f, width=40, bg=PANEL, fg=TEKS,
                                       insertbackground=TEKS, relief="flat",
                                       font=("Courier New", 12))
        self.entry_bilangan.grid(row=1, column=1, sticky="w", pady=(10, 2))
        self.entry_bilangan.bind("<Return>", lambda e: self.konversi_klik())

        tk.Label(f, text="Dari", bg=BG, fg=TEKS).grid(row=2, column=0, sticky="w", pady=2)
        self.combo_asal = ttk.Combobox(f, values=nama_basis, state="readonly", width=37)
        self.combo_asal.set("Desimal")
        self.combo_asal.grid(row=2, column=1, sticky="w", pady=2)

        tk.Label(f, text="Ke", bg=BG, fg=TEKS).grid(row=3, column=0, sticky="w", pady=2)
        self.combo_tujuan = ttk.Combobox(f, values=nama_basis, state="readonly", width=37)
        self.combo_tujuan.set("Biner")
        self.combo_tujuan.grid(row=3, column=1, sticky="w", pady=2)

        # tombol
        baris_tombol = tk.Frame(f, bg=BG)
        baris_tombol.grid(row=4, column=0, columnspan=2, sticky="w", pady=10)
        ttk.Button(baris_tombol, text="Konversi", style="Aksen.TButton",
                   command=self.konversi_klik).pack(side="left", padx=(0, 6))
        ttk.Button(baris_tombol, text="Undo", style="Biasa.TButton",
                   command=self.undo_klik).pack(side="left", padx=6)
        ttk.Button(baris_tombol, text="Bersihkan", style="Biasa.TButton",
                   command=self.bersihkan).pack(side="left", padx=6)

        # pesan error
        self.label_error = tk.Label(f, text="", bg=BG, fg=ERROR, anchor="w",
                                    justify="left", wraplength=480)
        self.label_error.grid(row=5, column=0, columnspan=2, sticky="w")

        # hasil, memakai Text supaya hasil panjang turun ke baris berikutnya
        tk.Label(f, text="Hasil", bg=BG, fg=TEKS).grid(row=6, column=0, sticky="nw", pady=2)
        self.teks_hasil = tk.Text(f, width=40, height=3, bg=PANEL, fg=AKSEN,
                                  relief="flat", wrap="char", padx=6, pady=4,
                                  font=("Courier New", 12, "bold"), state="disabled")
        self.teks_hasil.grid(row=6, column=1, sticky="w", pady=2)
        self.tampilkan_hasil("-")

        # langkah, dengan scrollbar
        tk.Label(f, text="Langkah", bg=BG, fg=TEKS).grid(row=7, column=0, sticky="nw", pady=(8, 2))
        kotak_langkah = tk.Frame(f, bg=BG)
        kotak_langkah.grid(row=7, column=1, sticky="w", pady=(8, 2))
        self.teks_langkah = tk.Text(kotak_langkah, width=50, height=14, bg=PANEL,
                                    fg=TEKS, relief="flat", font=("Courier New", 10),
                                    state="disabled", padx=6, pady=6, wrap="word")
        scroll = ttk.Scrollbar(kotak_langkah, orient="vertical",
                               command=self.teks_langkah.yview)
        self.teks_langkah.config(yscrollcommand=scroll.set)
        self.teks_langkah.pack(side="left")
        scroll.pack(side="right", fill="y")

    def buat_bagian_riwayat(self):
        f = self.frame_riwayat
        tk.Label(f, text="Riwayat", font=("Segoe UI", 12, "bold"),
                 bg=PANEL, fg=AKSEN).pack(anchor="w")
        tk.Label(f, text="Klik item untuk mengisi input", bg=PANEL,
                 fg="#9a9ab5", font=("Segoe UI", 8)).pack(anchor="w", pady=(0, 6))
        self.list_riwayat = tk.Listbox(f, width=34, height=18, bg=BG, fg=TEKS,
                                       relief="flat", activestyle="none",
                                       selectbackground=AKSEN,
                                       selectforeground="#101018",
                                       exportselection=False,
                                       font=("Courier New", 10))
        self.list_riwayat.pack(fill="both", expand=True)
        self.list_riwayat.bind("<<ListboxSelect>>", self.pilih_riwayat)

    # ---------- aksi ----------
    def toggle_riwayat(self):
        if self.riwayat_tampil:
            self.frame_riwayat.grid_remove()
            self.tombol_riwayat.config(text="Riwayat >>")
        else:
            self.frame_riwayat.grid()
            self.tombol_riwayat.config(text="Riwayat <<")
        self.riwayat_tampil = not self.riwayat_tampil

    def konversi_klik(self):
        nama_asal = self.combo_asal.get()
        nama_tujuan = self.combo_tujuan.get()
        asal = self.daftar_konverter[nama_asal]
        tujuan = self.daftar_konverter[nama_tujuan]

        mentah = self.entry_bilangan.get()
        if nama_asal == "Teks":
            teks = mentah  # huruf besar kecil dan spasi dipertahankan
        else:
            teks = mentah.replace(" ", "").upper()  # spasi dibuang

        if teks == "":
            self.tampilkan_error("Input belum diisi.")
            return
        if not asal.validasi(teks):
            if nama_asal == "Teks":
                self.tampilkan_error("Teks hanya boleh berisi karakter ASCII (kode 0 sampai 255).")
            else:
                self.tampilkan_error(
                    f"Input tidak valid untuk {nama_asal}. Digit yang boleh, {asal.get_digit_valid()}"
                )
            return

        try:
            if nama_asal == "Teks" and nama_tujuan == "Teks":
                hasil = teks
                langkah_semua = ["Basis asal dan tujuan sama, tidak ada konversi."]
            elif nama_asal == "Teks":
                hasil, langkah = asal.ke_kode(teks, tujuan)
                langkah_semua = [f"Teks ke {nama_tujuan}, per karakter"] + langkah
                langkah_semua += ["", f"Jadi, \"{teks}\" ({nama_asal}) = {hasil} ({nama_tujuan})"]
            elif nama_tujuan == "Teks":
                hasil, langkah = tujuan.dari_kode(teks, asal)
                langkah_semua = [f"{nama_asal} ke Teks, per karakter"] + langkah
                langkah_semua += ["", f"Jadi, {teks} ({nama_asal}) = \"{hasil}\" ({nama_tujuan})"]
            else:
                hasil, langkah_semua = self.konversi_angka(teks, asal, tujuan,
                                                           nama_asal, nama_tujuan)
        except ValueError as pesan:
            self.tampilkan_error(str(pesan))
            return

        self.tampilkan_error("")
        self.tampilkan_hasil(hasil)
        self.tampilkan_langkah(langkah_semua)

        self.riwayat.tambah(teks, nama_asal, nama_tujuan, hasil)
        self.perbarui_riwayat()

    def konversi_angka(self, teks, asal, tujuan, nama_asal, nama_tujuan):
        """Konversi bilangan biasa lewat desimal. Mengembalikan (hasil, langkah)."""
        langkah_semua = []

        # langkah 1, ubah ke desimal (dilewati kalau sudah desimal)
        nilai, langkah1 = asal.ke_desimal(teks)
        if asal.get_basis() != 10:
            langkah_semua.append(f"Langkah 1, {nama_asal} ke Desimal")
            langkah_semua.extend(langkah1)
            langkah_semua.append("")

        # langkah 2, ubah dari desimal ke tujuan (dilewati kalau tujuan desimal)
        hasil, langkah2 = tujuan.dari_desimal(nilai)
        if tujuan.get_basis() != 10:
            nomor = 2 if asal.get_basis() != 10 else 1
            langkah_semua.append(f"Langkah {nomor}, Desimal ke {nama_tujuan}")
            langkah_semua.extend(langkah2)
            langkah_semua.append("")

        if not langkah_semua:
            langkah_semua.append("Basis asal dan tujuan sama, tidak ada konversi.")
        else:
            langkah_semua.append(f"Jadi, {teks} ({nama_asal}) = {hasil} ({nama_tujuan})")
        return hasil, langkah_semua

    def tampilkan_hasil(self, teks):
        self.teks_hasil.config(state="normal")
        self.teks_hasil.delete("1.0", "end")
        self.teks_hasil.insert("1.0", teks)
        self.teks_hasil.config(state="disabled")

    def ambil_hasil(self):
        return self.teks_hasil.get("1.0", "end-1c")

    def tampilkan_langkah(self, daftar):
        self.teks_langkah.config(state="normal")
        self.teks_langkah.delete("1.0", "end")
        self.teks_langkah.insert("1.0", "\n".join(daftar))
        self.teks_langkah.config(state="disabled")

    def tampilkan_error(self, pesan):
        self.label_error.config(text=pesan)

    def perbarui_riwayat(self):
        self.list_riwayat.delete(0, "end")
        for item in self.riwayat.get_semua():
            baris = (f"{singkat(item['teks'])} ({item['asal'][:3]}) = "
                     f"{singkat(item['hasil'])} ({item['tujuan'][:3]})")
            self.list_riwayat.insert("end", baris)

    def pilih_riwayat(self, event):
        pilihan = self.list_riwayat.curselection()
        if not pilihan:
            return
        item = self.riwayat.get_semua()[pilihan[0]]
        self.entry_bilangan.delete(0, "end")
        self.entry_bilangan.insert(0, item["teks"])
        self.combo_asal.set(item["asal"])
        self.combo_tujuan.set(item["tujuan"])
        self.tampilkan_error("")

    def undo_klik(self):
        if self.riwayat.is_kosong():
            self.tampilkan_error("Riwayat kosong, tidak ada yang di-undo.")
            return
        self.riwayat.undo()
        self.tampilkan_error("")
        self.perbarui_riwayat()

    def bersihkan(self):
        self.entry_bilangan.delete(0, "end")
        self.tampilkan_hasil("-")
        self.tampilkan_langkah([])
        self.tampilkan_error("")


if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiBinGo(root)
    root.mainloop()