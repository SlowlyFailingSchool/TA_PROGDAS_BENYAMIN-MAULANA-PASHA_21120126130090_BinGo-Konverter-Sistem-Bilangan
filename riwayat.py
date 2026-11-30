from stack import Stack


class Riwayat: #  Menyimpan riwayat konversi memakai Stack, undo selalu ngehapus yang terbaru.

    def __init__(self):
        self.__tumpukan = Stack()

    def tambah(self, teks, asal, tujuan, hasil):
        item = {"teks": teks, "asal": asal, "tujuan": tujuan, "hasil": hasil}
        self.__tumpukan.push(item)

    def undo(self):
        return self.__tumpukan.pop()

    def get_semua(self):
        # terbaru di atas
        return self.__tumpukan.get_semua()

    def is_kosong(self):
        return self.__tumpukan.is_kosong()
    
    def kosongkan(self):
        while not self.is_kosong():
            self.undo()