class Stack: # Tumpukan sederhana, yang masuk terakhir keluar pertama

    def __init__(self):
        # list dibuat privat (encapsulation), diakses lewat method saja
        self.__data = []

    def push(self, x):
        self.__data.append(x)

    def pop(self):
        if self.is_kosong():
            return None
        return self.__data.pop()

    def peek(self):
        if self.is_kosong():
            return None
        return self.__data[-1]

    def is_kosong(self):
        return len(self.__data) == 0

    def get_semua(self):
        # mengembalikan salinan, urutan dari puncak ke dasar
        return list(reversed(self.__data))