import customtkinter as ctk
from tkinter import ttk, messagebox

from controller.pilihanSekolahController import (
    ambil_pilihan_sekolah,
    tampilkan_pilihan_sekolah,
    tambah_pilihan_sekolah,
    ubah_pilihan_sekolah,
    hapus_pilihan_sekolah
)

class PilihanSekolahPage(ctk.CTkFrame):

    def __init__(self, parent):
        super().__init__(parent, fg_color="#F4F7FC")

        self.selected_data = None

        self.buat_tampilan()
        self.load_data()

    # TAMPILAN UTAMA

    def buat_tampilan(self):

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(2, weight=1)

        header = ctk.CTkFrame(self, fg_color="transparent")
        header.grid(row=0, column=0, sticky="ew", padx=25, pady=(20, 10))

        ctk.CTkLabel(
            header,
            text="Pilihan Sekolah",
            font=("Arial", 25, "bold"),
            text_color="#172B4D"
        ).pack(anchor="w")

        ctk.CTkLabel(
            header,
            text="Kelola pilihan sekolah dan status penerimaan siswa",
            font=("Arial", 13),
            text_color="#718096"
        ).pack(anchor="w", pady=(5, 0))

        # KARTU STATISTIK
        self.kartu = ctk.CTkFrame(
            self,
            fg_color="#FFFFFF",
            corner_radius=12
        )
        self.kartu.grid(
            row=1, column=0,
            sticky="ew",
            padx=25, pady=10
        )

        self.label_total = self.buat_statistik(
            self.kartu, "TOTAL PILIHAN", "0", "#2563EB", 0
        )

        self.label_diterima = self.buat_statistik(
            self.kartu, "DITERIMA", "0", "#16A34A", 1
        )

        self.label_tidak = self.buat_statistik(
            self.kartu, "TIDAK DITERIMA", "0", "#DC2626", 2
        )

        self.label_menunggu = self.buat_statistik(
            self.kartu, "MENUNGGU VERIFIKASI", "0", "#D97706", 3
        )

        # AREA KONTEN
        konten = ctk.CTkFrame(
            self,
            fg_color="#FFFFFF",
            corner_radius=12
        )
        konten.grid(
            row=2, column=0,
            sticky="nsew",
            padx=25, pady=(5, 20)
        )

        konten.grid_columnconfigure(0, weight=1)
        konten.grid_rowconfigure(1, weight=1)

        # TOOLBAR
        toolbar = ctk.CTkFrame(
            konten,
            fg_color="transparent"
        )
        toolbar.grid(
            row=0, column=0,
            sticky="ew",
            padx=15, pady=15
        )

        self.entry_cari = ctk.CTkEntry(
            toolbar,
            placeholder_text="Cari nomor pendaftaran atau sekolah...",
            width=300,
            height=35
        )
        self.entry_cari.pack(side="left", padx=(0, 8))

        self.entry_cari.bind(
            "<KeyRelease>",
            lambda event: self.load_data()
        )

        ctk.CTkButton(
            toolbar,
            text="Refresh",
            width=85,
            height=35,
            fg_color="#64748B",
            command=self.refresh_data
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            toolbar,
            text="+ Tambah",
            width=100,
            height=35,
            fg_color="#2563EB",
            command=self.reset_form
        ).pack(side="right", padx=5)

        # TABEL
        tabel_frame = ctk.CTkFrame(
            konten,
            fg_color="transparent"
        )
        tabel_frame.grid(
            row=1, column=0,
            sticky="nsew",
            padx=15, pady=(0, 10)
        )

        tabel_frame.grid_columnconfigure(0, weight=1)
        tabel_frame.grid_rowconfigure(0, weight=1)

        style = ttk.Style()
        style.theme_use("default")

        style.configure(
            "Pilihan.Treeview",
            background="#FFFFFF",
            foreground="#263445",
            rowheight=35,
            fieldbackground="#FFFFFF",
            font=("Arial", 10)
        )

        style.configure(
            "Pilihan.Treeview.Heading",
            background="#E8EEF7",
            foreground="#172B4D",
            font=("Arial", 10, "bold"),
            padding=8
        )

        kolom = (
            "pendaftaran",
            "sekolah",
            "status",
            "staff",
            "tanggal"
        )

        self.tabel = ttk.Treeview(
            tabel_frame,
            columns=kolom,
            show="headings",
            style="Pilihan.Treeview"
        )

        judul = {
            "pendaftaran": "No. Pendaftaran",
            "sekolah": "Sekolah",
            "status": "Status Penerimaan",
            "staff": "ID Staff",
            "tanggal": "Tanggal Verifikasi"
        }

        lebar = {
            "pendaftaran": 190,
            "sekolah": 130,
            "status": 160,
            "staff": 100,
            "tanggal": 150
        }

        for col in kolom:
            self.tabel.heading(col, text=judul[col])
            self.tabel.column(
                col,
                width=lebar[col],
                anchor="center"
            )

        scrollbar = ttk.Scrollbar(
            tabel_frame,
            orient="vertical",
            command=self.tabel.yview
        )

        self.tabel.configure(
            yscrollcommand=scrollbar.set
        )

        self.tabel.grid(row=0, column=0, sticky="nsew")
        scrollbar.grid(row=0, column=1, sticky="ns")

        self.tabel.bind(
            "<<TreeviewSelect>>",
            self.pilih_data
        )

        # FORM
        self.buat_form(konten)

    # KARTU STATISTIK

    def buat_statistik(self, parent, judul, angka, warna, kolom):

        frame = ctk.CTkFrame(
            parent,
            fg_color="#FFFFFF",
            corner_radius=10
        )
        frame.grid(
            row=0, column=kolom,
            sticky="ew",
            padx=10, pady=12
        )

        parent.grid_columnconfigure(kolom, weight=1)

        ctk.CTkLabel(
            frame,
            text=judul,
            font=("Arial", 10, "bold"),
            text_color="#718096"
        ).pack(anchor="w", padx=12, pady=(12, 3))

        label = ctk.CTkLabel(
            frame,
            text=angka,
            font=("Arial", 23, "bold"),
            text_color=warna
        )
        label.pack(anchor="w", padx=12, pady=(0, 12))

        return label

    # FORM INPUT

    def buat_form(self, parent):

        self.form = ctk.CTkFrame(
            parent,
            fg_color="#F1F5F9",
            corner_radius=10
        )
        self.form.grid(
            row=2, column=0,
            sticky="ew",
            padx=15, pady=10
        )

        self.form.grid_columnconfigure((0, 1, 2), weight=1)

        ctk.CTkLabel(
            self.form,
            text="Form Pilihan Sekolah",
            font=("Arial", 15, "bold"),
            text_color="#172B4D"
        ).grid(
            row=0, column=0,
            columnspan=3,
            sticky="w",
            padx=15, pady=12
        )

        self.combo_pendaftaran = self.buat_combo(
            self.form, "Nomor Pendaftaran", 1, 0
        )

        self.combo_sekolah = self.buat_combo(
            self.form, "Sekolah", 1, 1
        )

        self.combo_status = self.buat_combo(
            self.form, "Status Penerimaan", 1, 2
        )

        self.combo_staff = self.buat_combo(
            self.form, "Staff Verifikasi", 3, 0
        )

        self.entry_tanggal = self.buat_entry(
            self.form, "Tanggal Verifikasi (YYYY-MM-DD)", 3, 1
        )

        tombol = ctk.CTkFrame(
            self.form,
            fg_color="transparent"
        )
        tombol.grid(
            row=5, column=0,
            columnspan=3,
            sticky="e",
            padx=15, pady=15
        )

        ctk.CTkButton(
            tombol,
            text="Simpan",
            width=90,
            fg_color="#2563EB",
            command=self.simpan_data
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            tombol,
            text="Edit",
            width=90,
            fg_color="#D97706",
            command=self.edit_data
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            tombol,
            text="Hapus",
            width=90,
            fg_color="#DC2626",
            command=self.hapus_data
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            tombol,
            text="Bersihkan",
            width=90,
            fg_color="#64748B",
            command=self.reset_form
        ).pack(side="left", padx=5)

        self.combo_status.configure(
            values=["Diterima", "Tidak Diterima"]
        )

        self.load_pilihan()

    def buat_entry(self, parent, teks, row, col):

        frame = ctk.CTkFrame(
            parent,
            fg_color="transparent"
        )
        frame.grid(
            row=row, column=col,
            sticky="ew",
            padx=12, pady=5
        )

        ctk.CTkLabel(
            frame,
            text=teks,
            text_color="#475569"
        ).pack(anchor="w")

        entry = ctk.CTkEntry(frame, height=35)
        entry.pack(fill="x", pady=(4, 0))

        return entry

    
    def buat_combo(self, parent, teks, row, col):

        frame = ctk.CTkFrame(
            parent,
            fg_color="transparent"
        )
        frame.grid(
            row=row, column=col,
            sticky="ew",
            padx=12, pady=5
        )

        ctk.CTkLabel(
            frame,
            text=teks,
            text_color="#475569"
        ).pack(anchor="w")

        combo = ctk.CTkComboBox(
            frame,
            values=[""],
            height=35,
            state="readonly"
        )

        combo.set("")
        combo.pack(fill="x", pady=(4, 0))

        return combo

    # DROPDOWN DATABASE

    def load_pilihan(self):
        try:
            pendaftaran, sekolah, staff = ambil_pilihan_sekolah()

            self.combo_pendaftaran.configure(
                values=pendaftaran
            )
            self.combo_sekolah.configure(
                values=sekolah
            )
            self.combo_staff.configure(
                values=staff
            )

        except Exception as e:
            messagebox.showerror(
                "Database Error",
                f"Gagal memuat pilihan:\n{e}"
            )

    # MENAMPILKAN DATA

    def load_data(self):
        try:
            cari = self.entry_cari.get().strip()

            data = tampilkan_pilihan_sekolah(cari)

            for item in self.tabel.get_children():
                self.tabel.delete(item)

            for row in data:
                self.tabel.insert(
                    "",
                    "end",
                    values=row
                )

            self.label_total.configure(
                text=str(len(data))
            )

            self.label_diterima.configure(
                text=str(sum(1 for row in data if row[2] == "Diterima"))
            )

            self.label_tidak.configure(
                text=str(sum(1 for row in data if row[2] == "Tidak Diterima"))
            )

            self.label_menunggu.configure(
                text=str(sum(1 for row in data if row[2] is None))
            )

        except Exception as e:
            messagebox.showerror(
                "Database Error",
                f"Gagal memuat data pilihan sekolah:\n{e}"
            )

    # PILIH DATA

    def pilih_data(self, event):

        pilihan = self.tabel.selection()

        if not pilihan:
            return

        data = self.tabel.item(pilihan[0], "values")

        self.selected_data = (data[0], data[1])

        self.combo_pendaftaran.set(data[0])
        self.combo_sekolah.set(data[1])
        self.combo_status.set(data[2] if data[2] else "")
        self.combo_staff.set(data[3] if data[3] else "")

        self.entry_tanggal.delete(0, "end")
        self.entry_tanggal.insert(
            0,
            data[4] if data[4] else ""
        )

        self.combo_pendaftaran.configure(state="disabled")
        self.combo_sekolah.configure(state="disabled")

    # VALIDASI

    def validasi(self):

        no = self.combo_pendaftaran.get().strip()
        sekolah = self.combo_sekolah.get().strip()
        status = self.combo_status.get().strip()
        staff = self.combo_staff.get().strip()
        tanggal = self.entry_tanggal.get().strip()

        if not all([no, sekolah, staff, tanggal]):
            messagebox.showwarning(
                "Peringatan",
                "Nomor pendaftaran, sekolah, staff, dan tanggal wajib diisi."
            )
            return None

        if status not in ["Diterima", "Tidak Diterima", ""]:
            messagebox.showwarning(
                "Peringatan",
                "Status penerimaan tidak valid."
            )
            return None

        from datetime import datetime

        try:
            datetime.strptime(tanggal, "%Y-%m-%d")
        except ValueError:
            messagebox.showwarning(
                "Peringatan",
                "Format tanggal harus YYYY-MM-DD."
            )
            return None

        try:
            staff = int(staff)
        except ValueError:
            messagebox.showwarning(
                "Peringatan",
                "Pilih staff yang valid."
            )
            return None

        return no, sekolah, status or None, staff, tanggal

    # SIMPAN DATA

    def simpan_data(self):
        data = self.validasi()

        if data is None:
            return

        try:
            tambah_pilihan_sekolah(data)

            messagebox.showinfo(
                "Berhasil",
                "Pilihan sekolah berhasil ditambahkan."
            )

            self.reset_form()
            self.refresh_data()

        except Exception as e:
            messagebox.showerror(
                "Gagal Menyimpan",
                str(e)
            )

    # EDIT DATA

    def edit_data(self):
        if self.selected_data is None:
            messagebox.showwarning(
                "Peringatan",
                "Pilih data yang ingin diedit dari tabel."
            )
            return

        data = self.validasi()

        if data is None:
            return

        try:
            ubah_pilihan_sekolah(data, self.selected_data)

            messagebox.showinfo(
                "Berhasil",
                "Data pilihan sekolah berhasil diperbarui."
            )

            self.reset_form()
            self.refresh_data()

        except Exception as e:
            messagebox.showerror(
                "Gagal Mengedit",
                str(e)
            )

    # HAPUS DATA

    def hapus_data(self):
        if self.selected_data is None:
            messagebox.showwarning(
                "Peringatan",
                "Pilih data yang ingin dihapus."
            )
            return

        yakin = messagebox.askyesno(
            "Konfirmasi",
            "Yakin ingin menghapus pilihan sekolah ini?"
        )

        if not yakin:
            return

        try:
            hapus_pilihan_sekolah(self.selected_data)

            messagebox.showinfo(
                "Berhasil",
                "Pilihan sekolah berhasil dihapus."
            )

            self.reset_form()
            self.refresh_data()

        except Exception as e:
            messagebox.showerror(
                "Gagal Menghapus",
                str(e)
            )

    # RESET FORM

    def reset_form(self):

        self.selected_data = None

        self.combo_pendaftaran.configure(state="normal")
        self.combo_sekolah.configure(state="normal")

        self.combo_pendaftaran.set("")
        self.combo_sekolah.set("")
        self.combo_status.set("")
        self.combo_staff.set("")

        self.entry_tanggal.delete(0, "end")

        for item in self.tabel.selection():
            self.tabel.selection_remove(item)

    def refresh_data(self):
        self.reset_form()
        self.load_pilihan()
        self.load_data()