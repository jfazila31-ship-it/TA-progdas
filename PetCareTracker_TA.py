import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime, timedelta
from PIL import Image, ImageTk
from pathlib import Path


# ==========================================
# DATA DAN PENGATURAN
# ==========================================

PENYAKIT = {
    "CKD": 3,
    "Diabetes": 3,
    "Hyperthyroidism": 3,
    "HCM berat dengan gejala": 2,
    "FLUTD / penyumbatan urin": 6,
    "HCM stabil tanpa gejala": 6,
    "IBD": 6,
    "Kanker dalam masa remisi": 3,
    "FIV/FeLV tanpa gejala": 6,
    "Flu kucing kronis": 12,
    "Pascaoperasi besar": 0.5,
    "Kurap / kudis berat": 0.5,
    "Lainnya": 6,
    "Tidak Ada": None
}

GEJALA_DARURAT = [
    "Kesulitan bernapas",
    "Mengejan tetapi tidak bisa buang air kecil",
    "Muntah berat atau diare berdarah",
    "Kejang atau pupil mata tidak normal",
    "Mengalami trauma berat",
    "Suhu tubuh sangat rendah atau demam di atas 40°C"
]


# ==========================================
# CLASS KUCING 
# ==========================================

class Kucing:
    """Menyimpan data kucing dan menyediakan method untuk mengambilnya."""

    def __init__(self, nama, berat, usia, vaksin, penyakit, sakit,
                 gejala, dana, tanggal, belum_pernah):
        # Atribut objek diinisialisasi melalui constructor __init__()
        self.nama = nama
        self.berat = berat
        self.usia = usia
        self.vaksin = vaksin
        self.penyakit = penyakit
        self.sakit = sakit
        self.gejala = gejala
        self.dana = dana
        self.tanggal = tanggal
        self.belum_pernah = belum_pernah

    def ambil_data(self):
        """Mengembalikan seluruh data kucing dalam bentuk dictionary."""
        return {
            "nama": self.nama,
            "berat": self.berat,
            "usia": self.usia,
            "vaksin": self.vaksin,
            "penyakit": self.penyakit,
            "sakit": self.sakit,
            "gejala": self.gejala,
            "dana": self.dana,
            "tanggal": self.tanggal,
            "belum_pernah": self.belum_pernah
        }


# ==========================================
# PENGATURAN JENDELA
# ==========================================

root = tk.Tk()
root.title("Petcare Tracker")
root.geometry("1100x800")
root.minsize(900, 700)

BG = "#F5EFE6"
BROWN = "#80634D"
DARK = "#49382D"
WHITE = "#FFFFFF"

root.configure(bg=BG)

style = ttk.Style()
style.theme_use("clam")
style.configure(
    "TButton",
    font=("Arial", 10),
    padding=8
)
style.configure(
    "TLabel",
    background=BG,
    foreground=DARK,
    font=("Arial", 10)
)
style.configure(
    "TLabelframe",
    background=BG,
    foreground=DARK
)
style.configure(
    "TLabelframe.Label",
    background=BG,
    foreground=BROWN,
    font=("Arial", 11, "bold")
)
style.configure(
    "TCombobox",
    padding=5
)


# ==========================================
# FUNGSI MENGHAPUS HALAMAN
# ==========================================

def hapus_halaman():
    for widget in root.winfo_children():
        widget.destroy()


# ==========================================
# HALAMAN INPUT
# ==========================================

