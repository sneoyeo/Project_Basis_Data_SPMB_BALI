import customtkinter as ctk
from tkinter import ttk, messagebox

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from database.connection import get_connection

from views.dataSiswa import SiswaPage
from views.dataPendaftaran import PendaftaranPage
from views.dataPilihanSekolah import PilihanSekolahPage
from views.dataJalur import JalurPage
from views.dataSekolah import SekolahPage
from views.dataStaff import StaffPage
from views.dataUser import UserPage

# PENGATURAN TAMPILAN

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")


class DashboardPage(ctk.CTkToplevel):

    def __init__(self, master):
        super().__init__(master)

        self.title("Dashboard SPMB Bali")
        self.geometry("1280x800")
        self.minsize(1100, 700)
        self.configure(fg_color="#F4F6FA")

        self.navy = "#172B4D"
        self.blue = "#426A96"
        self.white = "#FFFFFF"
        self.gray = "#64748B"

        self.label_statistik = {}

        # Inisialisasi halaman
        self.halaman_siswa = None
        self.halaman_pendaftaran = None
        self.halaman_pilihan = None
        self.halaman_jalur = None
        self.halaman_sekolah = None
        self.halaman_staff = None
        self.halaman_user = None

        self.buat_tampilan()
        self.load_semua_data()

    # TAMPILAN UTAMA

    def buat_tampilan(self):

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.buat_sidebar()
        self.buat_konten()

    # SIDEBAR

    def buat_sidebar(self):

        sidebar = ctk.CTkFrame(
            self,
            width=220,
            corner_radius=0,
            fg_color=self.navy
        )

        sidebar.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        sidebar.grid_propagate(False)

        ctk.CTkLabel(
            sidebar,
            text="SPMB BALI",
            font=("Arial", 25, "bold"),
            text_color="white"
        ).pack(pady=(35, 5))

        ctk.CTkLabel(
            sidebar,
            text="Sistem Penerimaan Murid Baru",
            font=("Arial", 10),
            text_color="#CBD5E1"
        ).pack(pady=(0, 35))

        menu = [
                    ("Beranda", self.tampilkan_beranda),
                    ("Data Siswa", self.tampilkan_siswa),
                    ("Pendaftaran", self.tampilkan_pendaftaran),
                    ("Pilihan Sekolah", self.tampilkan_pilihan),
                    ("Data Jalur", self.tampilkan_jalur),
                    ("Data Sekolah", self.tampilkan_sekolah),
                    ("Data Staff", self.tampilkan_staff),
                    ("Data User", self.tampilkan_user)
                ]

        
        for nama, perintah in menu:

            ctk.CTkButton(
                sidebar,
                text=nama,
                command=perintah,
                anchor="w",
                height=40,
                corner_radius=8,
                fg_color="transparent",
                hover_color="#29466F",
                text_color="white",
                font=("Arial", 13)
            ).pack(
                fill="x",
                padx=15,
                pady=4
            )

        ctk.CTkButton(
            sidebar,
            text="Keluar",
            command=self.keluar,
            height=42,
            corner_radius=8,
            fg_color="#B94A48",
            hover_color="#963B39",
            text_color="white"
        ).pack(
            side="bottom",
            fill="x",
            padx=15,
            pady=25
        )

    # KONTEN DASHBOARD

    def buat_konten(self):

        self.konten = ctk.CTkScrollableFrame(
            self,
            fg_color="#F4F6FA",
            corner_radius=0
        )

        self.konten.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=20,
            pady=15
        )

        self.konten.grid_columnconfigure(0, weight=1)

        self.buat_header()
        self.buat_kartu_statistik()
        self.buat_area_grafik()
        self.buat_area_tabel()

    # HEADER

    def buat_header(self):

        header = ctk.CTkFrame(
            self.konten,
            fg_color="transparent"
        )

        header.grid(
            row=0,
            column=0,
            sticky="ew",
            pady=(5, 20)
        )

        header.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            header,
            text="Dashboard",
            font=("Arial", 27, "bold"),
            text_color=self.navy
        ).grid(
            row=0,
            column=0,
            sticky="w"
        )

        ctk.CTkLabel(
            header,
            text="Ringkasan Data SPMB Bali",
            font=("Arial", 12),
            text_color=self.gray
        ).grid(
            row=1,
            column=0,
            sticky="w",
            pady=(3, 0)
        )

        ctk.CTkButton(
            header,
            text="Refresh Data",
            width=120,
            height=35,
            fg_color=self.navy,
            hover_color="#29466F",
            command=self.load_semua_data
        ).grid(
            row=0,
            column=1,
            rowspan=2,
            padx=5
        )

    # KARTU STATISTIK

    def buat_kartu_statistik(self):

        judul = [
            ("Total Siswa", "siswa"),
            ("Total Pendaftaran", "pendaftaran"),
            ("Sekolah Tujuan", "sekolah"),
            ("Jalur Penerimaan", "jalur"),
            ("Diterima", "diterima"),
            ("Tidak Diterima", "tidak"),
            ("Total Pilihan", "pilihan"),
            ("Menunggu Verifikasi", "menunggu")
        ]

        self.frame_kartu = ctk.CTkFrame(
            self.konten,
            fg_color="transparent"
        )

        self.frame_kartu.grid(
            row=1,
            column=0,
            sticky="ew",
            pady=(0, 20)
        )

        for kolom in range(4):
            self.frame_kartu.grid_columnconfigure(
                kolom,
                weight=1
            )

        for i, (nama, key) in enumerate(judul):

            baris = i // 4
            kolom = i % 4

            kartu = ctk.CTkFrame(
                self.frame_kartu,
                fg_color="white",
                corner_radius=12,
                border_width=1,
                border_color="#E2E8F0"
            )

            kartu.grid(
                row=baris,
                column=kolom,
                sticky="nsew",
                padx=6,
                pady=6
            )

            ctk.CTkLabel(
                kartu,
                text=nama,
                font=("Arial", 12),
                text_color=self.gray
            ).pack(
                anchor="w",
                padx=15,
                pady=(15, 5)
            )

            angka = ctk.CTkLabel(
                kartu,
                text="0",
                font=("Arial", 25, "bold"),
                text_color=self.navy
            )

            angka.pack(
                anchor="w",
                padx=15,
                pady=(0, 15)
            )

            self.label_statistik[key] = angka

    # AREA GRAFIK

    def buat_area_grafik(self):

        self.frame_grafik = ctk.CTkFrame(
            self.konten,
            fg_color="transparent"
        )

        self.frame_grafik.grid(
            row=2,
            column=0,
            sticky="ew",
            pady=(0, 20)
        )

        self.frame_grafik.grid_columnconfigure(0, weight=1)
        self.frame_grafik.grid_columnconfigure(1, weight=1)

        self.panel_grafik_jalur = ctk.CTkFrame(
            self.frame_grafik,
            fg_color="white",
            corner_radius=12,
            border_width=1,
            border_color="#E2E8F0"
        )

        self.panel_grafik_jalur.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=6,
            pady=5
        )

        self.panel_grafik_status = ctk.CTkFrame(
            self.frame_grafik,
            fg_color="white",
            corner_radius=12,
            border_width=1,
            border_color="#E2E8F0"
        )

        self.panel_grafik_status.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=6,
            pady=5
        )

    # AREA TABEL

    def buat_area_tabel(self):

        self.frame_tabel = ctk.CTkFrame(
            self.konten,
            fg_color="transparent"
        )

        self.frame_tabel.grid(
            row=3,
            column=0,
            sticky="ew",
            pady=(0, 20)
        )

        self.frame_tabel.grid_columnconfigure(0, weight=1)
        self.frame_tabel.grid_columnconfigure(1, weight=1)

        # Tabel jumlah pilihan sekolah

        panel_sekolah = ctk.CTkFrame(
            self.frame_tabel,
            fg_color="white",
            corner_radius=12
        )

        panel_sekolah.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=6,
            pady=5
        )

        ctk.CTkLabel(
            panel_sekolah,
            text="Jumlah Pilihan per Sekolah",
            font=("Arial", 15, "bold"),
            text_color=self.navy
        ).pack(
            anchor="w",
            padx=15,
            pady=15
        )

        self.tabel_sekolah = self.buat_treeview(
            panel_sekolah,
            ("id", "nama", "jumlah"),
            ("ID Sekolah", "Nama Sekolah", "Jumlah Pilihan"),
            (90, 190, 100)
        )

        # Tabel pendaftaran terbaru

        panel_pendaftaran = ctk.CTkFrame(
            self.frame_tabel,
            fg_color="white",
            corner_radius=12
        )

        panel_pendaftaran.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=6,
            pady=5
        )

        ctk.CTkLabel(
            panel_pendaftaran,
            text="10 Pendaftaran Terbaru",
            font=("Arial", 15, "bold"),
            text_color=self.navy
        ).pack(
            anchor="w",
            padx=15,
            pady=15
        )

        self.tabel_pendaftaran = self.buat_treeview(
            panel_pendaftaran,
            ("nomor", "nama", "jalur", "nilai"),
            ("No. Pendaftaran", "Nama Siswa", "Jalur", "Nilai"),
            (125, 140, 120, 65)
        )

    # MEMBUAT TREEVIEW

    def buat_treeview(
        self, parent, kolom, judul, lebar
    ):

        style = ttk.Style()

        style.theme_use("clam")

        style.configure(
            "Treeview",
            background="white",
            foreground="#334155",
            rowheight=30,
            fieldbackground="white",
            font=("Arial", 9)
        )

        style.configure(
            "Treeview.Heading",
            background="#E8EEF5",
            foreground=self.navy,
            font=("Arial", 9, "bold")
        )

        style.map(
            "Treeview",
            background=[("selected", "#DCE7F3")]
        )

        frame = ctk.CTkFrame(
            parent,
            fg_color="white"
        )

        frame.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=(0, 15)
        )

        tabel = ttk.Treeview(
            frame,
            columns=kolom,
            show="headings",
            height=7
        )

        for i, nama_kolom in enumerate(kolom):

            tabel.heading(
                nama_kolom,
                text=judul[i]
            )

            tabel.column(
                nama_kolom,
                width=lebar[i],
                anchor="center"
            )

        scrollbar = ttk.Scrollbar(
            frame,
            orient="vertical",
            command=tabel.yview
        )

        tabel.configure(
            yscrollcommand=scrollbar.set
        )

        tabel.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        return tabel

    # MEMUAT SEMUA DATA

    def load_semua_data(self):

        self.load_statistik()
        self.load_grafik()
        self.load_tabel_sekolah()
        self.load_tabel_pendaftaran()

    # STATISTIK

    def load_statistik(self):

        conn = get_connection()

        if conn is None:
            return

        cursor = None

        try:

            cursor = conn.cursor()

            cursor.execute("""
                SELECT COUNT(*) FROM siswa
            """)
            siswa = cursor.fetchone()[0]

            cursor.execute("""
                SELECT COUNT(*) FROM pendaftaran
            """)
            pendaftaran = cursor.fetchone()[0]

            cursor.execute("""
                SELECT COUNT(*) FROM sekolah
            """)
            sekolah = cursor.fetchone()[0]

            cursor.execute("""
                SELECT COUNT(*) FROM jalur
            """)
            jalur = cursor.fetchone()[0]

            cursor.execute("""
                SELECT COUNT(*)
                FROM pilihan_sekolah
                WHERE Status_Penerimaan = 'Diterima'
            """)
            diterima = cursor.fetchone()[0]

            cursor.execute("""
                SELECT COUNT(*)
                FROM pilihan_sekolah
                WHERE Status_Penerimaan = 'Tidak Diterima'
            """)
            tidak = cursor.fetchone()[0]

            cursor.execute("""
                SELECT COUNT(*) FROM pilihan_sekolah
            """)
            pilihan = cursor.fetchone()[0]

            cursor.execute("""
                SELECT COUNT(*)
                FROM pilihan_sekolah
                WHERE Status_Penerimaan IS NULL
            """)
            menunggu = cursor.fetchone()[0]

            data = {
                "siswa": siswa,
                "pendaftaran": pendaftaran,
                "sekolah": sekolah,
                "jalur": jalur,
                "diterima": diterima,
                "tidak": tidak,
                "pilihan": pilihan,
                "menunggu": menunggu
            }

            for key, nilai in data.items():

                self.label_statistik[key].configure(
                    text=str(nilai)
                )

        except Exception as e:

            messagebox.showerror(
                "Kesalahan Statistik",
                f"Gagal memuat statistik:\n{e}"
            )

        finally:

            if cursor is not None:
                cursor.close()

            conn.close()

    # GRAFIK

    def load_grafik(self):

        conn = get_connection()

        if conn is None:
            return

        cursor = None

        try:

            cursor = conn.cursor()

            cursor.execute("""
                SELECT
                    j.Jalur,
                    COUNT(p.No_Pendaftaran)
                FROM jalur j
                LEFT JOIN pendaftaran p
                    ON j.ID_Jalur = p.ID_Jalur
                GROUP BY j.ID_Jalur, j.Jalur
                ORDER BY j.ID_Jalur
            """)

            data_jalur = cursor.fetchall()

            cursor.execute("""
                SELECT
                    COALESCE(
                        Status_Penerimaan,
                        'Belum Diverifikasi'
                    ),
                    COUNT(*)
                FROM pilihan_sekolah
                GROUP BY COALESCE(
                    Status_Penerimaan,
                    'Belum Diverifikasi'
                )
            """)

            data_status = cursor.fetchall()

            self.buat_grafik_batang(
                self.panel_grafik_jalur,
                [row[0] for row in data_jalur],
                [row[1] for row in data_jalur],
                "Pendaftaran Berdasarkan Jalur"
            )

            self.buat_grafik_lingkaran(
                self.panel_grafik_status,
                data_status,
                "Status Pilihan Sekolah"
            )

        except Exception as e:

            messagebox.showerror(
                "Kesalahan Grafik",
                f"Gagal memuat grafik:\n{e}"
            )

        finally:

            if cursor is not None:
                cursor.close()

            conn.close()

    # GRAFIK BATANG

    def buat_grafik_batang(
        self, panel, labels, values, judul
    ):

        for widget in panel.winfo_children():
            widget.destroy()

        ctk.CTkLabel(
            panel,
            text=judul,
            font=("Arial", 16, "bold"),
            text_color=self.navy
        ).pack(
            anchor="w",
            padx=15,
            pady=15
        )

        fig = Figure(
            figsize=(5, 3),
            dpi=90,
            facecolor="white"
        )

        ax = fig.add_subplot(111)

        posisi = list(range(len(labels)))

        batang = ax.bar(
            posisi,
            values,
            color="#426A96",
            width=0.6
        )

        ax.set_xticks(posisi)

        ax.set_xticklabels(
            labels,
            rotation=25,
            ha="right",
            fontsize=8
        )

        ax.set_ylabel(
            "Jumlah Pendaftar",
            fontsize=9
        )

        ax.tick_params(
            axis="y",
            labelsize=8
        )

        ax.set_ylim(
            bottom=0,
            top=max(values, default=0) * 1.2 + 1
        )

        ax.bar_label(
            batang,
            padding=3,
            fontsize=8
        )

        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

        fig.tight_layout()

        canvas = FigureCanvasTkAgg(
            fig,
            master=panel
        )

        canvas.draw()

        canvas.get_tk_widget().pack(
            fill="both",
            expand=True,
            padx=10,
            pady=5
        )

    # GRAFIK LINGKARAN

    def buat_grafik_lingkaran(
        self, panel, data, judul
    ):

        for widget in panel.winfo_children():
            widget.destroy()

        ctk.CTkLabel(
            panel,
            text=judul,
            font=("Arial", 16, "bold"),
            text_color=self.navy
        ).pack(
            anchor="w",
            padx=15,
            pady=15
        )

        fig = Figure(
            figsize=(5, 3),
            dpi=90,
            facecolor="white"
        )

        ax = fig.add_subplot(111)

        labels = [row[0] for row in data]
        values = [row[1] for row in data]

        if sum(values) == 0:

            ax.text(
                0.5,
                0.5,
                "Belum ada data",
                ha="center",
                va="center"
            )

            ax.axis("off")

        else:

            warna = [
                "#426A96",
                "#27845C",
                "#C65B50",
                "#A0AEC0"
            ]

            ax.pie(
                values,
                labels=labels,
                autopct="%1.1f%%",
                startangle=90,
                colors=warna[:len(values)],
                textprops={"fontsize": 8}
            )

            ax.axis("equal")

        fig.tight_layout()

        canvas = FigureCanvasTkAgg(
            fig,
            master=panel
        )

        canvas.draw()

        canvas.get_tk_widget().pack(
            fill="both",
            expand=True,
            padx=10,
            pady=5
        )

    # TABEL JUMLAH PILIHAN SEKOLAH

    def load_tabel_sekolah(self):

        conn = get_connection()

        if conn is None:
            return

        cursor = None

        try:

            cursor = conn.cursor()

            cursor.execute("""
                SELECT
                    s.ID_Sekolah,
                    s.Nama_Sekolah,
                    COUNT(ps.ID_Sekolah)
                FROM sekolah s
                LEFT JOIN pilihan_sekolah ps
                    ON s.ID_Sekolah = ps.ID_Sekolah
                GROUP BY
                    s.ID_Sekolah,
                    s.Nama_Sekolah
                ORDER BY s.ID_Sekolah
            """)

            data = cursor.fetchall()

            for item in self.tabel_sekolah.get_children():
                self.tabel_sekolah.delete(item)

            for row in data:

                self.tabel_sekolah.insert(
                    "",
                    "end",
                    values=row
                )

        except Exception as e:

            messagebox.showerror(
                "Kesalahan Tabel",
                f"Gagal memuat data sekolah:\n{e}"
            )

        finally:

            if cursor is not None:
                cursor.close()

            conn.close()

    # TABEL PENDAFTARAN TERBARU

    def load_tabel_pendaftaran(self):

        conn = get_connection()

        if conn is None:
            return

        cursor = None

        try:

            cursor = conn.cursor()

            cursor.execute("""
                SELECT
                    p.No_Pendaftaran,
                    s.Nama,
                    j.Jalur,
                    p.Nilai_Akhir
                FROM pendaftaran p
                JOIN siswa s
                    ON p.NISN = s.NISN
                JOIN jalur j
                    ON p.ID_Jalur = j.ID_Jalur
                ORDER BY
                    p.Tanggal_Pendaftaran DESC,
                    p.No_Pendaftaran DESC
                LIMIT 10
            """)

            data = cursor.fetchall()

            for item in self.tabel_pendaftaran.get_children():
                self.tabel_pendaftaran.delete(item)

            for row in data:

                self.tabel_pendaftaran.insert(
                    "",
                    "end",
                    values=row
                )

        except Exception as e:

            messagebox.showerror(
                "Kesalahan Tabel",
                f"Gagal memuat pendaftaran:\n{e}"
            )

        finally:

            if cursor is not None:
                cursor.close()

            conn.close()

    # MENU SEMENTARA

    def tutup_semua_halaman(self):
        daftar_halaman = [
            "halaman_siswa",
            "halaman_pendaftaran",
            "halaman_pilihan",
            "halaman_jalur",
            "halaman_sekolah",
            "halaman_staff",
            "halaman_user"
        ]

        for nama in daftar_halaman:
            halaman = getattr(self, nama, None)

            if halaman is not None:
                halaman.destroy()
                setattr(self, nama, None)

    def tampilkan_siswa(self):
        self.tutup_semua_halaman()
        self.konten.grid_remove()

        self.halaman_siswa = SiswaPage(self)
        self.halaman_siswa.grid(
            row=0,
            column=1,
            sticky="nsew"
        )

    def tampilkan_pendaftaran(self):
        self.tutup_semua_halaman()
        self.konten.grid_remove()

        self.halaman_pendaftaran = PendaftaranPage(self)
        self.halaman_pendaftaran.grid(
            row=0,
            column=1,
            sticky="nsew"
        )

    def tampilkan_pilihan(self):
        self.tutup_semua_halaman()
        self.konten.grid_remove()

        self.halaman_pilihan = PilihanSekolahPage(self)
        self.halaman_pilihan.grid(
            row=0,
            column=1,
            sticky="nsew"
        )

    def tampilkan_jalur(self):
        self.tutup_semua_halaman()
        self.konten.grid_remove()

        self.halaman_jalur = JalurPage(self)
        self.halaman_jalur.grid(
            row=0,
            column=1,
            sticky="nsew"
        )

    def tampilkan_sekolah(self):
        self.tutup_semua_halaman()
        self.konten.grid_remove()

        self.halaman_sekolah = SekolahPage(self)
        self.halaman_sekolah.grid(
            row=0,
            column=1,
            sticky="nsew"
        )

    def tampilkan_staff(self):
        self.tutup_semua_halaman()
        self.konten.grid_remove()

        self.halaman_staff = StaffPage(self)
        self.halaman_staff.grid(
            row=0,
            column=1,
            sticky="nsew"
        )

    def tampilkan_user(self):
        self.tutup_semua_halaman()
        self.konten.grid_remove()

        self.halaman_user = UserPage(self)
        self.halaman_user.grid(
            row=0,
            column=1,
            sticky="nsew"
        )

    def tampilkan_beranda(self):
        self.tutup_semua_halaman()
        self.konten.grid()
        self.load_semua_data()

    # KELUAR

    def keluar(self):
        jawaban = messagebox.askyesno(
            "Keluar",
            "Apakah kamu yakin ingin keluar?"
        )

        if jawaban:
            self.destroy()

# MENJALANKAN DASHBOARD

if __name__ == "__main__":

    app = DashboardPage()
    app.mainloop()
