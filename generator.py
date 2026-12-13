# generator.py
from datetime import date, timedelta
from models.admin import Admin
from models.anggota import Anggota
from models.antrean_item import AntreanItem
from models.buku import Buku
from models.rak import Rak
from models.transaksi import Transaksi


def buat_data_rak():
    return [
        Rak("RAK-A1", "Rak Pemrograman & Algoritma", "Lantai 1 - Zona Barat"),
        Rak("RAK-A2", "Rak Basis Data & Jaringan", "Lantai 1 - Zona Barat"),
        Rak("RAK-B1", "Rak Matematika & Statistika", "Lantai 1 - Zona Tengah"),
        Rak("RAK-B2", "Rak Sains & Kecerdasan Buatan", "Lantai 1 - Zona Timur"),
        Rak("RAK-C1", "Rak Sastra, Sejarah & Umum", "Lantai 2 - Zona Utara"),
    ]
def buat_data_buku(jumlah_minimal=100):
    buku_awal = [
        Buku("BK-001", "Struktur Data dan Algoritma", "Rinaldi Munir", "Teknologi", 2022, "RAK-A1", 4, 3),
        Buku("BK-002", "Pengantar Basis Data", "Abdul Kadir", "Teknologi", 2021, "RAK-A2", 3, 2),
        Buku("BK-003", "Jaringan Komputer Modern", "Andrew S. Tanenbaum", "Teknologi", 2020, "RAK-A2", 2, 0),
        Buku("BK-004", "Aljabar Linear dan Matriks", "Anton Rorres", "Matematika", 2019, "RAK-B1", 3, 3),
        Buku("BK-005", "Statistika Dasar Terapan", "Walpole", "Matematika", 2021, "RAK-B1", 4, 2),
        Buku("BK-006", "Kecerdasan Buatan Modern", "Stuart Russell", "Teknologi", 2023, "RAK-B2", 2, 1),
        Buku("BK-007", "Kalkulus Multivariabel", "James Stewart", "Matematika", 2018, "RAK-B1", 3, 3),
        Buku("BK-008", "Sejarah Nusantara", "M.C. Ricklefs", "Sejarah", 2017, "RAK-C1", 2, 2),
        Buku("BK-009", "Pemrograman Berorientasi Objek", "Budi Raharjo", "Teknologi", 2022, "RAK-A1", 5, 4),
        Buku("BK-010", "Sastra Indonesia Kontemporer", "Seno Gumira Ajidarma", "Sastra", 2020, "RAK-C1", 2, 0),
    ]

    topik = [
        ("Algoritma & Pemrograman", "Teknologi", "RAK-A1"),
        ("Sistem Operasi & Jaringan", "Teknologi", "RAK-A2"),
        ("Metode Numerik & Peluang", "Matematika", "RAK-B1"),
        ("Machine Learning Terapan", "Teknologi", "RAK-B2"),
        ("Kajian Budaya & Sejarah", "Sejarah", "RAK-C1"),
    ]
    penulis_pool = [
        "Rinaldi Munir",
        "Abdul Kadir",
        "Budi Raharjo",
        "Anton Rorres",
        "M.C. Ricklefs",
    ]
    daftar = list(buku_awal)
    nomor = len(daftar) + 1
    while len(daftar) < jumlah_minimal:
        judul_dasar, kategori, rak_id = topik[(nomor - 1) % len(topik)]
        penulis = penulis_pool[(nomor - 1) % len(penulis_pool)]
        tahun = 2015 + (nomor % 10)
        stok_total = 2 + (nomor % 4)
        stok_tersedia = stok_total if nomor % 7 != 0 else 0
        daftar.append(
            Buku(
                f"BK-{nomor:03d}",
                f"{judul_dasar} Seri {nomor:03d}",
                penulis,
                kategori,
                tahun,
                rak_id,
                stok_total,
                stok_tersedia,
            )
        )
        nomor += 1

    return daftar