def halaman_input():

    hapus_halaman()

    # Frame utama langsung memenuhi jendela tanpa Canvas dan Scrollbar
    frame = tk.Frame(root, bg=BG, padx=24, pady=12)
    frame.pack(fill="both", expand=True)

    # Judul
    tk.Label(
        frame,
        text="Petcare Tracker",
        font=("Arial", 21, "bold"),
        bg=BG,
        fg=BROWN
    ).pack(anchor="w")

    tk.Label(
        frame,
        text="Saat ini hanya tersedia untuk hewan peliharaan kucing",
        font=("Arial", 9),
        bg=BG,
        fg=DARK
    ).pack(anchor="w", pady=(0, 8))

    konten = tk.Frame(frame, bg=BG)
    konten.pack(fill="x", expand=True)
    konten.grid_columnconfigure(0, weight=1, uniform="kolom")
    konten.grid_columnconfigure(1, weight=1, uniform="kolom")

    # Variabel input
    nama = tk.StringVar()
    berat = tk.StringVar()
    usia = tk.StringVar(value="Kitten")
    vaksin = tk.StringVar(value="Belum")
    sakit = tk.StringVar(value="Tidak")
    dana = tk.StringVar(value="Cukup")
    tanggal = tk.StringVar()

    # Fungsi membuat bagian input dalam dua kolom
    posisi_bagian = {
        "Data Kucing": (0, 0, 1, 1),
        "Riwayat Penyakit": (0, 1, 1, 1),
        "Kondisi Kucing Saat Ini": (1, 0, 1, 1),
        "Kondisi Dana": (1, 1, 1, 1),
        "Pemeriksaan Terakhir": (2, 0, 1, 2)
    }

    def bagian_input(judul):
        bagian = ttk.LabelFrame(
            konten, text=judul, padding=7
        )
        baris, kolom, rowspan, colspan = posisi_bagian[judul]
        bagian.grid(
            row=baris, column=kolom,
            rowspan=rowspan, columnspan=colspan,
            sticky="nsew", padx=5, pady=4
        )
        return bagian

    # Data kucing
    data = bagian_input("Data Kucing")

    ttk.Label(data, text="Nama kucing").pack(anchor="w")
    ttk.Entry(data, textvariable=nama).pack(
        fill="x", pady=(1, 4)
    )

    ttk.Label(data, text="Berat badan (kg)").pack(anchor="w")
    ttk.Entry(data, textvariable=berat).pack(
        fill="x", pady=(1, 4)
    )

    ttk.Label(data, text="Kategori usia").pack(anchor="w")

    ttk.Combobox(
        data,
        textvariable=usia,
        values=["Kitten", "Adult", "Senior"],
        state="readonly"
    ).pack(fill="x", pady=(1, 4))

    ttk.Label(data, text="Status vaksin").pack(anchor="w")

    for pilihan in ["Sudah", "Belum"]:
        ttk.Radiobutton(
            data,
            text=pilihan,
            variable=vaksin,
            value=pilihan
        ).pack(anchor="w")

    # Riwayat penyakit
    riwayat = bagian_input("Riwayat Penyakit")

    tk.Label(
        riwayat,
        text="Pilih satu atau lebih riwayat penyakit:",
        bg=BG,
        fg=DARK
    ).pack(anchor="w")

    list_penyakit = tk.Listbox(
        riwayat,
        selectmode="multiple",
        height=5,
        font=("Arial", 9),
        exportselection=False
    )

    for penyakit in PENYAKIT:
        list_penyakit.insert("end", penyakit)

    list_penyakit.pack(fill="x", pady=2)

    # Kondisi saat ini
    kondisi = bagian_input("Kondisi Kucing Saat Ini")

    ttk.Label(kondisi, text="Apakah kucing sedang sakit?").pack(
        anchor="w"
    )

    for pilihan in ["Ya", "Tidak"]:
        ttk.Radiobutton(
            kondisi,
            text=pilihan,
            variable=sakit,
            value=pilihan
        ).pack(anchor="w")

    tk.Label(
        kondisi,
        text="Pilih gejala berbahaya jika ada:",
        bg=BG,
        fg=DARK
    ).pack(anchor="w", pady=(4, 2))

    list_gejala = tk.Listbox(
        kondisi,
        selectmode="multiple",
        height=4,
        font=("Arial", 9),
        exportselection=False
    )

    for gejala in GEJALA_DARURAT:
        list_gejala.insert("end", gejala)

    list_gejala.pack(fill="x", pady=2)

    # Dana
    keuangan = bagian_input("Kondisi Dana")

    ttk.Label(
        keuangan,
        text="Apakah dana untuk pemeriksaan mencukupi?"
    ).pack(anchor="w")

    for pilihan in ["Cukup", "Belum cukup"]:
        ttk.Radiobutton(
            keuangan,
            text=pilihan,
            variable=dana,
            value=pilihan
        ).pack(anchor="w")

    # Tanggal pemeriksaan
    pemeriksaan = bagian_input("Pemeriksaan Terakhir")

    ttk.Label(
        pemeriksaan,
        text="Masukkan tanggal (format YYYY-MM-DD):"
    ).pack(anchor="w")

    ttk.Entry(
        pemeriksaan,
        textvariable=tanggal
    ).pack(fill="x", pady=2)

    belum_pernah = tk.BooleanVar(value=False)

    ttk.Checkbutton(
        pemeriksaan,
        text="Belum pernah melakukan pemeriksaan",
        variable=belum_pernah
    ).pack(anchor="w")

    # Tombol lanjut
    def proses_data():

        if not nama.get().strip():
            messagebox.showwarning(
                "Peringatan", "Nama kucing harus diisi."
            )
            return

        try:
            nilai_berat = float(berat.get())

            if nilai_berat <= 0:
                raise ValueError

        except ValueError:
            messagebox.showwarning(
                "Peringatan", "Masukkan berat badan yang valid."
            )
            return

        if not belum_pernah.get():
            try:
                tanggal_obj = datetime.strptime(
                    tanggal.get(), "%Y-%m-%d"
                ).date()

                if tanggal_obj > datetime.today().date():
                    raise ValueError

            except ValueError:
                messagebox.showwarning(
                    "Peringatan",
                    "Tanggal harus valid dengan format YYYY-MM-DD."
                )
                return
        else:
            tanggal_obj = None

        penyakit_dipilih = [
            list_penyakit.get(i)
            for i in list_penyakit.curselection()
        ]

        gejala_dipilih = [
            list_gejala.get(i)
            for i in list_gejala.curselection()
        ]

        if "Tidak Ada" in penyakit_dipilih:
            penyakit_dipilih = ["Tidak Ada"]

        # Membuat objek Kucing menggunakan constructor __init__()
        data_kucing = Kucing(
            nama=nama.get().strip(),
            berat=nilai_berat,
            usia=usia.get(),
            vaksin=vaksin.get(),
            penyakit=penyakit_dipilih,
            sakit=sakit.get(),
            gejala=gejala_dipilih,
            dana=dana.get(),
            tanggal=tanggal_obj,
            belum_pernah=belum_pernah.get()
        )

        halaman_hasil(data_kucing)

    tk.Button(
        frame,
        text="Lanjutkan",
        command=proses_data,
        bg=BROWN,
        fg=WHITE,
        activebackground=DARK,
        activeforeground=WHITE,
        font=("Arial", 11, "bold"),
        relief="flat",
        padx=20,
        pady=10
    ).pack(anchor="e", pady=8)


