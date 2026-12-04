import customtkinter as ctk
from tkinter import ttk, messagebox

from controller.pendaftaranController import (
    tampilkan_semua_pendaftaran,
    ambil_pilihan_pendaftaran,
    tambah_pendaftaran,
    ubah_pendaftaran,
    hapus_pendaftaran
)

class PendaftaranPage(ctk.CTkFrame):

    def __init__(self, parent):
        super().__init__(parent, fg_color="#F4F7FC")

        self.selected_no = None

        self.buat_tampilan()
        self.load_data()
  
    # TAMPILAN UTAMA

    def buat_tampilan(self):

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(2, weight=1)

        # HEADER
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.grid(row=0, column=0, sticky="ew", padx=25, pady=(20, 10))

        ctk.CTkLabel(
            header,
            text="Data Pendaftaran",
            font=("Arial", 25, "bold"),
            text_color="#172B4D"
        ).pack(anchor="w")

        ctk.CTkLabel(
            header,
            text="Kelola seluruh data pendaftaran calon siswa",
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

        ctk.CTkLabel(
            self.kartu,
            text="TOTAL PENDAFTARAN",
            font=("Arial", 12, "bold"),
            text_color="#718096"
        ).pack(anchor="w", padx=20, pady=(15, 3))

        self.label_total = ctk.CTkLabel(
            self.kartu,
            text="0",
            font=("Arial", 28, "bold"),
            text_color="#1D4ED8"
        )
        self.label_total.pack(anchor="w", padx=20, pady=(0, 15))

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

        # PENCARIAN DAN TOMBOL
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
            placeholder_text="Cari nomor pendaftaran atau NISN...",
            width=280,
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
            "Pendaftaran.Treeview",
            background="#FFFFFF",
            foreground="#263445",
            rowheight=35,
            fieldbackground="#FFFFFF",
            font=("Arial", 10)
        )
        style.configure(
            "Pendaftaran.Treeview.Heading",
            background="#E8EEF7",
            foreground="#172B4D",
            font=("Arial", 10, "bold"),
            padding=8
        )
        style.map(
            "Pendaftaran.Treeview",
            background=[("selected", "#DBEAFE")],
            foreground=[("selected", "#172B4D")]
        )

        kolom = (
            "no", "nisn", "jalur",
            "nilai", "tanggal", "tahun"
        )

        self.tabel = ttk.Treeview(
            tabel_frame,
            columns=kolom,
            show="headings",
            style="Pendaftaran.Treeview"
        )

        judul = {
            "no": "No. Pendaftaran",
            "nisn": "NISN",
            "jalur": "ID Jalur",
            "nilai": "Nilai Akhir",
            "tanggal": "Tanggal Daftar",
            "tahun": "Tahun Ajaran"
        }

        lebar = {
            "no": 180,
            "nisn": 110,
            "jalur": 100,
            "nilai": 100,
            "tanggal": 130,
            "tahun": 120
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
        self.tabel.configure(yscrollcommand=scrollbar.set)

        self.tabel.grid(row=0, column=0, sticky="nsew")
        scrollbar.grid(row=0, column=1, sticky="ns")

        self.tabel.bind(
            "<<TreeviewSelect>>",
            self.pilih_data
        )

        # FORM INPUT
        self.buat_form(konten)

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
            text="Form Data Pendaftaran",
            font=("Arial", 15, "bold"),
            text_color="#172B4D"
        ).grid(
            row=0, column=0,
            columnspan=3,
            sticky="w",
            padx=15, pady=12
        )

        self.entry_no = self.buat_entry(
            self.form, "Nomor Pendaftaran", 1, 0
        )

        self.combo_nisn = self.buat_combo(
            self.form, "NISN Siswa", 1, 1
        )

        self.combo_jalur = self.buat_combo(
            self.form, "Jalur Penerimaan", 1, 2
        )

        self.entry_nilai = self.buat_entry(
            self.form, "Nilai Akhir", 3, 0
        )

        self.entry_tanggal = self.buat_entry(
            self.form, "Tanggal (YYYY-MM-DD)", 3, 1
        )

        self.entry_tahun = self.buat_entry(
            self.form, "Tahun Ajaran", 3, 2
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
            fg_color="#2563EB",
            width=90,
            command=self.simpan_data
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            tombol,
            text="Edit",
            fg_color="#D97706",
            width=90,
            command=self.edit_data
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            tombol,
            text="Hapus",
            fg_color="#DC2626",
            width=90,
            command=self.hapus_data
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            tombol,
            text="Bersihkan",
            fg_color="#64748B",
            width=90,
            command=self.reset_form
        ).pack(side="left", padx=5)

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

        entry = ctk.CTkEntry(
            frame,
            height=35
        )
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
            values=[],
            height=35,
            state="readonly"
        )
        combo.set("")
        combo.pack(fill="x", pady=(4, 0))

        return combo

    # DROPDOWN DATABASE

    def load_pilihan(self):
        try:
            nisn, jalur = ambil_pilihan_pendaftaran()

            self.combo_nisn.configure(values=nisn)
            self.combo_jalur.configure(values=jalur)

        except Exception as e:
            messagebox.showerror(
                "Database Error",
                f"Gagal memuat pilihan:\n{e}"
            )

    # MENAMPILKAN DATA

    def load_data(self):
        try:
            cari = self.entry_cari.get().strip()

            data = tampilkan_semua_pendaftaran(cari)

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

        except Exception as e:
            messagebox.showerror(
                "Database Error",
                f"Gagal memuat data pendaftaran:\n{e}"
            )

    # PILIH DATA

    def pilih_data(self, event):

        pilihan = self.tabel.selection()

        if not pilihan:
            return

        data = self.tabel.item(pilihan[0], "values")

        self.selected_no = data[0]

        self.entry_no.delete(0, "end")
        self.entry_no.insert(0, data[0])

        self.combo_nisn.set(data[1])
        self.combo_jalur.set(data[2])

        self.entry_nilai.delete(0, "end")
        self.entry_nilai.insert(0, data[3])

        self.entry_tanggal.delete(0, "end")
        self.entry_tanggal.insert(0, data[4])

        self.entry_tahun.delete(0, "end")
        self.entry_tahun.insert(0, data[5])

        self.entry_no.configure(state="disabled")

    # VALIDASI

    def validasi(self):

        no = self.entry_no.get().strip()
        nisn = self.combo_nisn.get().strip()
        jalur = self.combo_jalur.get().strip()
        nilai = self.entry_nilai.get().strip()
        tanggal = self.entry_tanggal.get().strip()
        tahun = self.entry_tahun.get().strip()

        if not all([no, nisn, jalur, nilai, tanggal, tahun]):
            messagebox.showwarning(
                "Peringatan",
                "Semua data wajib diisi."
            )
            return None

        try:
            nilai = float(nilai)

            if not 0 <= nilai <= 999.99:
                raise ValueError

        except ValueError:
            messagebox.showwarning(
                "Peringatan",
                "Nilai akhir harus berupa angka antara 0 sampai 999.99."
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

        return no, nisn, jalur, nilai, tanggal, tahun

    # SIMPAN DATA

    def simpan_data(self):
        data = self.validasi()

        if data is None:
            return

        try:
            tambah_pendaftaran(data)

            messagebox.showinfo(
                "Berhasil",
                "Data pendaftaran berhasil ditambahkan."
            )

            self.reset_form()
            self.load_data()

        except Exception as e:
            messagebox.showerror(
                "Gagal Menyimpan",
                str(e)
            )

    # EDIT DATA

    def edit_data(self):
        if self.selected_no is None:
            messagebox.showwarning(
                "Peringatan",
                "Pilih data yang ingin diedit dari tabel."
            )
            return

        data = self.validasi()

        if data is None:
            return

        try:
            ubah_pendaftaran(data, self.selected_no)

            messagebox.showinfo(
                "Berhasil",
                "Data pendaftaran berhasil diperbarui."
            )

            self.reset_form()
            self.load_data()

        except Exception as e:
            messagebox.showerror(
                "Gagal Mengedit",
                str(e)
            )
    # HAPUS DATA

    def hapus_data(self):
        if self.selected_no is None:
            messagebox.showwarning(
                "Peringatan",
                "Pilih data yang ingin dihapus."
            )
            return

        yakin = messagebox.askyesno(
            "Konfirmasi",
            "Yakin ingin menghapus data pendaftaran ini?"
        )

        if not yakin:
            return

        try:
            hapus_pendaftaran(self.selected_no)

            messagebox.showinfo(
                "Berhasil",
                "Data pendaftaran berhasil dihapus."
            )

            self.reset_form()
            self.load_data()

        except Exception as e:
            messagebox.showerror(
                "Gagal Menghapus",
                "Data mungkin masih digunakan pada Pilihan Sekolah.\n\n"
                + str(e)
            )

    # RESET FORM

    def reset_form(self):

        self.selected_no = None

        self.entry_no.configure(state="normal")

        for entry in [
            self.entry_no,
            self.entry_nilai,
            self.entry_tanggal,
            self.entry_tahun
        ]:
            entry.delete(0, "end")

        self.combo_nisn.set("")
        self.combo_jalur.set("")

        for item in self.tabel.selection():
            self.tabel.selection_remove(item)

    # REFRESH DATA

    def refresh_data(self):
        self.reset_form()
        self.load_data()
        self.load_pilihan()