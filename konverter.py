from stack import Stack


class Konverter: # Tumpukan sederhana, yang masuk terakhir keluar pertama

    SEMUA_DIGIT = "0123456789ABCDEF"

    def __init__(self, basis, digit_valid):
        self.__basis = basis
        self.__digit_valid = digit_valid

    # getter
    def get_basis(self):
        return self.__basis

    def get_digit_valid(self):
        return self.__digit_valid

    def get_nama(self):
        return "Basis " + str(self.__basis)

    def lebar_karakter(self):
        """Jumlah digit untuk menulis satu karakter (kode 255) di basis ini.
        Biner 8, Oktal 3, Desimal 3, Heksadesimal 2."""
        return len(self.dari_desimal(255)[0])

    def validasi(self, teks):
        teks = teks.strip().upper()
        if teks == "":
            return False
        for huruf in teks:
            if huruf not in self.__digit_valid:
                return False
        return True

    def ke_desimal(self, teks):
        """Mengembalikan (nilai desimal, daftar langkah perkalian per digit)."""
        teks = teks.strip().upper()
        basis = self.__basis
        panjang = len(teks)
        langkah = []
        hasil_per_digit = []
        total = 0

        for i in range(panjang):
            digit = teks[i]
            nilai = Konverter.SEMUA_DIGIT.index(digit)
            pangkat = panjang - 1 - i
            hasil = nilai * (basis ** pangkat)
            langkah.append(
                f"{digit} x {basis}^{pangkat} = {nilai} x {basis ** pangkat} = {hasil}"
            )
            hasil_per_digit.append(str(hasil))
            total += hasil

        langkah.append("Jumlah = " + " + ".join(hasil_per_digit) + " = " + str(total))
        return total, langkah

    def dari_desimal(self, n):
        """Mengembalikan (hasil di basis ini, daftar langkah pembagian)."""
        basis = self.__basis
        langkah = []

        if n == 0:
            langkah.append(f"0 \u00f7 {basis} = 0 sisa 0")
            return "0", langkah

        tumpukan = Stack()
        while n > 0:
            sisa = n % basis
            digit = Konverter.SEMUA_DIGIT[sisa]
            tumpukan.push(digit)  # sisa masuk stack
            keterangan = f" ({digit})" if sisa >= 10 else ""
            langkah.append(f"{n} \u00f7 {basis} = {n // basis} sisa {sisa}{keterangan}")
            n = n // basis

        langkah.append("Sisa dibaca dari bawah ke atas")

        hasil = ""
        while not tumpukan.is_kosong():
            hasil += tumpukan.pop()  # keluar terbalik, urutan jadi benar
        return hasil, langkah


class Biner(Konverter):
    def __init__(self):
        super().__init__(2, "01")

    def get_nama(self):
        return "Biner"


class Oktal(Konverter):
    def __init__(self):
        super().__init__(8, "01234567")

    def get_nama(self):
        return "Oktal"


class Desimal(Konverter):
    def __init__(self):
        super().__init__(10, "0123456789")

    def get_nama(self):
        return "Desimal"


class Heksa(Konverter):
    def __init__(self):
        super().__init__(16, "0123456789ABCDEF")

    def get_nama(self):
        return "Heksadesimal"


class Teks(Konverter):
    """Konversi teks ke kode per karakter (ASCII) dan sebaliknya.
    Tiap karakter ditulis dengan jumlah digit tetap sesuai basis tujuan."""

    def __init__(self):
        super().__init__(256, "")

    def get_nama(self):
        return "Teks"

    def validasi(self, teks):
        # polymorphism, teks tidak di-upper dan spasi dianggap karakter biasa
        if teks == "":
            return False
        for huruf in teks:
            if ord(huruf) > 255:
                return False
        return True

    def ke_kode(self, teks, tujuan):
        """Teks ke kode di basis tujuan. Mengembalikan (hasil, daftar langkah)."""
        lebar = tujuan.lebar_karakter()
        potongan = []
        langkah = []
        for huruf in teks:
            kode = ord(huruf)
            hasil = tujuan.dari_desimal(kode)[0].zfill(lebar)
            nama_huruf = "spasi" if huruf == " " else huruf
            langkah.append(f"{nama_huruf} = ASCII {kode} = {hasil}")
            potongan.append(hasil)
        return " ".join(potongan), langkah

    def dari_kode(self, teks, asal):
        """Kode di basis asal ke teks. Mengembalikan (hasil, daftar langkah)."""
        lebar = asal.lebar_karakter()
        bersih = teks.replace(" ", "")
        if len(bersih) % lebar != 0:
            raise ValueError(
                f"Satu karakter di {asal.get_nama()} ditulis {lebar} digit, jumlah digit harus kelipatan {lebar}."
            )
        hasil = ""
        langkah = []
        for i in range(0, len(bersih), lebar):
            potongan = bersih[i:i + lebar]
            kode = asal.ke_desimal(potongan)[0]
            if kode > 255:
                raise ValueError(f"Kode {potongan} melebihi batas 255.")
            huruf = chr(kode)
            hasil += huruf
            langkah.append(f"{potongan} = ASCII {kode} = {huruf}")
        return hasil, langkah