# ==========================================
# HALAMAN HASIL
# ==========================================

def halaman_hasil(kucing):

    # Mengambil data dari objek melalui method class Kucing
    data = kucing.ambil_data()

    hapus_halaman()

    frame = tk.Frame(root, bg=BG, padx=22, pady=3)
    frame.pack(fill="both", expand=True)

    tk.Label(
        frame,
        text="Hasil Pemeriksaan",
        font=("Arial", 20, "bold"),
        bg=BG,
        fg=BROWN
    ).pack(anchor="w")

    tk.Label(
        frame,
        text="Ringkasan data dan rekomendasi awal",
        bg=BG,
        fg=DARK
    ).pack(anchor="w", pady=(0, 6))

    # Informasi kucing
    info = (
        f"Nama: {data['nama']}\n"
        f"Berat: {data['berat']} kg\n"
        f"Usia: {data['usia']}\n"
        f"Status vaksin: {data['vaksin']}\n"
        f"Riwayat penyakit: "
        f"{', '.join(data['penyakit']) if data['penyakit'] else 'Belum diisi'}"
    )

    ttk.Label(
        frame,
        text=info,
        font=("Arial", 9),
        justify="left"
    ).pack(anchor="w", pady=3)

    # Menentukan kondisi darurat
    if data["gejala"]:
        status = "SEGERA BAWA KE DOKTER HEWAN"
        alasan = (
            "Terdapat gejala yang berpotensi darurat. "
            "Jangan menunda pemeriksaan untuk menunggu jadwal."
        )

    elif data["sakit"] == "Ya":
        status = "PERLU PEMERIKSAAN DOKTER HEWAN"
        alasan = (
            "Kucing sedang sakit. Hubungi dokter hewan "
            "untuk menentukan waktu pemeriksaan."
        )

    else:
        status = "PEMERIKSAAN BERKALA"
        alasan = (
            "Tidak ada gejala darurat yang dipilih. "
            "Jadwal berikutnya diperkirakan berdasarkan "
            "riwayat penyakit yang dimasukkan."
        )

    # Menghitung jadwal berdasarkan interval terpendek
    interval = []

    for penyakit in data["penyakit"]:
        nilai = PENYAKIT.get(penyakit)

        if nilai is not None:
            interval.append(nilai)

    if interval:
        interval_bulan = min(interval)
    else:
        interval_bulan = 6  # Nilai contoh untuk simulasi

    if data["tanggal"] is None:
        jadwal = "Belum dapat dihitung"
        alasan_tanggal = (
            "Kucing belum pernah diperiksa. "
            "Jadwalkan pemeriksaan awal dengan dokter hewan."
        )

    else:
        jumlah_hari = int(interval_bulan * 30)
        tanggal_hasil = data["tanggal"] + timedelta(
            days=jumlah_hari
        )

        jadwal = tanggal_hasil.strftime("%d-%m-%Y")
        alasan_tanggal = (
            f"Simulasi menggunakan interval sekitar "
            f"{interval_bulan:g} bulan sejak pemeriksaan terakhir."
        )

    # Catatan vaksin
    catatan_vaksin = ""

    if data["usia"] == "Kitten" and data["vaksin"] == "Belum":
        catatan_vaksin = (
            "Kucing kitten belum divaksin. Konsultasikan "
            "jadwal vaksinasi sesuai usia dan kondisi kucing "
            "kepada dokter hewan."
        )

    # Menampilkan hasil
    hasil = ttk.LabelFrame(
        frame, text="Hasil Rekomendasi", padding=7
    )
    hasil.pack(fill="x", pady=3)

    ttk.Label(
        hasil,
        text=status,
        font=("Arial", 10, "bold"),
        foreground="#A34D36"
    ).pack(anchor="w", pady=2)

    ttk.Label(
        hasil,
        text=alasan,
        wraplength=740,
        justify="left"
    ).pack(anchor="w", pady=2)

    ttk.Label(
        hasil,
        text=f"Estimasi pemeriksaan berikutnya: {jadwal}",
        font=("Arial", 11, "bold")
    ).pack(anchor="w", pady=2)

    ttk.Label(
        hasil,
        text=alasan_tanggal,
        wraplength=740,
        justify="left"
    ).pack(anchor="w", pady=2)

    if catatan_vaksin:
        ttk.Label(
            hasil,
            text=catatan_vaksin,
            wraplength=740,
            justify="left"
        ).pack(anchor="w", pady=2)

    # Catatan dana
    if data["dana"] == "Belum cukup":
        ttk.Label(
            hasil,
            text=(
                "Dana belum mencukupi. Cari bantuan atau "
                "klinik hewan yang terjangkau. Jika terdapat "
                "gejala darurat, tetap prioritaskan pertolongan "
                "dokter hewan."
            ),
            wraplength=740,
            foreground="#A34D36"
        ).pack(anchor="w", pady=3)

    # Ilustrasi gambar kucing sebagai pengganti rekomendasi makanan
    ilustrasi = ttk.LabelFrame(
        frame, text="Terima Kasih Sudah Merawat Kucingmu", padding=7
    )
    ilustrasi.pack(fill="x", pady=3)

    try:
        # Lokasi gambar mengikuti folder tempat file Python disimpan
        lokasi_gambar = Path(__file__).resolve().parent / "assets" / "cat.jpg"

        # Membuka dan menyesuaikan ukuran gambar
        gambar = Image.open(lokasi_gambar)
        gambar.thumbnail((210, 115), Image.Resampling.LANCZOS)
        gambar_tampil = ImageTk.PhotoImage(gambar)

        # Menampilkan gambar dan menjaga referensinya agar tidak hilang
        label_gambar = tk.Label(ilustrasi, image=gambar_tampil, bg=BG)
        label_gambar.image = gambar_tampil
        label_gambar.pack(pady=5)

        tk.Label(
            ilustrasi,
            text="Jangan lupa perhatikan kesehatan sahabat kecilmu!",
            font=("Arial", 8, "italic"),
            bg=BG,
            fg=BROWN
        ).pack(pady=1)

    except Exception as e:
        tk.Label(
            ilustrasi,
            text=(
                "Gambar belum dapat ditampilkan. Pastikan file "
                "assets/cat.jpg tersedia.\n"
                f"Detail: {e}"
            ),
            bg=BG,
            fg="#A34D36",
            justify="left"
        ).pack(anchor="w")

    # Tombol kembali dan keluar
    tombol = tk.Frame(frame, bg=BG)
    tombol.pack(fill="x", pady=(5, 0), side="bottom")

    tk.Button(
        tombol,
        text="Kembali",
        command=halaman_input,
        bg="#B9A48E",
        fg=WHITE,
        relief="flat",
        padx=15,
        pady=8
    ).pack(side="left")

    tk.Button(
        tombol,
        text="Keluar",
        command=root.destroy,
        bg=BROWN,
        fg=WHITE,
        relief="flat",
        padx=15,
        pady=8
    ).pack(side="right")


# ==========================================
# MENJALANKAN APLIKASI
# ==========================================

halaman_input()
root.mainloop()