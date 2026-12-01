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
# PENGATURAN JENDELA
# ==========================================

root = tk.Tk()
root.title("Petcare Tracker")
root.geometry("850x750")
root.minsize(650, 600)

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

    # Area utama yang dapat digulir
    canvas = tk.Canvas(root, bg=BG, highlightthickness=0)
    scrollbar = ttk.Scrollbar(
        root, orient="vertical", command=canvas.yview
    )

    frame = tk.Frame(canvas, bg=BG, padx=25, pady=20)

    frame.bind(
        "<Configure>",
        lambda e: canvas.configure(
            scrollregion=canvas.bbox("all")
        )
    )

    canvas.create_window(
        (0, 0), window=frame, anchor="nw", width=800
    )

    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    # Judul
    tk.Label(
        frame,
        text="Petcare Tracker",
        font=("Arial", 25, "bold"),
        bg=BG,
        fg=BROWN
    ).pack(anchor="w")

    tk.Label(
        frame,
        text="Saat ini hanya tersedia untuk hewan peliharaan kucing",
        font=("Arial", 10),
        bg=BG,
        fg=DARK
    ).pack(anchor="w", pady=(0, 20))

    # Variabel input
    nama = tk.StringVar()
    berat = tk.StringVar()
    usia = tk.StringVar(value="Kitten")
    vaksin = tk.StringVar(value="Belum")
    sakit = tk.StringVar(value="Tidak")
    dana = tk.StringVar(value="Cukup")
    tanggal = tk.StringVar()

    # Fungsi membuat bagian input
    def bagian_input(judul):
        bagian = ttk.LabelFrame(
            frame, text=judul, padding=12
        )
        bagian.pack(fill="x", pady=7)
        return bagian

    # Data kucing
    data = bagian_input("Data Kucing")

    ttk.Label(data, text="Nama kucing").pack(anchor="w")
    ttk.Entry(data, textvariable=nama).pack(
        fill="x", pady=(3, 10)
    )

    ttk.Label(data, text="Berat badan (kg)").pack(anchor="w")
    ttk.Entry(data, textvariable=berat).pack(
        fill="x", pady=(3, 10)
    )

    ttk.Label(data, text="Kategori usia").pack(anchor="w")

    ttk.Combobox(
        data,
        textvariable=usia,
        values=["Kitten", "Adult", "Senior"],
        state="readonly"
    ).pack(fill="x", pady=(3, 10))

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
        height=7,
        font=("Arial", 10),
        exportselection=False
    )

    for penyakit in PENYAKIT:
        list_penyakit.insert("end", penyakit)

    list_penyakit.pack(fill="x", pady=5)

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
    ).pack(anchor="w", pady=(10, 3))

    list_gejala = tk.Listbox(
        kondisi,
        selectmode="multiple",
        height=6,
        font=("Arial", 10),
        exportselection=False
    )

    for gejala in GEJALA_DARURAT:
        list_gejala.insert("end", gejala)

    list_gejala.pack(fill="x", pady=5)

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
    ).pack(fill="x", pady=5)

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

        data_kucing = {
            "nama": nama.get().strip(),
            "berat": nilai_berat,
            "usia": usia.get(),
            "vaksin": vaksin.get(),
            "penyakit": penyakit_dipilih,
            "sakit": sakit.get(),
            "gejala": gejala_dipilih,
            "dana": dana.get(),
            "tanggal": tanggal_obj,
            "belum_pernah": belum_pernah.get()
        }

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
    ).pack(anchor="e", pady=20)


# ==========================================
# HALAMAN HASIL
# ==========================================

def halaman_hasil(data):

    hapus_halaman()

    frame = tk.Frame(root, bg=BG, padx=30, pady=25)
    frame.pack(fill="both", expand=True)

    tk.Label(
        frame,
        text="Hasil Pemeriksaan",
        font=("Arial", 24, "bold"),
        bg=BG,
        fg=BROWN
    ).pack(anchor="w")

    tk.Label(
        frame,
        text="Ringkasan data dan rekomendasi awal",
        bg=BG,
        fg=DARK
    ).pack(anchor="w", pady=(0, 20))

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
        font=("Arial", 11),
        justify="left"
    ).pack(anchor="w", pady=10)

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
        frame, text="Hasil Rekomendasi", padding=15
    )
    hasil.pack(fill="x", pady=10)

    ttk.Label(
        hasil,
        text=status,
        font=("Arial", 13, "bold"),
        foreground="#A34D36"
    ).pack(anchor="w", pady=5)

    ttk.Label(
        hasil,
        text=alasan,
        wraplength=700,
        justify="left"
    ).pack(anchor="w", pady=5)

    ttk.Label(
        hasil,
        text=f"Estimasi pemeriksaan berikutnya: {jadwal}",
        font=("Arial", 11, "bold")
    ).pack(anchor="w", pady=5)

    ttk.Label(
        hasil,
        text=alasan_tanggal,
        wraplength=700,
        justify="left"
    ).pack(anchor="w", pady=5)

    if catatan_vaksin:
        ttk.Label(
            hasil,
            text=catatan_vaksin,
            wraplength=700,
            justify="left"
        ).pack(anchor="w", pady=5)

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
            wraplength=700,
            foreground="#A34D36"
        ).pack(anchor="w", pady=8)

    # Ilustrasi gambar kucing sebagai pengganti rekomendasi makanan
    ilustrasi = ttk.LabelFrame(
        frame, text="Terima Kasih Sudah Merawat Kucingmu", padding=15
    )
    ilustrasi.pack(fill="x", pady=10)

    try:
        # Lokasi gambar mengikuti folder tempat file Python disimpan
        lokasi_gambar = Path(__file__).resolve().parent / "assets" / "cat.jpg"

        # Membuka dan menyesuaikan ukuran gambar
        gambar = Image.open(lokasi_gambar)
        gambar.thumbnail((450, 280), Image.Resampling.LANCZOS)
        gambar_tampil = ImageTk.PhotoImage(gambar)

        # Menampilkan gambar dan menjaga referensinya agar tidak hilang
        label_gambar = tk.Label(ilustrasi, image=gambar_tampil, bg=BG)
        label_gambar.image = gambar_tampil
        label_gambar.pack(pady=5)

        tk.Label(
            ilustrasi,
            text="Jangan lupa perhatikan kesehatan sahabat kecilmu!",
            font=("Arial", 10, "italic"),
            bg=BG,
            fg=BROWN
        ).pack(pady=5)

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
    tombol.pack(fill="x", pady=20)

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