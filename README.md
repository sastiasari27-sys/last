sistem-manajemen-perpustkaan-digital/
├── models/
│   ├── __init__.py         # Inisialisasi paket models
│   ├── admin.py            # Class Admin (validasi & autentikasi login admin)
│   ├── aksi.py             # Class Aksi (pencatatan log & snapshot untuk fitur undo)
│   ├── anggota.py          # Class Anggota (aturan peminjaman & denda per kategori)
│   ├── antrean_item.py     # Class AntreanItem (entri antrean peminjaman)
│   ├── buku.py             # Class Buku (data koleksi & pengelolaan stok)
│   ├── rak.py              # Class Rak (informasi identitas & lokasi rak)
│   └── transaksi.py        # Class Transaksi (peminjaman, pengembalian, perpanjangan, & denda)
├── structures/
│   ├── __init__.py         # Inisialisasi paket structures
│   ├── bst.py              # Implementasi Binary Search Tree (indeks judul & traversal)
│   ├── dynamic_array.py    # Implementasi DynamicArray (katalog buku dinamis)
│   ├── graph.py            # Implementasi GraphLokasiRak (adjacency list, BFS, DFS, Dijkstra)
│   ├── hash_table.py       # Implementasi HashTable (separate chaining & rehashing)
│   ├── linked_list.py      # Implementasi LinkedList (riwayat transaksi kronologis)
│   ├── queue.py            # Implementasi QueueAntrean (antrean FIFO)
│   └── stack.py            # Implementasi StackAksi (riwayat aksi LIFO / undo)
├── generator.py            # Generator data simulasi awal (5 rak, 100 buku, 100 anggota, transaksi, antrean)
├── main.py                 # Menu CLI interaktif dan titik masuk program
└── perpustakaan.py         # Pengendali utama logika bisnis & integrasi struktur data