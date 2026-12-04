inventaris = {
    "A001": {"nama": "Laptop", "harga": 15000000, "stok": 10},
    "A002": {"nama": "Mouse", "harga": 150000, "stok": 50},
    "A003": {"nama": "Keyboard", "harga": 300000, "stok": 30},
    "A004": {"nama": "Monitor", "harga": 2500000, "stok": 20},
}

def baca_teks(pesan):
    while True:
        nilai = input(pesan).strip()
        if nilai:
            return nilai
        else:
            print("[!] Input tidak boleh kosong.")

def baca_integer(pesan, minimum=0):
    while True:
        teks = input(pesan).strip()
        try:
            angka = int(teks)
        except ValueError:
            print("[!] Masukkan angka yang valid.")
            continue
        if angka < minimum:
            print(f"[!] Nilai minimum adalah {minimum}.")
            continue
        return angka