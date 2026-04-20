from collections import deque

# =========================================
# BAGIAN 2 — MANAJEMEN PESANAN (SESUAI FLOWCHART)
# =========================================

class SistemRestoran:
    def __init__(self):
        self.vip_queue = deque()
        self.normal_queue = deque()
        self.riwayat = []  # stack undo

    def tambah_pelanggan(self, nama, tipe):
        pelanggan = (nama, tipe)

        if tipe == "vip":
            self.vip_queue.append(pelanggan)
            print(f"{nama} (VIP) masuk ke antrian VIP")
        else:
            self.normal_queue.append(pelanggan)
            print(f"{nama} masuk ke antrian biasa")

        self.riwayat.append(pelanggan)  # push ke stack

    def batalkan_pesanan(self):
        if not self.riwayat:
            print("Tidak ada pesanan untuk dibatalkan")
            return

        terakhir = self.riwayat.pop()

        if terakhir in self.vip_queue:
            self.vip_queue.remove(terakhir)
            print(f"Pesanan {terakhir[0]} (VIP) dibatalkan")
        elif terakhir in self.normal_queue:
            self.normal_queue.remove(terakhir)
            print(f"Pesanan {terakhir[0]} (Normal) dibatalkan")
        else:
            print("Pesanan sudah diproses")

    def proses_dapur(self):
        if self.vip_queue:
            pelanggan = self.vip_queue.popleft()
            print(f"Memproses pesanan VIP: {pelanggan[0]}")
        elif self.normal_queue:
            pelanggan = self.normal_queue.popleft()
            print(f"Memproses pesanan biasa: {pelanggan[0]}")
        else:
            print("Tidak ada pesanan")

    def tampilkan_antrian(self):
        print("\n=== ANTRIAN VIP ===")
        if self.vip_queue:
            for i, (nama, _) in enumerate(self.vip_queue, 1):
                print(f"{i}. {nama}")
        else:
            print("Kosong")

        print("\n=== ANTRIAN BIASA ===")
        if self.normal_queue:
            for i, (nama, _) in enumerate(self.normal_queue, 1):
                print(f"{i}. {nama}")
        else:
            print("Kosong")


# =========================================
# MENU
# =========================================

def menu():
    sistem = SistemRestoran()

    while True:
        print("\n=== SISTEM RESTORAN ===")
        print("1. Tambah Pelanggan")
        print("2. Proses Pesanan")
        print("3. Batalkan Pesanan (Undo)")
        print("4. Lihat Antrian")
        print("0. Keluar")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            nama = input("Nama pelanggan: ")
            tipe = input("Tipe (normal/vip): ").lower()
            sistem.tambah_pelanggan(nama, tipe)

        elif pilihan == "2":
            sistem.proses_dapur()

        elif pilihan == "3":
            sistem.batalkan_pesanan()

        elif pilihan == "4":
            sistem.tampilkan_antrian()

        elif pilihan == "0":
            print("Program selesai")
            break

        else:
            print("Pilihan tidak valid")


# =========================================
# ENTRY POINT
# =========================================

menu()