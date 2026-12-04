import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
import random
import math

# =====================================================
# RECIPEMATE - PASTEL CANVA EDITION
# =====================================================

FILE_RESEP = "recipes.json"

# PALET WARNA
CREAM = "#FFFDF8"
WHITE = "#FFFFFF"

BLUE = "#D6EAF8"
BLUE_MID = "#B5D8F0"
BLUE_DARK = "#6D9FC4"

PINK = "#F9D6E3"
PINK_DARK = "#C77999"

YELLOW = "#FFF0BD"
YELLOW_DARK = "#C49A42"

PURPLE = "#E9DDF5"
GREEN = "#DDEEDB"

TABLE_HEADER = "#B5D8F0"
TABLE_ROW = "#EAF4FB"
TABLE_ALT = "#F7FBFE"
BORDER = "#D3E1EA"

TEXT = "#465568"
MUTED = "#8793A1"

# FONT
FONT_LOGO = ("Comic Sans MS", 21, "bold")
FONT_TITLE = ("Comic Sans MS", 25, "bold")
FONT_SUBTITLE = ("Georgia", 14, "italic")
FONT_HEADING = ("Trebuchet MS", 12, "bold")
FONT_NORMAL = ("Trebuchet MS", 10)
FONT_BOLD = ("Trebuchet MS", 10, "bold")
FONT_SMALL = ("Trebuchet MS", 9)

SATUAN = [
    "gram", "kg", "ml", "liter",
    "sdt", "sdm", "buah", "butir",
    "siung", "lembar", "batang", "ikat",
    "bungkus", "porsi", "secukupnya"
]


# =====================================================
# CLASS RESEP
# =====================================================

class Resep:
    def __init__(self, nama, porsi, bahan, langkah):
        self.nama = nama
        self.porsi = porsi
        self.bahan = bahan
        self.langkah = langkah


# =====================================================
# CLASS PENYIMPANAN
# =====================================================

class PenyimpananResep:

    @staticmethod
    def muat():
        if not os.path.exists(FILE_RESEP):
            return []

        try:
            with open(FILE_RESEP, "r", encoding="utf-8") as file:
                data = json.load(file)

            return [
                Resep(
                    item["nama"],
                    item["porsi"],
                    item["bahan"],
                    item["langkah"]
                )
                for item in data
            ]

        except (json.JSONDecodeError, KeyError, TypeError):
            return []

    @staticmethod
    def simpan(daftar):
        data = []

        for resep in daftar:
            data.append({
                "nama": resep.nama,
                "porsi": resep.porsi,
                "bahan": resep.bahan,
                "langkah": resep.langkah
            })

        with open(FILE_RESEP, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)


# =====================================================
# CLASS DAFTAR RESEP
# =====================================================

class DaftarResep:

    def __init__(self):
        self.resep_bawaan = self.buat_resep_bawaan()
        self.resep_pengguna = PenyimpananResep.muat()

    def buat_resep_bawaan(self):
        return [
            Resep(
                "Nasi Goreng", 2,
                [
                    ["Nasi putih", 2, "porsi"],
                    ["Telur", 2, "butir"],
                    ["Bawang putih", 2, "siung"],
                    ["Kecap manis", 2, "sdm"]
                ],
                "1. Haluskan bawang putih.\n"
                "2. Tumis bawang hingga harum.\n"
                "3. Masukkan telur dan nasi.\n"
                "4. Tambahkan kecap, lalu aduk rata."
            ),

            Resep(
                "Mie Goreng", 2,
                [
                    ["Mie telur", 2, "bungkus"],
                    ["Telur", 1, "butir"],
                    ["Sawi", 2, "lembar"],
                    ["Kecap manis", 2, "sdm"]
                ],
                "1. Rebus mie hingga matang.\n"
                "2. Tumis bumbu dan telur.\n"
                "3. Masukkan mie dan sawi.\n"
                "4. Tambahkan kecap, lalu aduk rata."
            ),

            Resep(
                "Kwetiau Goreng", 2,
                [
                    ["Kwetiau", 250, "gram"],
                    ["Telur", 1, "butir"],
                    ["Bawang putih", 2, "siung"],
                    ["Kecap manis", 2, "sdm"]
                ],
                "1. Tumis bawang putih hingga harum.\n"
                "2. Masukkan telur dan orak-arik.\n"
                "3. Tambahkan kwetiau.\n"
                "4. Beri kecap dan aduk hingga matang."
            ),

            Resep(
                "Capcay", 2,
                [
                    ["Wortel", 1, "buah"],
                    ["Sawi", 3, "lembar"],
                    ["Kembang kol", 100, "gram"],
                    ["Bawang putih", 2, "siung"]
                ],
                "1. Cuci dan potong semua sayuran.\n"
                "2. Tumis bawang putih hingga harum.\n"
                "3. Masukkan sayuran.\n"
                "4. Tambahkan bumbu dan sedikit air."
            )
        ]

    def semua_resep(self):
        return self.resep_bawaan + self.resep_pengguna

    def tambah_resep(self, resep):
        self.resep_pengguna.append(resep)

        try:
            PenyimpananResep.simpan(self.resep_pengguna)
        except OSError:
            self.resep_pengguna.pop()
            raise