def buat_data_anggota(jumlah_minimal=100):
    anggota_awal = [
        Anggota("MHS-001", "Sastia Sari", "0812-7001-0001", 1),
        Anggota("MHS-002", "Habib Iskandar", "0812-7001-0002", 1),
        Anggota("MHS-003", "Gandawa Ripo", "0812-7001-0003", 0),
        Anggota("DSN-001", "Dr. Hendra Wijaya", "0812-7001-0004", 1),
        Anggota("GRU-001", "Dewi Kartika", "0812-7001-0005", 0),
        Anggota("SSW-001", "Rafi Pratama", "0812-7001-0006", 0),
        Anggota("PKJ-001", "Rina Amelia", "0812-7001-0007", 0),
        Anggota("UMM-001", "Budi Santoso", "0812-7001-0008", 1),
    ]
    nama_depan = [
        "Aulia",
        "Nabila",
        "Fauzan",
        "Raihan",
        "Salwa",
        "Melvin",
        "Atikah",
        "Surya",
        "Hairul",
        "Dian",
    ]
    nama_belakang = [
        "Pratama",
        "Putri",
        "Saputra",
        "Wulandari",
        "Hidayat",
        "Rahmawati",
    ]
    daftar = list(anggota_awal)

    # Hitung nomor terakhir tiap prefix dari anggota_awal agar tidak tabrakan
    counter_prefix = {}
    for agt in daftar:
        prefix, bagian_angka = agt.id_anggota.split("-", 1)
        angka = int(bagian_angka) if bagian_angka.isdigit() else 0
        if angka > counter_prefix.get(prefix, 0):
            counter_prefix[prefix] = angka

    urutan_prefix = ["MHS", "DSN", "GRU", "SSW", "PKJ", "UMM"]
    idx_data = len(daftar) + 1

    while len(daftar) < jumlah_minimal:
        prefix = urutan_prefix[(idx_data - 1) % len(urutan_prefix)]
        counter_prefix[prefix] = counter_prefix.get(prefix, 0) + 1
        nomor_id = counter_prefix[prefix]

        depan = nama_depan[(idx_data - 1) % len(nama_depan)]
        belakang = nama_belakang[(idx_data // len(nama_depan)) % len(nama_belakang)]
        pinjaman_aktif = 1 if idx_data % 5 == 0 else 0

        id_baru = f"{prefix}-{nomor_id:03d}"
        nama_baru = f"{depan} {belakang} {idx_data:03d}"

        daftar.append(
            Anggota(
                id_baru,
                nama_baru,
                f"0812-7100-{idx_data:04d}",
                pinjaman_aktif,
            )
        )
        idx_data += 1

    return daftar

    return daftar
def buat_data_transaksi(hari_acuan=None):
    acuan = hari_acuan or date.today()
    return [
        Transaksi(
            id_transaksi="TRX-001",
            id_anggota="MHS-001",
            id_buku="BK-001",
            tanggal_pinjam=(acuan - timedelta(days=10)).isoformat(),
            maks_hari_pinjam=7,
            tarif_denda_harian=500,
            status="Dipinjam",
        ),
        Transaksi(
            id_transaksi="TRX-002",
            id_anggota="MHS-002",
            id_buku="BK-002",
            tanggal_pinjam=(acuan - timedelta(days=4)).isoformat(),
            maks_hari_pinjam=7,
            tarif_denda_harian=500,
            status="Dipinjam",
        ),
        Transaksi(
            id_transaksi="TRX-003",
            id_anggota="DSN-001",
            id_buku="BK-006",
            tanggal_pinjam=(acuan - timedelta(days=5)).isoformat(),
            maks_hari_pinjam=14,
            tarif_denda_harian=2000,
            status="Dipinjam",
        ),
        Transaksi(
            id_transaksi="TRX-004",
            id_anggota="UMM-001",
            id_buku="BK-005",
            tanggal_pinjam=(acuan - timedelta(days=8)).isoformat(),
            maks_hari_pinjam=5,
            tarif_denda_harian=1000,
            status="Dipinjam",
        ),
        Transaksi(
            id_transaksi="TRX-005",
            id_anggota="MHS-003",
            id_buku="BK-004",
            tanggal_pinjam=(acuan - timedelta(days=12)).isoformat(),
            maks_hari_pinjam=7,
            tarif_denda_harian=500,
            tanggal_kembali=(acuan - timedelta(days=6)).isoformat(),
            status="Dikembalikan",
        ),
        Transaksi(
            id_transaksi="TRX-006",
            id_anggota="GRU-001",
            id_buku="BK-009",
            tanggal_pinjam=(acuan - timedelta(days=14)).isoformat(),
            maks_hari_pinjam=10,
            tarif_denda_harian=1000,
            tanggal_kembali=(acuan - timedelta(days=2)).isoformat(),
            status="Dikembalikan",
        ),
    ]
def buat_data_antrean():
    return [
        AntreanItem("ANT-001", "MHS-003", "BK-003"),
        AntreanItem("ANT-002", "SSW-001", "BK-003"),
        AntreanItem("ANT-003", "PKJ-001", "BK-010"),
    ]
def buat_data_admin():
    return [
        Admin("ADMSAS"),
        Admin("ADMHAN"),
        Admin("ADMDIK"),
    ]
def buat_rute_rak(graph):
    graph.tambah_edge("PINTU_MASUK", "RAK-A1", 5)
    graph.tambah_edge("RAK-A1", "RAK-A2", 4)
    graph.tambah_edge("RAK-A1", "RAK-B1", 6)
    graph.tambah_edge("RAK-A2", "RAK-B2", 7)
    graph.tambah_edge("RAK-B1", "RAK-B2", 5)
    graph.tambah_edge("RAK-B1", "RAK-C1", 8)
    graph.tambah_edge("RAK-B2", "RAK-C1", 6)
    return graph