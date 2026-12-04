import customtkinter as ctk
from tkinter import ttk, messagebox

from controller.siswaController import (
    tampilkan_semua_siswa,
    tambah_siswa,
    ubah_siswa,
    hapus_siswa,
    cari_siswa,
    hitung_siswa
)

class SiswaPage(ctk.CTkFrame):

    def __init__(self, master):
        super().__init__(
            master,
            fg_color="#F4F6FA",
            corner_radius=0
        )

        self.navy = "#172B4D"
        self.gray = "#64748B"
        self.selected_nisn = None

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(2, weight=1)

        self.buat_tampilan()
        self.load_data()

    # TAMPILAN UTAMA

    def buat_tampilan(self):

        # Header
        header = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        header.grid(
            row=0,
            column=0,
            sticky="ew",
            padx=25,
            pady=(25, 15)
        )

        ctk.CTkLabel(
            header,
            text="Data Siswa",
            font=("Arial", 27, "bold"),
            text_color=self.navy
        ).pack(anchor="w")

        ctk.CTkLabel(
            header,
            text="Kelola informasi data calon siswa SPMB Bali",
            font=("Arial", 12),
            text_color=self.gray
        ).pack(anchor="w", pady=(4, 0))

        # Kartu jumlah siswa
        kartu = ctk.CTkFrame(
            self,
            fg_color="white",
            corner_radius=12,
            border_width=1,
            border_color="#E2E8F0"
        )

        kartu.grid(
            row=1,
            column=0,
            sticky="ew",
            padx=25,
            pady=10
        )

        ctk.CTkLabel(
            kartu,
            text="Total Data Siswa",
            font=("Arial", 13),
            text_color=self.gray
        ).pack(
            anchor="w",
            padx=18,
            pady=(12, 3)
        )

        self.label_total = ctk.CTkLabel(
            kartu,
            text="0",
            font=("Arial", 25, "bold"),
            text_color=self.navy
        )

        self.label_total.pack(
            anchor="w",
            padx=18,
            pady=(0, 12)
        )

        # Area isi
        isi = ctk.CTkFrame(
            self,
            fg_color="white",
            corner_radius=12,
            border_width=1,
            border_color="#E2E8F0"
        )

        isi.grid(
            row=2,
            column=0,
            sticky="nsew",
            padx=25,
            pady=(5, 25)
        )

        isi.grid_columnconfigure(0, weight=1)
        isi.grid_rowconfigure(2, weight=1)

        # Judul tabel
        ctk.CTkLabel(
            isi,
            text="Daftar Siswa",
            font=("Arial", 17, "bold"),
            text_color=self.navy
        ).grid(
            row=0,
            column=0,
            sticky="w",
            padx=18,
            pady=(18, 10)
        )

        # Pencarian
        pencarian = ctk.CTkFrame(
            isi,
            fg_color="transparent"
        )

        pencarian.grid(
            row=1,
            column=0,
            sticky="ew",
            padx=18,
            pady=8
        )

        self.entry_cari = ctk.CTkEntry(
            pencarian,
            placeholder_text="Cari NISN atau nama siswa...",
            height=38,
            width=260
        )

        self.entry_cari.pack(
            side="left",
            padx=(0, 8)
        )

        self.entry_cari.bind(
            "<Return>",
            lambda event: self.load_data()
        )

        ctk.CTkButton(
            pencarian,
            text="Cari",
            width=75,
            height=38,
            fg_color=self.navy,
            command=self.load_data
        ).pack(side="left", padx=3)

        ctk.CTkButton(
            pencarian,
            text="Refresh",
            width=85,
            height=38,
            fg_color="#64748B",
            hover_color="#475569",
            command=self.refresh_data
        ).pack(side="left", padx=3)

        ctk.CTkButton(
            pencarian,
            text="+ Tambah Siswa",
            width=130,
            height=38,
            fg_color="#27845C",
            hover_color="#206B4A",
            command=self.reset_form
        ).pack(side="right", padx=3)

        # Tabel
        frame_tabel = ctk.CTkFrame(
            isi,
            fg_color="white"
        )

        frame_tabel.grid(
            row=2,
            column=0,
            sticky="nsew",
            padx=18,
            pady=8
        )

        frame_tabel.grid_columnconfigure(0, weight=1)
        frame_tabel.grid_rowconfigure(0, weight=1)

        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Siswa.Treeview",
            background="white",
            foreground="#334155",
            fieldbackground="white",
            rowheight=35,
            font=("Arial", 10)
        )

        style.configure(
            "Siswa.Treeview.Heading",
            background="#E8EEF5",
            foreground=self.navy,
            font=("Arial", 10, "bold")
        )

        self.tabel = ttk.Treeview(
            frame_tabel,
            columns=("nisn", "nama"),
            show="headings",
            style="Siswa.Treeview"
        )

        self.tabel.heading(
            "nisn",
            text="NISN"
        )

        self.tabel.heading(
            "nama",
            text="Nama Siswa"
        )

        self.tabel.column(
            "nisn",
            width=180,
            anchor="center"
        )

        self.tabel.column(
            "nama",
            width=400,
            anchor="w"
        )

        scrollbar = ttk.Scrollbar(
            frame_tabel,
            orient="vertical",
            command=self.tabel.yview
        )

        self.tabel.configure(
            yscrollcommand=scrollbar.set
        )

        self.tabel.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        scrollbar.grid(
            row=0,
            column=1,
            sticky="ns"
        )

        self.tabel.bind(
            "<<TreeviewSelect>>",
            self.pilih_siswa
        )

        # Form tambah dan edit
        self.buat_form(isi)

    # FORM SISWA

    def buat_form(self, parent):

        form = ctk.CTkFrame(
            parent,
            fg_color="#F4F6FA",
            corner_radius=10
        )

        form.grid(
            row=3,
            column=0,
            sticky="ew",
            padx=18,
            pady=15
        )

        ctk.CTkLabel(
            form,
            text="Form Data Siswa",
            font=("Arial", 15, "bold"),
            text_color=self.navy
        ).grid(
            row=0,
            column=0,
            columnspan=4,
            sticky="w",
            padx=15,
            pady=(12, 8)
        )

        ctk.CTkLabel(
            form,
            text="NISN",
            text_color=self.navy
        ).grid(
            row=1,
            column=0,
            padx=15,
            pady=5,
            sticky="w"
        )

        self.entry_nisn = ctk.CTkEntry(
            form,
            placeholder_text="Masukkan NISN",
            width=220,
            height=36
        )

        self.entry_nisn.grid(
            row=2,
            column=0,
            padx=15,
            pady=(0, 12),
            sticky="w"
        )

        ctk.CTkLabel(
            form,
            text="Nama Siswa",
            text_color=self.navy
        ).grid(
            row=1,
            column=1,
            padx=15,
            pady=5,
            sticky="w"
        )

        self.entry_nama = ctk.CTkEntry(
            form,
            placeholder_text="Masukkan nama siswa",
            width=280,
            height=36
        )

        self.entry_nama.grid(
            row=2,
            column=1,
            padx=15,
            pady=(0, 12),
            sticky="w"
        )

        tombol = ctk.CTkFrame(
            form,
            fg_color="transparent"
        )

        tombol.grid(
            row=2,
            column=2,
            padx=10,
            pady=(0, 12)
        )

        ctk.CTkButton(
            tombol,
            text="Simpan",
            width=90,
            height=36,
            fg_color="#27845C",
            hover_color="#206B4A",
            command=self.simpan_siswa
        ).pack(side="left", padx=3)

        ctk.CTkButton(
            tombol,
            text="Edit",
            width=75,
            height=36,
            fg_color="#426A96",
            hover_color="#345579",
            command=self.edit_siswa
        ).pack(side="left", padx=3)

        ctk.CTkButton(
            tombol,
            text="Hapus",
            width=75,
            height=36,
            fg_color="#B94A48",
            hover_color="#963B39",
            command=self.hapus_siswa
        ).pack(side="left", padx=3)

    # MEMUAT DATA

    def load_data(self):
        try:
            kata_kunci = self.entry_cari.get().strip()

            if kata_kunci:
                data = cari_siswa(kata_kunci)
            else:
                data = tampilkan_semua_siswa()

            for item in self.tabel.get_children():
                self.tabel.delete(item)

            for row in data:
                self.tabel.insert(
                    "",
                    "end",
                    values=(row["NISN"], row["Nama"])
                )

            total = hitung_siswa()
            self.label_total.configure(text=str(total))

        except Exception as e:
            messagebox.showerror(
                "Kesalahan",
                f"Gagal memuat data siswa:\n{e}"
            )
            
    # MEMILIH DATA

    def pilih_siswa(self, event=None):

        pilihan = self.tabel.selection()

        if not pilihan:
            return

        data = self.tabel.item(
            pilihan[0],
            "values"
        )

        self.selected_nisn = data[0]

        self.entry_nisn.configure(
            state="normal"
        )

        self.entry_nisn.delete(0, "end")
        self.entry_nisn.insert(0, data[0])

        self.entry_nisn.configure(
            state="disabled"
        )

        self.entry_nama.delete(0, "end")
        self.entry_nama.insert(0, data[1])

    # TAMBAH SISWA

    def simpan_siswa(self):

        nisn = self.entry_nisn.get().strip()
        nama = self.entry_nama.get().strip()

        if not nisn or not nama:
            messagebox.showwarning(
                "Peringatan",
                "NISN dan nama siswa harus diisi."
            )
            return

        if len(nisn) > 10:
            messagebox.showwarning(
                "Peringatan",
                "NISN maksimal 10 karakter."
            )
            return

        if self.selected_nisn is not None:
            messagebox.showwarning(
                "Peringatan",
                "Klik Tambah Siswa terlebih dahulu."
            )
            return

        try:
            tambah_siswa(nisn, nama)

            messagebox.showinfo(
                "Berhasil",
                "Data siswa berhasil ditambahkan."
            )

            self.reset_form()
            self.load_data()

        except Exception as e:
            messagebox.showerror(
                "Gagal Menyimpan",
                f"Data siswa tidak berhasil disimpan:\n{e}"
            )

        finally:
            if cursor is not None:
                cursor.close()

            conn.close()

    # EDIT SISWA

    def edit_siswa(self):

        if self.selected_nisn is None:
            messagebox.showwarning(
                "Peringatan",
                "Pilih data siswa dari tabel terlebih dahulu."
            )
            return

        nama = self.entry_nama.get().strip()

        if not nama:
            messagebox.showwarning(
                "Peringatan",
                "Nama siswa harus diisi."
            )
            return

        try:
            ubah_siswa(self.selected_nisn, nama)

            messagebox.showinfo(
                "Berhasil",
                "Data siswa berhasil diperbarui."
            )

            self.reset_form()
            self.load_data()

        except Exception as e:
            messagebox.showerror(
                "Gagal Mengedit",
                f"Data siswa tidak berhasil diperbarui:\n{e}"
            )

        finally:

            if cursor is not None:
                cursor.close()

            conn.close()

    # HAPUS SISWA

    def hapus_siswa(self):

        if self.selected_nisn is None:
            messagebox.showwarning(
                "Peringatan",
                "Pilih data siswa yang ingin dihapus."
            )
            return

        konfirmasi = messagebox.askyesno(
            "Konfirmasi Hapus",
            "Yakin ingin menghapus data siswa ini?"
        )

        if not konfirmasi:
            return

        try:
            hapus_siswa(self.selected_nisn)

            messagebox.showinfo(
                "Berhasil",
                "Data siswa berhasil dihapus."
            )

            self.reset_form()
            self.load_data()

        except Exception as e:
            messagebox.showerror(
                "Gagal Menghapus",
                "Data tidak dapat dihapus.\n"
                "Pastikan siswa tidak sedang digunakan "
                "oleh data pendaftaran.\n\n"
                f"Detail: {e}"
            )
        finally:

            if cursor is not None:
                cursor.close()

            conn.close()

    # RESET FORM

    def reset_form(self):

        self.selected_nisn = None

        self.entry_nisn.configure(
            state="normal"
        )

        self.entry_nisn.delete(0, "end")
        self.entry_nama.delete(0, "end")

        for item in self.tabel.selection():
            self.tabel.selection_remove(item)

    # REFRESH

    def refresh_data(self):

        self.entry_cari.delete(0, "end")
        self.reset_form()
        self.load_data()


