import customtkinter as ctk
from tkinter import ttk, messagebox

from controller.staffController import (
    ambil_user_staff,
    tampilkan_semua_staff,
    tambah_staff,
    ubah_staff,
    hapus_staff
)

class StaffPage(ctk.CTkFrame):

    def __init__(self, parent):
        super().__init__(parent, fg_color="#F4F7FC")

        self.id_staff_terpilih = None

        self.buat_tampilan()
        self.load_data()

# MEMBUAT TAMPILAN

    def buat_tampilan(self):

        # Judul halaman
        judul = ctk.CTkLabel(
            self,
            text="Data Staff",
            font=("Arial", 24, "bold"),
            text_color="#1E293B"
        )
        judul.pack(anchor="w", padx=25, pady=(20, 5))

        keterangan = ctk.CTkLabel(
            self,
            text="Kelola data staff yang bertugas dalam sistem SPMB.",
            font=("Arial", 13),
            text_color="#64748B"
        )
        keterangan.pack(anchor="w", padx=25, pady=(0, 15))

        # Total staff
        self.label_total = ctk.CTkLabel(
            self,
            text="Total Staff: 0",
            font=("Arial", 14, "bold"),
            text_color="#2563EB"
        )
        self.label_total.pack(anchor="w", padx=25, pady=5)

        # ======================================
        # BAGIAN PENCARIAN
        # ======================================

        frame_cari = ctk.CTkFrame(
            self,
            fg_color="white",
            corner_radius=10
        )
        frame_cari.pack(fill="x", padx=25, pady=10)

        self.input_cari = ctk.CTkEntry(
            frame_cari,
            placeholder_text="Cari ID Staff atau Nama Staff...",
            width=300,
            height=35
        )
        self.input_cari.pack(
            side="left",
            padx=15,
            pady=15
        )

        tombol_cari = ctk.CTkButton(
            frame_cari,
            text="Cari",
            width=90,
            command=self.load_data
        )
        tombol_cari.pack(side="left", padx=5)

        tombol_reset_cari = ctk.CTkButton(
            frame_cari,
            text="Reset",
            width=90,
            fg_color="#64748B",
            hover_color="#475569",
            command=self.reset_cari
        )
        tombol_reset_cari.pack(side="left", padx=5)

# FORM DATA STAFF

        frame_form = ctk.CTkFrame(
            self,
            fg_color="white",
            corner_radius=10
        )
        frame_form.pack(fill="x", padx=25, pady=10)

        judul_form = ctk.CTkLabel(
            frame_form,
            text="Form Data Staff",
            font=("Arial", 16, "bold"),
            text_color="#1E293B"
        )
        judul_form.pack(anchor="w", padx=20, pady=(15, 10))

        # ID User
        label_user = ctk.CTkLabel(
            frame_form,
            text="ID User",
            font=("Arial", 13)
        )
        label_user.pack(anchor="w", padx=20, pady=(5, 3))

        self.pilih_user = ctk.CTkComboBox(
            frame_form,
            values=[],
            width=300,
            height=35,
            state="readonly"
        )
        self.pilih_user.pack(anchor="w", padx=20, pady=5)

        # Nama Staff
        label_nama = ctk.CTkLabel(
            frame_form,
            text="Nama Staff",
            font=("Arial", 13)
        )
        label_nama.pack(anchor="w", padx=20, pady=(10, 3))

        self.input_nama = ctk.CTkEntry(
            frame_form,
            placeholder_text="Masukkan nama staff...",
            width=300,
            height=35
        )
        self.input_nama.pack(anchor="w", padx=20, pady=5)

        # Tombol CRUD
        frame_tombol = ctk.CTkFrame(
            frame_form,
            fg_color="transparent"
        )
        frame_tombol.pack(anchor="w", padx=20, pady=15)

        ctk.CTkButton(
            frame_tombol,
            text="Simpan",
            width=100,
            command=self.simpan_data
        ).pack(side="left", padx=(0, 8))

        ctk.CTkButton(
            frame_tombol,
            text="Edit",
            width=100,
            fg_color="#E59A24",
            hover_color="#C47C12",
            command=self.edit_data
        ).pack(side="left", padx=8)

        ctk.CTkButton(
            frame_tombol,
            text="Hapus",
            width=100,
            fg_color="#DC4444",
            hover_color="#B83232",
            command=self.hapus_data
        ).pack(side="left", padx=8)

        ctk.CTkButton(
            frame_tombol,
            text="Refresh",
            width=100,
            fg_color="#64748B",
            hover_color="#475569",
            command=self.reset_form
        ).pack(side="left", padx=8)

