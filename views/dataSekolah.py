import customtkinter as ctk
from tkinter import ttk, messagebox

from controller.sekolahController import (
    tampilkan_semua_sekolah,
    tambah_sekolah,
    ubah_sekolah,
    hapus_sekolah
)


class SekolahPage(ctk.CTkFrame):

    def __init__(self, parent):
        super().__init__(parent, fg_color="#F5F7FB")

        self.buat_tampilan()
        self.load_data()

    # MEMBUAT TAMPILAN

    def buat_tampilan(self):

        # Judul
        ctk.CTkLabel(
            self,
            text="Data Sekolah",
            font=("Arial", 26, "bold"),
            text_color="#172B4D"
        ).pack(anchor="w", padx=30, pady=(25, 5))

        ctk.CTkLabel(
            self,
            text="Kelola data sekolah yang tersedia dalam SPMB Bali",
            font=("Arial", 13),
            text_color="#64748B"
        ).pack(anchor="w", padx=30, pady=(0, 20))

        # Statistik
        kartu = ctk.CTkFrame(
            self,
            fg_color="white",
            corner_radius=12
        )
        kartu.pack(fill="x", padx=30, pady=5)

        ctk.CTkLabel(
            kartu,
            text="TOTAL SEKOLAH",
            font=("Arial", 12, "bold"),
            text_color="#64748B"
        ).pack(anchor="w", padx=20, pady=(15, 5))

        self.label_total = ctk.CTkLabel(
            kartu,
            text="0",
            font=("Arial", 25, "bold"),
            text_color="#172B4D"
        )
        self.label_total.pack(anchor="w", padx=20, pady=(0, 15))

        # Pencarian
        area_cari = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        area_cari.pack(fill="x", padx=30, pady=15)

        self.input_cari = ctk.CTkEntry(
            area_cari,
            placeholder_text="Cari ID atau nama sekolah...",
            width=300,
            height=38
        )
        self.input_cari.pack(side="left")

        ctk.CTkButton(
            area_cari,
            text="Cari",
            width=80,
            command=self.load_data
        ).pack(side="left", padx=8)

        ctk.CTkButton(
            area_cari,
            text="Reset",
            width=80,
            fg_color="#64748B",
            hover_color="#475569",
            command=self.reset_cari
        ).pack(side="left")

        # Form
        form = ctk.CTkFrame(
            self,
            fg_color="white",
            corner_radius=12
        )
        form.pack(fill="x", padx=30, pady=5)

        ctk.CTkLabel(
            form,
            text="Form Data Sekolah",
            font=("Arial", 16, "bold"),
            text_color="#172B4D"
        ).grid(
            row=0,
            column=0,
            columnspan=3,
            sticky="w",
            padx=20,
            pady=15
        )

        # ID Sekolah
        ctk.CTkLabel(
            form,
            text="ID Sekolah",
            text_color="#334155"
        ).grid(row=1, column=0, sticky="w", padx=20)

        self.input_id = ctk.CTkEntry(
            form,
            placeholder_text="Contoh: SKU01",
            width=220
        )
        self.input_id.grid(
            row=2,
            column=0,
            padx=20,
            pady=(5, 15)
        )

        # Nama Sekolah
        ctk.CTkLabel(
            form,
            text="Nama Sekolah",
            text_color="#334155"
        ).grid(row=1, column=1, sticky="w", padx=20)

        self.input_nama = ctk.CTkEntry(
            form,
            placeholder_text="Masukkan nama sekolah",
            width=300
        )
        self.input_nama.grid(
            row=2,
            column=1,
            padx=20,
            pady=(5, 15)
        )

        # Tombol
        tombol = ctk.CTkFrame(
            form,
            fg_color="transparent"
        )
        tombol.grid(row=2, column=2, padx=15)

        ctk.CTkButton(
            tombol,
            text="Simpan",
            width=90,
            command=self.simpan_data
        ).pack(side="left", padx=3)

        ctk.CTkButton(
            tombol,
            text="Edit",
            width=80,
            fg_color="#D97706",
            hover_color="#B45309",
            command=self.edit_data
        ).pack(side="left", padx=3)

        ctk.CTkButton(
            tombol,
            text="Hapus",
            width=80,
            fg_color="#DC2626",
            hover_color="#B91C1C",
            command=self.hapus_data
        ).pack(side="left", padx=3)

        ctk.CTkButton(
            tombol,
            text="Refresh",
            width=90,
            fg_color="#64748B",
            hover_color="#475569",
            command=self.refresh_data
        ).pack(side="left", padx=3)

        # Tabel
        tabel_frame = ctk.CTkFrame(
            self,
            fg_color="white",
            corner_radius=12
        )
        tabel_frame.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=15
        )

        ctk.CTkLabel(
            tabel_frame,
            text="Daftar Sekolah",
            font=("Arial", 16, "bold"),
            text_color="#172B4D"
        ).pack(anchor="w", padx=20, pady=15)

        self.tabel = ttk.Treeview(
            tabel_frame,
            columns=("id", "nama"),
            show="headings",
            height=10
        )

        self.tabel.heading("id", text="ID Sekolah")
        self.tabel.heading("nama", text="Nama Sekolah")

        self.tabel.column(
            "id",
            width=150,
            anchor="center"
        )

        self.tabel.column(
            "nama",
            width=450,
            anchor="w"
        )

        self.tabel.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(0, 20)
        )

        self.tabel.bind(
            "<<TreeviewSelect>>",
            self.pilih_data
        )

    # MENAMPILKAN DATA SEKOLAH

    def load_data(self):

        try:
            # Menghapus data lama dari tabel
            for item in self.tabel.get_children():
                self.tabel.delete(item)

            cari = self.input_cari.get().strip()

            data = tampilkan_semua_sekolah(cari)

            # Memasukkan data terbaru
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
                "Error",
                f"Gagal mengambil data sekolah:\n{e}"
            )

    # MEMILIH DATA SEKOLAH

    def pilih_data(self, event):

        pilihan = self.tabel.selection()

        if not pilihan:
            return

        data = self.tabel.item(
            pilihan[0],
            "values"
        )

        self.input_id.configure(state="normal")

        self.input_id.delete(0, "end")
        self.input_id.insert(0, data[0])

        self.input_nama.delete(0, "end")
        self.input_nama.insert(0, data[1])

        self.input_id.configure(state="disabled")

    # MENAMBAHKAN DATA SEKOLAH

    def simpan_data(self):

        id_sekolah = self.input_id.get().strip()
        nama = self.input_nama.get().strip()

        if not id_sekolah or not nama:
            messagebox.showwarning(
                "Peringatan",
                "Semua data harus diisi."
            )
            return

        try:
            tambah_sekolah(
                id_sekolah,
                nama
            )

            messagebox.showinfo(
                "Berhasil",
                "Data sekolah berhasil ditambahkan."
            )

            self.reset_form()
            self.load_data()

        except Exception as e:
            messagebox.showerror(
                "Error",
                f"Gagal menyimpan data:\n{e}"
            )

    # MENGUBAH DATA SEKOLAH

    def edit_data(self):

        id_sekolah = self.input_id.get().strip()
        nama = self.input_nama.get().strip()

        if not id_sekolah or not nama:
            messagebox.showwarning(
                "Peringatan",
                "Pilih data yang ingin diedit."
            )
            return

        try:
            berhasil = ubah_sekolah(
                id_sekolah,
                nama
            )

            if berhasil:
                messagebox.showinfo(
                    "Berhasil",
                    "Data sekolah berhasil diperbarui."
                )
            else:
                messagebox.showwarning(
                    "Peringatan",
                    "Data sekolah tidak ditemukan."
                )

            self.reset_form()
            self.load_data()

        except Exception as e:
            messagebox.showerror(
                "Error",
                f"Gagal mengedit data:\n{e}"
            )

    # MENGHAPUS DATA SEKOLAH

    def hapus_data(self):

        id_sekolah = self.input_id.get().strip()

        if not id_sekolah:
            messagebox.showwarning(
                "Peringatan",
                "Pilih data yang ingin dihapus."
            )
            return

        konfirmasi = messagebox.askyesno(
            "Konfirmasi",
            f"Yakin ingin menghapus sekolah {id_sekolah}?"
        )

        if not konfirmasi:
            return

        try:
            berhasil = hapus_sekolah(id_sekolah)

            if berhasil:
                messagebox.showinfo(
                    "Berhasil",
                    "Data sekolah berhasil dihapus."
                )
            else:
                messagebox.showwarning(
                    "Peringatan",
                    "Data sekolah tidak ditemukan."
                )

            self.reset_form()
            self.load_data()

        except Exception as e:
            messagebox.showerror(
                "Tidak dapat menghapus",
                f"Sekolah mungkin masih digunakan dalam pilihan pendaftaran.\n\n{e}"
            )

    # RESET FORM

    def reset_form(self):

        self.input_id.configure(state="normal")

        self.input_id.delete(0, "end")
        self.input_nama.delete(0, "end")

        for item in self.tabel.selection():
            self.tabel.selection_remove(item)

    # RESET PENCARIAN

    def reset_cari(self):

        self.input_cari.delete(0, "end")
        self.load_data()

    # REFRESH DATA

    def refresh_data(self):

        self.reset_form()
        self.input_cari.delete(0, "end")
        self.load_data()
