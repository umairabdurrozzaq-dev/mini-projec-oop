# musyrif.py
from user import User
from prettytable import PrettyTable

class Musyrif(User):
    def approval_izin(self, data_list):
        if len(data_list) == 0:
            print("⚠️ Data masih kosong.")
            return

        table = PrettyTable()
        table.field_names = ["Index", "ID", "Nama", "Alasan", "Jam", "Tanggal", "Musyrif", "Status"]
        for i, d in enumerate(data_list):
            table.add_row([i, d["id"], d["nama"], d["alasan"], d["jam_keluar"], d["tanggal"], d["musyrif"], d["status"]])
        print(table)

        index = int(input("Masukkan index izin yang ingin diproses: "))
        if 0 <= index < len(data_list):
            if data_list[index]["status"] != "Menunggu":
                print("⚠️ Izin sudah diproses sebelumnya.")
                return
            keputusan = input("1. Setujui\n2. Tolak\nPilih: ")
            if keputusan == "1":
                data_list[index]["status"] = "Disetujui"
                print("✅ Izin disetujui!")
            elif keputusan == "2":
                data_list[index]["status"] = "Ditolak"
                print("❌ Izin ditolak!")
            else:
                print("❌ Pilihan tidak valid.")
        else:
            print("❌ Index tidak valid.")