# TABEL DATA STAFF

        frame_tabel = ctk.CTkFrame(
            self,
            fg_color="white",
            corner_radius=10
        )
        frame_tabel.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=(10, 20)
        )

        judul_tabel = ctk.CTkLabel(
            frame_tabel,
            text="Daftar Data Staff",
            font=("Arial", 16, "bold"),
            text_color="#1E293B"
        )
        judul_tabel.pack(anchor="w", padx=20, pady=15)

        frame_tree = ctk.CTkFrame(
            frame_tabel,
            fg_color="white"
        )
        frame_tree.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=(0, 15)
        )

        kolom = (
            "id_staff",
            "id_user",
            "nama"
        )

        self.tabel = ttk.Treeview(
            frame_tree,
            columns=kolom,
            show="headings"
        )

        self.tabel.heading(
            "id_staff",
            text="ID Staff"
        )
        self.tabel.heading(
            "id_user",
            text="ID User"
        )
        self.tabel.heading(
            "nama",
            text="Nama Staff"
        )

        self.tabel.column(
            "id_staff",
            width=120,
            anchor="center"
        )
        self.tabel.column(
            "id_user",
            width=120,
            anchor="center"
        )
        self.tabel.column(
            "nama",
            width=250,
            anchor="w"
        )

        scrollbar = ttk.Scrollbar(
            frame_tree,
            orient="vertical",
            command=self.tabel.yview
        )

        self.tabel.configure(
            yscrollcommand=scrollbar.set
        )

        self.tabel.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        self.tabel.bind(
            "<<TreeviewSelect>>",
            self.pilih_data
        )

        # Memuat pilihan ID User
        self.load_user()

# MEMUAT PILIHAN ID USER

    def load_user(self):

        try:
            data_user = ambil_user_staff()

            daftar_user = [
                str(data[0]) for data in data_user
            ]

            self.pilih_user.configure(
                values=daftar_user
            )

            if daftar_user:
                self.pilih_user.set(daftar_user[0])
            else:
                self.pilih_user.set("")

        except Exception as e:
            messagebox.showerror(
                "Gagal",
                f"Tidak dapat memuat data user:\n{e}"
            )

# MENAMPILKAN DATA STAFF

    def load_data(self):

        try:
            keyword = self.input_cari.get().strip()

            data_staff = tampilkan_semua_staff(keyword)

            # Menghapus isi tabel sebelumnya
            for item in self.tabel.get_children():
                self.tabel.delete(item)

            # Memasukkan data ke tabel
            for data in data_staff:
                self.tabel.insert(
                    "",
                    "end",
                    values=data
                )

            self.label_total.configure(
                text=f"Total Staff: {len(data_staff)}"
            )

        except Exception as e:
            messagebox.showerror(
                "Gagal",
                f"Tidak dapat menampilkan data staff:\n{e}"
            )

# MEMILIH DATA DARI TABEL

    def pilih_data(self, event):

        pilihan = self.tabel.selection()

        if not pilihan:
            return

        data = self.tabel.item(pilihan[0])["values"]

        self.id_staff_terpilih = data[0]

        self.pilih_user.set(str(data[1]))

        self.input_nama.delete(0, "end")
        self.input_nama.insert(0, data[2])

# MENAMBAH DATA STAFF
  

    def simpan_data(self):

        id_user = self.pilih_user.get().strip()
        nama = self.input_nama.get().strip()

        if id_user == "" or nama == "":
            messagebox.showwarning(
                "Peringatan",
                "ID User dan Nama Staff harus diisi!"
            )
            return

        try:
            tambah_staff(id_user, nama)

            messagebox.showinfo(
                "Berhasil",
                "Data staff berhasil ditambahkan!"
            )

            self.reset_form()
            self.load_data()
            self.load_user()

        except Exception as e:
            messagebox.showerror(
                "Gagal",
                f"Data staff gagal ditambahkan:\n{e}"
            )

    # MENGUBAH DATA STAFF

    def edit_data(self):

        if self.id_staff_terpilih is None:
            messagebox.showwarning(
                "Peringatan",
                "Pilih data staff yang ingin diubah!"
            )
            return

        id_user = self.pilih_user.get().strip()
        nama = self.input_nama.get().strip()

        if id_user == "" or nama == "":
            messagebox.showwarning(
                "Peringatan",
                "ID User dan Nama Staff harus diisi!"
            )
            return

        try:
            berhasil = ubah_staff(
                self.id_staff_terpilih,
                id_user,
                nama
            )

            if berhasil:
                messagebox.showinfo(
                    "Berhasil",
                    "Data staff berhasil diubah!"
                )
            else:
                messagebox.showwarning(
                    "Peringatan",
                    "Data staff tidak ditemukan."
                )

            self.reset_form()
            self.load_data()
            self.load_user()

        except Exception as e:
            messagebox.showerror(
                "Gagal",
                f"Data staff gagal diubah:\n{e}"
            )

    # MENGHAPUS DATA STAFF

    def hapus_data(self):

        if self.id_staff_terpilih is None:
            messagebox.showwarning(
                "Peringatan",
                "Pilih data staff yang ingin dihapus!"
            )
            return

        konfirmasi = messagebox.askyesno(
            "Konfirmasi",
            "Apakah kamu yakin ingin menghapus data staff ini?"
        )

        if not konfirmasi:
            return

        try:
            berhasil = hapus_staff(
                self.id_staff_terpilih
            )

            if berhasil:
                messagebox.showinfo(
                    "Berhasil",
                    "Data staff berhasil dihapus!"
                )
            else:
                messagebox.showwarning(
                    "Peringatan",
                    "Data staff tidak ditemukan."
                )

            self.reset_form()
            self.load_data()
            self.load_user()

        except Exception as e:
            messagebox.showerror(
                "Gagal",
                f"Data staff gagal dihapus:\n{e}"
            )

    # MEMBERSIHKAN FORM

    def reset_form(self):

        self.id_staff_terpilih = None

        self.pilih_user.set("")

        self.input_nama.delete(0, "end")

        for item in self.tabel.selection():
            self.tabel.selection_remove(item)

    # RESET PENCARIAN

    def reset_cari(self):

        self.input_cari.delete(0, "end")

        self.load_data()