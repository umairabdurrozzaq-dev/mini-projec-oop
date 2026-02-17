
from santri import Santri
from musyrif import Musyrif
from prettytable import PrettyTable

data = []

# Input username awal
santri_name = input("Buat username Santri: ")
santri_password = input("Buat password Santri: ")

musyrif_name = input("Buat username Musyrif: ")

santri = Santri(santri_name, santri_password)
musyrif = Musyrif(musyrif_name)

while True:
    print("\n=== DATA PERIZINAN KELUAR ===")
    print("1. Ajukan Izin (Santri)")
    print("2. Approval Izin (Musyrif)")
    print("3. Tampilkan Data")
    print("4. Tambah User Baru")
    print("0. Keluar")

    pilihan = int(input("Pilih menu: "))

    
    # MENU 1 - LOGIN SANTRI
    
    if pilihan == 1:
        username = input("Username Santri: ")
        password = input("Password Santri: ")

        if santri.login(username, password):
            santri.tambah_data(data)
        else:
            print("❌ Username atau password salah.")

     # MENU 2 - LOGIN MUSYRIF
   
    elif pilihan == 2:
        username = input("Username Musyrif: ")

        if username == musyrif.username:
            musyrif.approval_izin(data)
        else:
            print("❌ Username tidak terdaftar.")

# MENU 3 - TAMPILKAN DATA

    elif pilihan == 3:
        if len(data) == 0:
            print("⚠️ Data masih kosong.")
        else:
            table = PrettyTable()
            table.field_names = ["Index", "ID", "Nama", "Alasan", "Jam", "Tanggal", "Musyrif", "Status"]

            for i, d in enumerate(data):
                table.add_row([
                    i,
                    d["id"],
                    d["nama"],
                    d["alasan"],
                    d["jam_keluar"],
                    d["tanggal"],
                    d["musyrif "],
                    d["status"]
                ])

            print(table)


    # MENU 4 - TAMBAH USER BARU
    elif pilihan == 4:
        username_baru = input("Masukkan username Santri baru: ")
        password_baru = input("Masukkan password Santri baru: ")
        username_musyrif_baru = input("Masukkan username Musyrif baru: ")

        santri = Santri(username_baru, password_baru)
        musyrif = Musyrif(username_musyrif_baru)

        print("✅ User baru berhasil dibuat!")

    # MENU 0 - KELUAR
    
    elif pilihan == 0:
        print("👋 Program selesai.")
        break

    else:
        print("❌ Menu tidak tersedia.")
