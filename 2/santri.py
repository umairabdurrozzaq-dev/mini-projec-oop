# santri.py
from user import User

class Santri(User):
    def __init__(self, username, password):
        super().__init__(username)
        self.password = password

    def login(self, username, password):
        return self.username == username and self.password == password

    def tambah_data(self, data_list):
        id_data = int(input("Masukkan ID: "))
        alasan = input("Apa alasanmu keluar: ")
        jam_keluar = input("Di jam berapa kamu keluar: ")
        tanggal = input("Dan di tanggal berapa: ")
        musyrif = input("Musyrif yang memberi izin: ")

        item = {
            "id": id_data,
            "nama": self.username,
            "alasan": alasan,
            "jam_keluar": jam_keluar,
            "tanggal": tanggal,
            "musyrif": musyrif,
            "status": "Menunggu"
        }

        data_list.append(item)
        print(f"✅ Izin berhasil diajukan oleh {self.username}!")
