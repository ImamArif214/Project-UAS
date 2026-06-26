import sqlite3

# KONEKSI DBS
conn = sqlite3.connect("lab_asset.db")
cursor = conn.cursor()

# MEMBUAT TABEL USERS

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    password TEXT,
    role TEXT
)
""")


# MEMBUAT TABEL ASSETS

cursor.execute("""
CREATE TABLE IF NOT EXISTS assets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nama_barang TEXT,
    kategori TEXT,
    jumlah_total INTEGER,
    kondisi_baik INTEGER,
    kondisi_rusak INTEGER, 
    lokasi TEXT
)
""")


# USER DEFAULT

cursor.execute(
    "SELECT * FROM users WHERE username='admin'"
)

if cursor.fetchone() is None:
    cursor.execute("""
    INSERT INTO users(username,password,role)
    VALUES('admin','admin123','admin')
    """)

cursor.execute(
    "SELECT * FROM users WHERE username='asisten'"
)

if cursor.fetchone() is None:
    cursor.execute("""
    INSERT INTO users(username,password,role)
    VALUES('asisten','asisten123','asisten')
    """)

conn.commit()


# LOGIN

def login():

    print("\n===== LOGIN =====")

    username = input("Username : ")
    password = input("Password : ")

    cursor.execute(
        "SELECT * FROM users WHERE username=? AND password=?",
        (username, password)
    )

    user = cursor.fetchone()

    if user:
        print("Login Berhasil")
        return user

    else:
        print("Login Gagal")
        return None

# TAMBAH ASET

def tambah_aset():

    print("\n===== TAMBAH ASET =====")

    nama = input("Nama Barang : ")
    kategori = input("Kategori : ")
    total = int(input("Jumlah Total : "))
    baik = int(input("Kondisi Baik : "))
    rusak = int(input("Kondisi Rusak : "))
    lokasi = input("Lokasi : ")

    cursor.execute("""
    INSERT INTO assets
    (nama_barang,kategori,jumlah_total,
    kondisi_baik,kondisi_rusak,lokasi)
    VALUES (?,?,?,?,?,?)
    """,
    (nama, kategori, total, baik, rusak, lokasi))

    conn.commit()

    print("Data berhasil ditambahkan")

# TAMPILKAN DATA

def tampil_aset():

    cursor.execute("SELECT * FROM assets")

    data = cursor.fetchall()

    print("\n===== DATA ASET =====")

    if len(data) == 0:
        print("Belum ada data aset")
        return

    print("-" * 90)
    print("ID | Nama Barang | Kategori | Total | Baik | Rusak | Lokasi")
    print("-" * 90)

    for d in data:
        print(
            d[0], "|",
            d[1], "|",
            d[2], "|",
            d[3], "|",
            d[4], "|",
            d[5], "|",
            d[6]
        )

# UPDATE ASET

def update_aset():

    tampil_aset()

    id_aset = int(input("\nID Aset : "))

    cursor.execute(
        "SELECT * FROM assets WHERE id=?",
        (id_aset,)
    )

    cek = cursor.fetchone()

    if cek is None:
        print("ID tidak ditemukan")
        return

    total = int(input("Jumlah Total Baru : "))
    baik = int(input("Kondisi Baik Baru : "))
    rusak = int(input("Kondisi Rusak Baru : "))
    lokasi = input("Lokasi Baru : ")

    cursor.execute("""
    UPDATE assets
    SET jumlah_total=?,
        kondisi_baik=?,
        kondisi_rusak=?,
        lokasi=?
    WHERE id=?
    """,
    (total, baik, rusak, lokasi, id_aset))

    conn.commit()

    print("Data berhasil diupdate")

# HAPUS ASET

def hapus_aset():

    tampil_aset()

    id_aset = int(input("\nID yang akan dihapus : "))

    cursor.execute(
        "SELECT * FROM assets WHERE id=?",
        (id_aset,)
    )

    cek = cursor.fetchone()

    if cek is None:
        print("ID tidak ditemukan")
        return

    konfirmasi = input("Yakin hapus? (Y/T) : ")

    if konfirmasi.upper() == "Y":

        cursor.execute(
            "DELETE FROM assets WHERE id=?",
            (id_aset,)
        )

        conn.commit()

        print("Data berhasil dihapus")

    else:
        print("Penghapusan dibatalkan")

# CARI ASET

def cari_aset():

    print("\n===== CARI ASET =====")
    print("1. Cari Nama Barang")
    print("2. Cari Lokasi")

    pilihan = input("Pilih : ")

    if pilihan == "1":

        nama = input("Masukkan Nama Barang : ")

        cursor.execute("""
        SELECT * FROM assets
        WHERE nama_barang LIKE ?
        """,
        ('%' + nama + '%',))

    elif pilihan == "2":

        lokasi = input("Masukkan Lokasi : ")

        cursor.execute("""
        SELECT * FROM assets
        WHERE lokasi LIKE ?
        """,
        ('%' + lokasi + '%',))

    else:
        print("Pilihan tidak tersedia")
        return

    hasil = cursor.fetchall()

    if len(hasil) == 0:
        print("Data tidak ditemukan")
        return

    print("\n===== HASIL PENCARIAN =====")

    for h in hasil:
        print(h)

# LAPORAN INVENTARIS

def laporan():

    cursor.execute("""
    SELECT
    SUM(jumlah_total),
    SUM(kondisi_baik),
    SUM(kondisi_rusak)
    FROM assets
    """)

    data = cursor.fetchone()

    total = data[0] if data[0] else 0
    baik = data[1] if data[1] else 0
    rusak = data[2] if data[2] else 0

    if total > 0:
        persen = (rusak / total) * 100
    else:
        persen = 0

    print("\n===== LAPORAN INVENTARIS =====")
    print("Jumlah Seluruh Barang :", total, "unit")
    print("Aset Baik :", baik, "unit")
    print("Aset Rusak :", rusak, "unit")
    print("Persentase Kerusakan :", round(persen, 2), "%")

# MENU ADMIN

def menu_admin():

    while True:

        print("\n===== MENU ADMIN =====")
        print("1. Tambah Data Aset")
        print("2. Tampilkan Data Aset")
        print("3. Update Data Aset")
        print("4. Hapus Data Aset")
        print("5. Cari Data Aset")
        print("6. Laporan Inventaris")
        print("7. Logout")

        pilih = input("Pilih Menu : ")

        if pilih == "1":
            tambah_aset()

        elif pilih == "2":
            tampil_aset()

        elif pilih == "3":
            update_aset()

        elif pilih == "4":
            hapus_aset()

        elif pilih == "5":
            cari_aset()

        elif pilih == "6":
            laporan()

        elif pilih == "7":
            print("Logout...")
            break

        else:
            print("Menu tidak tersedia")

# MENU ASISTEN

def menu_asisten():

    while True:

        print("\n===== MENU ASISTEN LAB =====")
        print("1. Tampilkan Data Aset")
        print("2. Update Data Aset")
        print("3. Cari Data Aset")
        print("4. Logout")

        pilih = input("Pilih Menu : ")

        if pilih == "1":
            tampil_aset()

        elif pilih == "2":
            update_aset()

        elif pilih == "3":
            cari_aset()

        elif pilih == "4":
            print("Logout...")
            break

        else:
            print("Menu tidak tersedia")

# PROGRAM UTAMA

user = login()

if user:

    role = user[3]

    if role == "admin":
        menu_admin()

    elif role == "asisten":
        menu_asisten()

    else:
        print("Role tidak dikenali")

conn.close()