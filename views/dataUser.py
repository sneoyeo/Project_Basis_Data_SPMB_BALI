import customtkinter as ctk
from tkinter import ttk, messagebox

from controller.userController import (
    tampilkan_semua_user,
    tambah_user,
    ubah_user,
    hapus_user
)


class UserPage(ctk.CTkFrame):

    def __init__(self, parent):
        super().__init__(parent, fg_color="#F5F7FB")

        self.id_user_terpilih = None

        self.buat_tampilan()
        self.load_data()

# MEMBUAT TAMPILAN


    def buat_tampilan(self):

        ctk.CTkLabel(
            self,
            text="Data User",
            font=("Arial", 26, "bold"),
            text_color="#172B4D"
        ).pack(anchor="w", padx=30, pady=(25, 5))

        ctk.CTkLabel(
            self,
            text="Kelola akun pengguna aplikasi SPMB Bali",
            font=("Arial", 13),
            text_color="#64748B"
        ).pack(anchor="w", padx=30, pady=(0, 20))

        # Statistik
        area_statistik = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        area_statistik.pack(fill="x", padx=30, pady=5)

        self.buat_kartu(area_statistik, "TOTAL USER", "0", "total")
        self.buat_kartu(area_statistik, "ADMIN", "0", "admin")
        self.buat_kartu(area_statistik, "STAFF", "0", "staff")

        # Pencarian
        area_cari = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        area_cari.pack(fill="x", padx=30, pady=15)

        self.input_cari = ctk.CTkEntry(
            area_cari,
            placeholder_text="Cari username atau role...",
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

        ctk.CTkButton(
            area_cari,
            text="Refresh",
            width=85,
            fg_color="#0F766E",
            hover_color="#115E59",
            command=self.refresh_data
        ).pack(side="left", padx=8)

        # Form
        form = ctk.CTkFrame(
            self,
            fg_color="white",
            corner_radius=12
        )
        form.pack(fill="x", padx=30, pady=5)

        ctk.CTkLabel(
            form,
            text="Form Data User",
            font=("Arial", 16, "bold"),
            text_color="#172B4D"
        ).grid(
            row=0,
            column=0,
            columnspan=4,
            sticky="w",
            padx=20,
            pady=15
        )

        # Username
        ctk.CTkLabel(
            form,
            text="Username",
            text_color="#334155"
        ).grid(row=1, column=0, sticky="w", padx=20)

        self.input_username = ctk.CTkEntry(
            form,
            placeholder_text="Masukkan username",
            width=200
        )
        self.input_username.grid(
            row=2,
            column=0,
            padx=20,
            pady=(5, 15)
        )

        # Password
        ctk.CTkLabel(
            form,
            text="Password",
            text_color="#334155"
        ).grid(row=1, column=1, sticky="w", padx=20)

        self.input_password = ctk.CTkEntry(
            form,
            placeholder_text="Masukkan password",
            show="*",
            width=200
        )
        self.input_password.grid(
            row=2,
            column=1,
            padx=20,
            pady=(5, 15)
        )

        # Role
        ctk.CTkLabel(
            form,
            text="Role",
            text_color="#334155"
        ).grid(row=1, column=2, sticky="w", padx=20)

        self.pilih_role = ctk.CTkComboBox(
            form,
            values=["admin", "staff"],
            width=130,
            state="readonly"
        )
        self.pilih_role.grid(
            row=2,
            column=2,
            padx=20,
            pady=(5, 15)
        )
        self.pilih_role.set("staff")

        # Tombol
        tombol = ctk.CTkFrame(
            form,
            fg_color="transparent"
        )
        tombol.grid(row=2, column=3, padx=10)

        ctk.CTkButton(
            tombol,
            text="Simpan",
            width=85,
            command=self.simpan_data
        ).pack(side="left", padx=3)

        ctk.CTkButton(
            tombol,
            text="Edit",
            width=70,
            fg_color="#D97706",
            hover_color="#B45309",
            command=self.edit_data
        ).pack(side="left", padx=3)

        ctk.CTkButton(
            tombol,
            text="Hapus",
            width=75,
            fg_color="#DC2626",
            hover_color="#B91C1C",
            command=self.hapus_data
        ).pack(side="left", padx=3)

        ctk.CTkButton(
            tombol,
            text="Reset",
            width=90,
            fg_color="#64748B",
            hover_color="#475569",
            command=self.reset_form
        ).pack(side="left", padx=3)

        ctk.CTkLabel(
            form,
            text="Kosongkan password saat edit jika tidak ingin menggantinya.",
            font=("Arial", 11),
            text_color="#64748B"
        ).grid(
            row=3,
            column=0,
            columnspan=4,
            sticky="w",
            padx=20,
            pady=(0, 12)
        )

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
            text="Daftar Pengguna",
            font=("Arial", 16, "bold"),
            text_color="#172B4D"
        ).pack(anchor="w", padx=20, pady=15)

        self.tabel = ttk.Treeview(
            tabel_frame,
            columns=("id", "username", "role"),
            show="headings",
            height=10
        )

        self.tabel.heading("id", text="ID User")
        self.tabel.heading("username", text="Username")
        self.tabel.heading("role", text="Role")

        self.tabel.column("id", width=100, anchor="center")
        self.tabel.column("username", width=250, anchor="w")
        self.tabel.column("role", width=150, anchor="center")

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

