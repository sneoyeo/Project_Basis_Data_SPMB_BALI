import customtkinter as ctk
from tkinter import ttk, messagebox

from controller.jalurController import (
    tampilkan_semua_jalur,
    tambah_jalur,
    ubah_jalur,
    hapus_jalur
)


class JalurPage(ctk.CTkFrame):

    def __init__(self, parent):
        super().__init__(parent, fg_color="#F5F7FB")

        self.pack_propagate(False)

        self.buat_tampilan()
        self.load_data()

    def buat_tampilan(self):
        # Judul halaman
        ctk.CTkLabel(
            self,
            text="Data Jalur",
            font=("Arial", 26, "bold"),
            text_color="#172B4D"
        ).pack(anchor="w", padx=30, pady=(25, 5))

        ctk.CTkLabel(
            self,
            text="Kelola informasi jalur pendaftaran SPMB",
            font=("Arial", 13),
            text_color="#64748B"
        ).pack(anchor="w", padx=30, pady=(0, 20))

        # Statistik
        self.kartu_total = ctk.CTkFrame(
            self, fg_color="white", corner_radius=12
        )
        self.kartu_total.pack(fill="x", padx=30, pady=5)

        ctk.CTkLabel(
            self.kartu_total,
            text="TOTAL JALUR",
            font=("Arial", 12, "bold"),
            text_color="#64748B"
        ).pack(anchor="w", padx=20, pady=(15, 5))

        self.label_total = ctk.CTkLabel(
            self.kartu_total,
            text="0",
            font=("Arial", 25, "bold"),
            text_color="#172B4D"
        )
        self.label_total.pack(anchor="w", padx=20, pady=(0, 15))

        # Area pencarian
        area_cari = ctk.CTkFrame(self, fg_color="transparent")
        area_cari.pack(fill="x", padx=30, pady=15)

        self.input_cari = ctk.CTkEntry(
            area_cari,
            placeholder_text="Cari ID atau nama jalur...",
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

        # Form input
        form = ctk.CTkFrame(self, fg_color="white", corner_radius=12)
        form.pack(fill="x", padx=30, pady=5)

        ctk.CTkLabel(
            form,
            text="Form Data Jalur",
            font=("Arial", 16, "bold"),
            text_color="#172B4D"
        ).grid(row=0, column=0, columnspan=4,
               sticky="w", padx=20, pady=15)

        ctk.CTkLabel(
            form, text="ID Jalur", text_color="#334155"
        ).grid(row=1, column=0, sticky="w", padx=20)

        self.input_id = ctk.CTkEntry(
            form, placeholder_text="Contoh: AF01", width=220
        )
        self.input_id.grid(row=2, column=0, padx=20, pady=(5, 15))

        ctk.CTkLabel(
            form, text="Nama Jalur", text_color="#334155"
        ).grid(row=1, column=1, sticky="w", padx=20)

        self.input_nama = ctk.CTkEntry(
            form, placeholder_text="Masukkan nama jalur", width=300
        )
        self.input_nama.grid(row=2, column=1, padx=20, pady=(5, 15))

        tombol = ctk.CTkFrame(form, fg_color="transparent")
        tombol.grid(row=2, column=2, padx=15)

        ctk.CTkButton(
            tombol, text="Simpan", width=90,
            command=self.simpan_data
        ).pack(side="left", padx=3)

        ctk.CTkButton(
            tombol, text="Edit", width=80,
            fg_color="#D97706", hover_color="#B45309",
            command=self.edit_data
        ).pack(side="left", padx=3)

        ctk.CTkButton(
            tombol, text="Hapus", width=80,
            fg_color="#DC2626", hover_color="#B91C1C",
            command=self.hapus_data
        ).pack(side="left", padx=3)

        ctk.CTkButton(
            tombol, text="Refresh", width=90,
            fg_color="#64748B", hover_color="#475569",
            command=self.reset_form
        ).pack(side="left", padx=3)

        # Tabel
        tabel_frame = ctk.CTkFrame(self, fg_color="white", corner_radius=12)
        tabel_frame.pack(fill="both", expand=True, padx=30, pady=15)

        ctk.CTkLabel(
            tabel_frame,
            text="Daftar Jalur Pendaftaran",
            font=("Arial", 16, "bold"),
            text_color="#172B4D"
        ).pack(anchor="w", padx=20, pady=15)

        kolom = ("id", "nama")

        self.tabel = ttk.Treeview(
            tabel_frame,
            columns=kolom,
            show="headings",
            height=10
        )

        self.tabel.heading("id", text="ID Jalur")
        self.tabel.heading("nama", text="Nama Jalur")

        self.tabel.column("id", width=150, anchor="center")
        self.tabel.column("nama", width=400, anchor="w")

        self.tabel.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        self.tabel.bind("<<TreeviewSelect>>", self.pilih_data)

    
    def load_data(self):
        try:
            for item in self.tabel.get_children():
                self.tabel.delete(item)

            cari = self.input_cari.get().strip()

            data = tampilkan_semua_jalur(cari)

            for row in data:
                self.tabel.insert("", "end", values=row)

            self.label_total.configure(text=str(len(data)))

        except Exception as e:
            messagebox.showerror(
                "Error",
                f"Gagal mengambil data: {e}"
            )

    def pilih_data(self, event):
        pilihan = self.tabel.selection()

        if pilihan:
            data = self.tabel.item(pilihan[0], "values")

            self.input_id.delete(0, "end")
            self.input_id.insert(0, data[0])

            self.input_nama.delete(0, "end")
            self.input_nama.insert(0, data[1])

            self.input_id.configure(state="disabled")

    
    def simpan_data(self):
        id_jalur = self.input_id.get().strip()
        nama = self.input_nama.get().strip()

        if not id_jalur or not nama:
            messagebox.showwarning(
                "Peringatan",
                "Semua data harus diisi."
            )
            return

        try:
            tambah_jalur(id_jalur, nama)

            messagebox.showinfo(
                "Berhasil",
                "Data jalur berhasil ditambahkan."
            )

            self.reset_form()
            self.load_data()

        except Exception as e:
            messagebox.showerror(
                "Error",
                f"Gagal menyimpan data: {e}"
            )

    
    def edit_data(self):
        id_jalur = self.input_id.get().strip()
        nama = self.input_nama.get().strip()

        if not id_jalur or not nama:
            messagebox.showwarning(
                "Peringatan",
                "Pilih data yang ingin diedit."
            )
            return

        try:
            ubah_jalur(id_jalur, nama)

            messagebox.showinfo(
                "Berhasil",
                "Data jalur berhasil diperbarui."
            )

            self.reset_form()
            self.load_data()

        except Exception as e:
            messagebox.showerror(
                "Error",
                f"Gagal mengedit data: {e}"
            )

    
    def hapus_data(self):
        id_jalur = self.input_id.get().strip()

        if not id_jalur:
            messagebox.showwarning(
                "Peringatan",
                "Pilih data yang ingin dihapus."
            )
            return

        konfirmasi = messagebox.askyesno(
            "Konfirmasi",
            f"Yakin ingin menghapus jalur {id_jalur}?"
        )

        if not konfirmasi:
            return

        try:
            hapus_jalur(id_jalur)

            messagebox.showinfo(
                "Berhasil",
                "Data jalur berhasil dihapus."
            )

            self.reset_form()
            self.load_data()

        except Exception as e:
            messagebox.showerror(
                "Tidak dapat menghapus",
                f"Data mungkin masih digunakan oleh pendaftaran.\n\n{e}"
            )

    def reset_form(self):
        self.input_id.configure(state="normal")
        self.input_id.delete(0, "end")
        self.input_nama.delete(0, "end")

        for item in self.tabel.selection():
            self.tabel.selection_remove(item)

    def reset_cari(self):
        self.input_cari.delete(0, "end")
        self.load_data()