class Karyawan:
    def __init__(self, nama, gaji_pokok):
        self.nama = nama
        self.gaji_pokok = gaji_pokok

    def info_gaji(self):
        return f"Nama: {self.nama}, Gaji Pokok: Rp{self.gaji_pokok:,}"