# =====================================================
# CLASS KALKULATOR PORSI
# =====================================================

class KalkulatorPorsi:

    @staticmethod
    def hitung(jumlah, porsi_awal, porsi_baru):
        return jumlah * porsi_baru / porsi_awal


# =====================================================
# CLASS APLIKASI UTAMA
# =====================================================

class RecipeMateApp:

    def __init__(self, root):
        self.root = root
        self.root.title("RecipeMate | Your Little Kitchen")
        self.root.geometry("1050x750")
        self.root.minsize(850, 650)
        self.root.configure(bg=CREAM)

        self.daftar = DaftarResep()
        self.resep_aktif = None
        self.baris_bahan = []
        self.animasi_token = 0

        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Pastel.TCombobox",
            fieldbackground=WHITE,
            background=BLUE_MID,
            foreground=TEXT,
            padding=7
        )

        self.halaman_beranda()

    # -------------------------------------------------
    # FUNGSI DASAR
    # -------------------------------------------------

    def bersihkan_halaman(self):
        self.animasi_token += 1

        for widget in self.root.winfo_children():
            widget.destroy()

    def buat_tombol(self, parent, teks, warna, perintah,
                    lebar=None, font=FONT_BOLD):

        return tk.Button(
            parent,
            text=teks,
            command=perintah,
            bg=warna,
            fg=TEXT,
            activebackground=WHITE,
            activeforeground=TEXT,
            font=font,
            relief="flat",
            bd=0,
            cursor="hand2",
            padx=16,
            pady=10,
            width=lebar
        )

    def buat_input(self, parent, width=None):
        return tk.Entry(
            parent,
            font=FONT_NORMAL,
            bg=WHITE,
            fg=TEXT,
            insertbackground=TEXT,
            relief="flat",
            highlightthickness=1,
            highlightbackground=BORDER,
            highlightcolor=BLUE_DARK,
            width=width
        )

    # AREA YANG BISA DI-SCROLL
    def buat_area_scroll(self):
        wadah = tk.Frame(self.root, bg=CREAM)
        wadah.pack(fill="both", expand=True)

        canvas = tk.Canvas(wadah, bg=CREAM, highlightthickness=0)
        scrollbar = ttk.Scrollbar(wadah, orient="vertical", command=canvas.yview)
        canvas.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        canvas.pack(side="left", fill="both", expand=True)

        isi = tk.Frame(canvas, bg=CREAM)
        jendela = canvas.create_window(0, 0, window=isi, anchor="nw")

        isi.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.bind("<Configure>", lambda e: canvas.itemconfigure(jendela, width=e.width))

        def scroll(event):
            if isi.winfo_height() <= canvas.winfo_height():
                return
            arah = -1 if event.num == 4 or event.delta > 0 else 1
            canvas.yview_scroll(arah * 2, "units")

        for tombol in ("<MouseWheel>", "<Button-4>", "<Button-5>"):
            self.root.bind_all(tombol, scroll)

        return isi

    def buat_header(self, judul):
        header = tk.Frame(self.root, bg=CREAM)
        header.pack(fill="x", padx=35, pady=(20, 5))

        tk.Label(
            header,
            text="RecipeMate ♡",
            font=FONT_LOGO,
            bg=CREAM,
            fg=BLUE_DARK
        ).pack(side="left")

        self.buat_tombol(
            header, "⌂ Home", YELLOW,
            self.halaman_beranda, 10
        ).pack(side="right")

        tk.Label(
            self.root,
            text=judul,
            font=FONT_TITLE,
            bg=CREAM,
            fg=TEXT
        ).pack(pady=(14, 4))

    def buat_label(self, parent, teks, font=FONT_NORMAL,
                   warna=TEXT, bg=CREAM):
        return tk.Label(
            parent,
            text=teks,
            font=font,
            fg=warna,
            bg=bg
        )

    # -------------------------------------------------
    # HALAMAN BERANDA
    # -------------------------------------------------

    def halaman_beranda(self):
        self.bersihkan_halaman()

        header = tk.Frame(self.root, bg=CREAM)
        header.pack(fill="x", padx=40, pady=22)

        tk.Label(
            header,
            text="RecipeMate ♡",
            font=FONT_LOGO,
            bg=CREAM,
            fg=BLUE_DARK
        ).pack(side="left")

        tk.Label(
            header,
            text="a little place for your recipes",
            font=FONT_SUBTITLE,
            bg=CREAM,
            fg=PINK_DARK
        ).pack(side="right", pady=8)

        area = tk.Frame(
            self.root,
            bg=BLUE,
            highlightbackground=BLUE_MID,
            highlightthickness=2
        )
        area.pack(fill="both", expand=True, padx=35, pady=10)

        canvas = tk.Canvas(
            area,
            bg=BLUE,
            highlightthickness=0
        )
        canvas.place(relwidth=1, relheight=1)

        dekorasi = [
            ("🍓", 0.10, 0.18, 21),
            ("🥐", 0.87, 0.20, 23),
            ("🍋", 0.15, 0.78, 20),
            ("🥑", 0.87, 0.78, 21),
            ("🍒", 0.72, 0.12, 17),
            ("🧁", 0.30, 0.88, 18),
            ("🥕", 0.94, 0.48, 19),
            ("✦", 0.22, 0.35, 18),
            ("♡", 0.78, 0.62, 21)
        ]

        items = []

        for emoji, x, y, size in dekorasi:
            item = canvas.create_text(
                0, 0,
                text=emoji,
                font=("Segoe UI Emoji", size)
            )

            items.append({
                "id": item,
                "x": x,
                "y": y,
                "offset": random.uniform(-5, 5),
                "arah": random.choice([-1, 1])
            })

        self.animasi_token += 1
        token = self.animasi_token

        def gerakkan():
            if token != self.animasi_token:
                return

            width = canvas.winfo_width()
            height = canvas.winfo_height()

            for item in items:
                item["offset"] += 0.13 * item["arah"]

                if abs(item["offset"]) > 7:
                    item["arah"] *= -1

                canvas.coords(
                    item["id"],
                    width * item["x"],
                    height * item["y"] + item["offset"]
                )

            self.root.after(50, gerakkan)

        self.root.after(100, gerakkan)

        konten = tk.Frame(area, bg=BLUE)
        konten.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(
            konten,
            text="Hello, little chef!",
            font=("Comic Sans MS", 32, "bold"),
            bg=BLUE,
            fg=TEXT
        ).pack(pady=5)

        tk.Label(
            konten,
            text="Let's make something yummy today!",
            font=("Georgia", 15, "italic"),
            bg=BLUE,
            fg=BLUE_DARK
        ).pack(pady=5)

        tk.Label(
            konten,
            text="♡  collect your favorite recipes  ♡",
            font=FONT_NORMAL,
            bg=BLUE,
            fg=PINK_DARK
        ).pack(pady=(8, 28))

        tombol_area = tk.Frame(konten, bg=BLUE)
        tombol_area.pack()

        self.buat_tombol(
            tombol_area,
            "＋ Create Recipe",
            PINK,
            self.halaman_buat_resep,
            19
        ).pack(side="left", padx=8)

        self.buat_tombol(
            tombol_area,
            "♡ My Recipes",
            YELLOW,
            self.halaman_daftar_resep,
            19
        ).pack(side="left", padx=8)

        tk.Label(
            self.root,
            text="made with love & a little bit of sugar ♡",
            font=("Georgia", 10, "italic"),
            bg=CREAM,
            fg=PINK_DARK
        ).pack(pady=12)

    # -------------------------------------------------
    # HALAMAN CREATE RECIPE
    # -------------------------------------------------

    def halaman_buat_resep(self):
        self.bersihkan_halaman()
        self.buat_header("Create Your Recipe ♡")

        form = tk.Frame(self.buat_area_scroll(), bg=CREAM)
        form.pack(fill="both", expand=True, padx=55, pady=12)

        self.buat_label(
            form, "Recipe name",
            FONT_HEADING, BLUE_DARK
        ).pack(anchor="w")

        self.input_nama = self.buat_input(form)
        self.input_nama.pack(fill="x", ipady=8, pady=(5, 12))

        self.buat_label(
            form, "Original servings",
            FONT_HEADING, BLUE_DARK
        ).pack(anchor="w")

        self.input_porsi = self.buat_input(form)
        self.input_porsi.insert(0, "2")
        self.input_porsi.pack(fill="x", ipady=8, pady=(5, 15))

        tk.Label(
            form,
            text="Ingredients ♡",
            font=("Comic Sans MS", 16, "bold"),
            bg=CREAM,
            fg=PINK_DARK
        ).pack(anchor="w", pady=5)

        # TABEL BAHAN
        self.area_bahan = tk.Frame(
            form,
            bg=WHITE,
            highlightbackground=BORDER,
            highlightthickness=1
        )
        self.area_bahan.pack(fill="x")

        header = tk.Frame(self.area_bahan, bg=TABLE_HEADER)
        header.pack(fill="x")

        tk.Label(
            header, text="Ingredient name",
            font=FONT_BOLD, bg=TABLE_HEADER,
            fg=TEXT, width=35, anchor="w",
            padx=10, pady=9
        ).pack(side="left")

        tk.Label(
            header, text="Amount",
            font=FONT_BOLD, bg=TABLE_HEADER,
            fg=TEXT, width=12, pady=9
        ).pack(side="left")

        tk.Label(
            header, text="Unit",
            font=FONT_BOLD, bg=TABLE_HEADER,
            fg=TEXT, width=15, pady=9
        ).pack(side="left")

        self.daftar_baris_frame = tk.Frame(
            self.area_bahan,
            bg=WHITE
        )
        self.daftar_baris_frame.pack(fill="x")

        self.baris_bahan = []

        self.tambah_baris_bahan()
        self.tambah_baris_bahan()

        self.buat_tombol(
            form, "+ Add ingredient",
            YELLOW, self.tambah_baris_bahan, 19
        ).pack(anchor="w", pady=9)

        tk.Label(
            form,
            text="Cooking steps ♡",
            font=("Comic Sans MS", 16, "bold"),
            bg=CREAM,
            fg=PINK_DARK
        ).pack(anchor="w", pady=(8, 5))

        self.input_langkah = tk.Text(
            form,
            height=5,
            font=FONT_NORMAL,
            bg=WHITE,
            fg=TEXT,
            relief="flat",
            wrap="word",
            highlightthickness=1,
            highlightbackground=BORDER
        )
        self.input_langkah.pack(fill="x", pady=(0, 12))

        self.buat_tombol(
            form, "♡ Save Recipe",
            PINK, self.simpan_resep, 22
        ).pack(pady=5)

    def tambah_baris_bahan(self):
        jumlah_baris = len(self.baris_bahan)
        warna = TABLE_ROW if jumlah_baris % 2 == 0 else TABLE_ALT

        baris = tk.Frame(
            self.daftar_baris_frame,
            bg=warna,
            padx=7,
            pady=6
        )
        baris.pack(fill="x")

        nama = tk.Entry(
            baris,
            font=FONT_NORMAL,
            bg=WHITE,
            fg=TEXT,
            relief="flat",
            highlightthickness=1,
            highlightbackground=BORDER
        )
        nama.pack(side="left", fill="x", expand=True,
                  ipady=7, padx=3)

        jumlah = tk.Entry(
            baris,
            font=FONT_NORMAL,
            bg=WHITE,
            fg=TEXT,
            relief="flat",
            width=12,
            highlightthickness=1,
            highlightbackground=BORDER
        )
        jumlah.pack(side="left", ipady=7, padx=4)

        satuan = ttk.Combobox(
            baris,
            values=SATUAN,
            state="readonly",
            width=13,
            style="Pastel.TCombobox"
        )
        satuan.set("gram")
        satuan.pack(side="left", padx=4)

        self.baris_bahan.append((nama, jumlah, satuan))

    def simpan_resep(self):
        nama = self.input_nama.get().strip()

        try:
            porsi = int(self.input_porsi.get())

            if porsi <= 0:
                raise ValueError

        except ValueError:
            messagebox.showwarning(
                "Oops!", "Porsi harus berupa angka lebih dari 0."
            )
            return

        bahan = []

        for nama_bahan, jumlah, satuan in self.baris_bahan:
            nama_item = nama_bahan.get().strip()
            jumlah_item = jumlah.get().strip()

            if not nama_item and not jumlah_item:
                continue

            if not nama_item:
                messagebox.showwarning(
                    "Oops!", "Nama bahan belum diisi."
                )
                return

            if satuan.get() == "secukupnya":
                angka = 0
            else:
                try:
                    angka = float(jumlah_item)

                    if angka < 0:
                        raise ValueError

                except ValueError:
                    messagebox.showwarning(
                        "Oops!", "Jumlah bahan harus berupa angka."
                    )
                    return

            bahan.append([
                nama_item,
                angka,
                satuan.get()
            ])

        langkah = self.input_langkah.get("1.0", "end").strip()

        if not nama or not bahan or not langkah:
            messagebox.showwarning(
                "Oops!",
                "Lengkapi nama, bahan, dan langkah memasak dulu."
            )
            return

        resep = Resep(nama, porsi, bahan, langkah)

        try:
            self.daftar.tambah_resep(resep)

        except OSError:
            messagebox.showerror(
                "Error", "Resep gagal disimpan."
            )
            return

        messagebox.showinfo(
            "Yeay!",
            "Resep berhasil disimpan ke My Recipes ♡"
        )

        self.halaman_daftar_resep()

    # -------------------------------------------------
    # HALAMAN MY RECIPES
    # -------------------------------------------------

    def halaman_daftar_resep(self):
        self.bersihkan_halaman()
        self.buat_header("My Little Recipe Book ♡")

        tk.Label(
            self.root,
            text="Find your favorite dish!",
            font=FONT_SUBTITLE,
            bg=CREAM,
            fg=PINK_DARK
        ).pack(pady=5)

        search_area = tk.Frame(self.root, bg=CREAM)
        search_area.pack(pady=12)

        self.input_cari = self.buat_input(search_area, 38)
        self.input_cari.pack(side="left", ipady=9)

        self.input_cari.bind(
            "<KeyRelease>",
            lambda event: self.tampilkan_daftar()
        )

        self.area_daftar = tk.Frame(
            self.buat_area_scroll(),
            bg=CREAM
        )
        self.area_daftar.pack(
            fill="both",
            expand=True,
            padx=65,
            pady=10
        )

        self.tampilkan_daftar()

    def tampilkan_daftar(self):
        for widget in self.area_daftar.winfo_children():
            widget.destroy()

        kata_kunci = self.input_cari.get().strip().lower()

        semua = self.daftar.semua_resep()

        hasil = [
            resep for resep in semua
            if kata_kunci in resep.nama.lower()
        ]

        if not hasil:
            tk.Label(
                self.area_daftar,
                text="No recipe found ♡",
                font=FONT_SUBTITLE,
                bg=CREAM,
                fg=PINK_DARK
            ).pack(pady=35)
            return

        for i, resep in enumerate(hasil):
            warna = [BLUE, YELLOW, PINK, PURPLE][i % 4]

            kartu = tk.Frame(
                self.area_daftar,
                bg=warna,
                padx=16,
                pady=12,
                highlightthickness=1,
                highlightbackground=BORDER
            )
            kartu.pack(fill="x", pady=6)

            isi = tk.Frame(kartu, bg=warna)
            isi.pack(side="left", fill="x", expand=True)

            tk.Label(
                isi,
                text="♡  " + resep.nama,
                font=("Comic Sans MS", 14, "bold"),
                bg=warna,
                fg=TEXT
            ).pack(anchor="w")

            tk.Label(
                isi,
                text=f"Original servings: {resep.porsi}",
                font=FONT_SMALL,
                bg=warna,
                fg=TEXT
            ).pack(anchor="w", pady=3)

            self.buat_tombol(
                kartu,
                "Open →",
                WHITE,
                lambda r=resep: self.halaman_detail(r),
                10
            ).pack(side="right", padx=5)

    # -------------------------------------------------
    # HALAMAN DETAIL RESEP
    # -------------------------------------------------

    def halaman_detail(self, resep):
        self.bersihkan_halaman()
        self.resep_aktif = resep

        self.porsi_baru = tk.StringVar(
            value=str(resep.porsi)
        )

        self.buat_header(resep.nama)

        konten = tk.Frame(self.buat_area_scroll(), bg=CREAM)
        konten.pack(fill="both", expand=True, padx=65, pady=10)

        tk.Label(
            konten,
            text="How many servings do you need?",
            font=FONT_SUBTITLE,
            bg=CREAM,
            fg=PINK_DARK
        ).pack(pady=8)

        kontrol = tk.Frame(
            konten,
            bg=BLUE,
            padx=12,
            pady=10
        )
        kontrol.pack(pady=8)

        tk.Label(
            kontrol,
            text="Servings:",
            font=FONT_BOLD,
            bg=BLUE,
            fg=TEXT
        ).pack(side="left", padx=5)

        tk.Spinbox(
            kontrol,
            from_=1,
            to=100,
            width=7,
            textvariable=self.porsi_baru,
            font=FONT_NORMAL,
            relief="flat",
            command=self.tampilkan_detail
        ).pack(side="left", padx=5)

        self.buat_tombol(
            kontrol,
            "Calculate",
            YELLOW,
            self.tampilkan_detail,
            12
        ).pack(side="left", padx=5)

        tk.Label(
            konten,
            text="Ingredients ♡",
            font=("Comic Sans MS", 17, "bold"),
            bg=CREAM,
            fg=BLUE_DARK
        ).pack(anchor="w", pady=(15, 7))

        self.area_detail_bahan = tk.Frame(
            konten,
            bg=WHITE,
            highlightbackground=BORDER,
            highlightthickness=1
        )
        self.area_detail_bahan.pack(fill="x")

        header = tk.Frame(self.area_detail_bahan, bg=TABLE_HEADER)
        header.pack(fill="x")

        tk.Label(
            header, text="Ingredient", font=FONT_BOLD,
            bg=TABLE_HEADER, fg=TEXT, anchor="w", padx=12, pady=9
        ).pack(side="left", fill="x", expand=True)

        tk.Label(
            header, text="Amount", font=FONT_BOLD,
            bg=TABLE_HEADER, fg=TEXT, width=25, pady=9
        ).pack(side="right")

        tk.Label(
            konten,
            text="Cooking steps ♡",
            font=("Comic Sans MS", 17, "bold"),
            bg=CREAM,
            fg=PINK_DARK
        ).pack(anchor="w", pady=(18, 7))

        tk.Label(
            konten,
            text=resep.langkah,
            font=FONT_NORMAL,
            bg=YELLOW,
            fg=TEXT,
            justify="left",
            anchor="w",
            padx=16,
            pady=14,
            wraplength=800
        ).pack(fill="x")

        self.tampilkan_detail()

    def tampilkan_detail(self, event=None):
        for widget in self.area_detail_bahan.winfo_children()[1:]:
            widget.destroy()

        try:
            porsi = int(self.porsi_baru.get())

            if porsi <= 0:
                return

        except ValueError:
            return

        resep = self.resep_aktif

        for i, (nama, jumlah, satuan) in enumerate(resep.bahan):
            warna = TABLE_ROW if i % 2 == 0 else TABLE_ALT

            if satuan == "secukupnya":
                hasil = "secukupnya"
            else:
                hasil = KalkulatorPorsi.hitung(
                    jumlah,
                    resep.porsi,
                    porsi
                )

                if hasil.is_integer():
                    hasil = int(hasil)
                else:
                    hasil = round(hasil, 2)

                hasil = f"{hasil} {satuan}"

            baris = tk.Frame(
                self.area_detail_bahan,
                bg=warna
            )
            baris.pack(fill="x")

            tk.Label(
                baris,
                text=nama,
                font=FONT_NORMAL,
                bg=warna,
                fg=TEXT,
                anchor="w",
                padx=12,
                pady=8
            ).pack(side="left", fill="x", expand=True)

            tk.Label(
                baris,
                text=hasil,
                font=FONT_BOLD,
                bg=warna,
                fg=TEXT,
                width=25,
                pady=8
            ).pack(side="right")


# =====================================================
# MENJALANKAN APLIKASI
# =====================================================

if __name__ == "__main__":
    root = tk.Tk()
    app = RecipeMateApp(root)
    root.mainloop()