# MEMBUAT KARTU STATISTIK

    def buat_kartu(self, parent, judul, nilai, jenis):

        kartu = ctk.CTkFrame(
            parent,
            fg_color="white",
            corner_radius=12
        )
        kartu.pack(
            side="left",
            fill="x",
            expand=True,
            padx=5
        )

        ctk.CTkLabel(
            kartu,
            text=judul,
            font=("Arial", 11, "bold"),
            text_color="#64748B"
        ).pack(anchor="w", padx=15, pady=(12, 3))

        label = ctk.CTkLabel(
            kartu,
            text=nilai,
            font=("Arial", 23, "bold"),
            text_color="#172B4D"
        )
        label.pack(anchor="w", padx=15, pady=(0, 12))

        setattr(self, f"label_{jenis}", label)

    # MENAMPILKAN DATA USER
  
    def load_data(self):

        try:
            cari = self.input_cari.get().strip()
            data = tampilkan_semua_user(cari)

            for item in self.tabel.get_children():
                self.tabel.delete(item)

            for row in data:
                self.tabel.insert("", "end", values=row)

            jumlah_admin = sum(
                1 for row in data if row[2] == "admin"
            )

            jumlah_staff = sum(
                1 for row in data if row[2] == "staff"
            )

            self.label_total.configure(text=str(len(data)))
            self.label_admin.configure(text=str(jumlah_admin))
            self.label_staff.configure(text=str(jumlah_staff))

        except Exception as e:
            messagebox.showerror(
                "Error",
                f"Gagal mengambil data user:\n{e}"
            )

    # MEMILIH DATA DARI TABEL

    def pilih_data(self, event):

        pilihan = self.tabel.selection()

        if not pilihan:
            return

        data = self.tabel.item(pilihan[0], "values")

        self.id_user_terpilih = data[0]

        self.input_username.delete(0, "end")
        self.input_username.insert(0, data[1])

        self.input_password.delete(0, "end")
        self.pilih_role.set(data[2])

    # MENAMBAHKAN USER

    def simpan_data(self):

        username = self.input_username.get().strip()
        password = self.input_password.get()
        role = self.pilih_role.get()

        if not username or not password or not role:
            messagebox.showwarning(
                "Peringatan",
                "Username, password, dan role harus diisi."
            )
            return

        try:
            tambah_user(username, password, role)

            messagebox.showinfo(
                "Berhasil",
                "Akun user berhasil ditambahkan."
            )

            self.reset_form()
            self.load_data()

        except Exception as e:
            messagebox.showerror(
                "Error",
                f"Gagal menambahkan user:\n{e}"
            )

    # MENGUBAH DATA USER

    def edit_data(self):

        if self.id_user_terpilih is None:
            messagebox.showwarning(
                "Peringatan",
                "Pilih akun yang ingin diedit."
            )
            return

        username = self.input_username.get().strip()
        password = self.input_password.get()
        role = self.pilih_role.get()

        if not username or not role:
            messagebox.showwarning(
                "Peringatan",
                "Username dan role harus diisi."
            )
            return

        try:
            berhasil = ubah_user(
                self.id_user_terpilih,
                username,
                password,
                role
            )

            if berhasil:
                messagebox.showinfo(
                    "Berhasil",
                    "Data user berhasil diperbarui."
                )
            else:
                messagebox.showwarning(
                    "Peringatan",
                    "Data user tidak ditemukan."
                )

            self.reset_form()
            self.load_data()

        except Exception as e:
            messagebox.showerror(
                "Error",
                f"Gagal mengedit user:\n{e}"
            )

    # MENGHAPUS DATA USER

    def hapus_data(self):

        if self.id_user_terpilih is None:
            messagebox.showwarning(
                "Peringatan",
                "Pilih akun yang ingin dihapus."
            )
            return

        konfirmasi = messagebox.askyesno(
            "Konfirmasi",
            "Yakin ingin menghapus akun user ini?"
        )

        if not konfirmasi:
            return

        try:
            berhasil = hapus_user(self.id_user_terpilih)

            if berhasil:
                messagebox.showinfo(
                    "Berhasil",
                    "Akun user berhasil dihapus."
                )
            else:
                messagebox.showwarning(
                    "Peringatan",
                    "Data user tidak ditemukan."
                )

            self.reset_form()
            self.load_data()

        except Exception as e:
            messagebox.showerror(
                "Tidak dapat menghapus",
                f"Akun mungkin masih terhubung dengan data staff.\n\n{e}"
            )

    # MEMBERSIHKAN FORM

    def reset_form(self):

        self.id_user_terpilih = None

        self.input_username.delete(0, "end")
        self.input_password.delete(0, "end")

        self.pilih_role.set("staff")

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
