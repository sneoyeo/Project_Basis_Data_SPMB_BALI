import customtkinter as ctk
from tkinter import messagebox
from PIL import Image, ImageDraw
import os

from controller.loginController import cek_login
from views.dashboard import DashboardPage

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

class LoginPage(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Login SPMB Bali")
        self.geometry("900x550")
        self.resizable(False, False)
        self.configure(fg_color="white")

# PANEL KIRI

        self.panel_kiri = ctk.CTkFrame(
            self,
            width=400,
            height=550,
            fg_color="#142D4E",
            corner_radius=0
        )
        self.panel_kiri.place(x=0, y=0)

# LOGO BULAT

        lokasi_logo = os.path.join(
            os.path.dirname(os.path.dirname(__file__)),
            "assets",
            "logo_spmb.png"
        )

        gambar_logo = Image.open(lokasi_logo).convert("RGBA")

# Potong gambar menjadi persegi

        ukuran = min(gambar_logo.size)

        kiri = (gambar_logo.width - ukuran) // 2
        atas = (gambar_logo.height - ukuran) // 2

        gambar_logo = gambar_logo.crop((
            kiri,
            atas,
            kiri + ukuran,
            atas + ukuran
        ))

# Buat mask lingkaran

        mask = Image.new("L", (ukuran, ukuran), 0)
        draw = ImageDraw.Draw(mask)

        draw.ellipse(
            (0, 0, ukuran - 1, ukuran - 1),
            fill=255
        )

        gambar_logo.putalpha(mask)

        self.logo_image = ctk.CTkImage(
            light_image=gambar_logo,
            dark_image=gambar_logo,
            size=(110, 110)
        )

        self.label_logo = ctk.CTkLabel(
            self.panel_kiri,
            image=self.logo_image,
            text=""
        )
        self.label_logo.place(
            relx=0.5,
            rely=0.22,
            anchor="center"
        )

# Judul aplikasi
        self.judul = ctk.CTkLabel(
            self.panel_kiri,
            text="SPMB BALI",
            font=("Arial", 28, "bold"),
            text_color="white"
        )
        self.judul.place(
            relx=0.5,
            rely=0.42,
            anchor="center"
        )

# Deskripsi

        self.deskripsi = ctk.CTkLabel(
            self.panel_kiri,
            text="Sistem Penerimaan Murid Baru\nProvinsi Bali",
            font=("Arial", 15),
            text_color="#DCE6F1",
            justify="center"
        )
        self.deskripsi.place(
            relx=0.5,
            rely=0.51,
            anchor="center"
        )

# Garis dekorasi

        self.garis = ctk.CTkFrame(
            self.panel_kiri,
            width=80,
            height=3,
            fg_color="#FFFFFF",
            corner_radius=5
        )
        self.garis.place(
            relx=0.5,
            rely=0.61,
            anchor="center"
        )

# PANEL KANAN

        self.panel_kanan = ctk.CTkFrame(
            self,
            width=500,
            height=550,
            fg_color="white",
            corner_radius=0
        )
        self.panel_kanan.place(x=400, y=0)

    # Judul login
        self.label_login = ctk.CTkLabel(
            self.panel_kanan,
            text="Selamat Datang",
            font=("Arial", 28, "bold"),
            text_color="#142D4E"
        )
        self.label_login.place(
            x=100,
            y=110
        )

    # Deskripsi login
        self.label_petunjuk = ctk.CTkLabel(
            self.panel_kanan,
            text="Silakan masuk ke akun Anda",
            font=("Arial", 14),
            text_color="gray"
        )
        self.label_petunjuk.place(
            x=103,
            y=155
        )

    # Input username
        self.label_username = ctk.CTkLabel(
            self.panel_kanan,
            text="Username",
            font=("Arial", 14, "bold"),
            text_color="#142D4E"
        )
        self.label_username.place(
            x=100,
            y=210
        )

        self.entry_username = ctk.CTkEntry(
            self.panel_kanan,
            width=300,
            height=40,
            placeholder_text="Masukkan username",
            corner_radius=8
        )
        self.entry_username.place(
            x=100,
            y=240
        )

    # Input password
        self.label_password = ctk.CTkLabel(
            self.panel_kanan,
            text="Password",
            font=("Arial", 14, "bold"),
            text_color="#142D4E"
        )
        self.label_password.place(
            x=100,
            y=305
        )

        self.entry_password = ctk.CTkEntry(
            self.panel_kanan,
            width=300,
            height=40,
            placeholder_text="Masukkan password",
            show="*",
            corner_radius=8
        )
        self.entry_password.place(
            x=100,
            y=335
        )

    # Tombol login
        self.tombol_login = ctk.CTkButton(
            self.panel_kanan,
            text="LOGIN",
            width=300,
            height=42,
            fg_color="#142D4E",
            hover_color="#244B73",
            corner_radius=8,
            font=("Arial", 14, "bold"),
            command=self.login
        )
        self.tombol_login.place(
            x=100,
            y=410
        )

    # Keterangan bawah
        self.footer = ctk.CTkLabel(
            self.panel_kanan,
            text="SPMB Bali | Tahun Ajaran 2026/2027",
            font=("Arial", 11),
            text_color="gray"
        )
        self.footer.place(
            relx=0.5,
            y=490,
            anchor="center"
        )

    # FUNGSI LOGIN

    def login(self):
        username = self.entry_username.get().strip()
        password = self.entry_password.get()

        if username == "" or password == "":
            messagebox.showwarning(
                "Peringatan",
                "Username dan password harus diisi!"
            )
            return

        try:
            hasil = cek_login(username, password)

            if not hasil["status"]:
                messagebox.showerror(
                    "Login Gagal",
                    hasil["pesan"]
                )
                return

            messagebox.showinfo(
                "Login Berhasil",
                f"Selamat datang, {hasil['data']['Username']}!"
            )

            dashboard = DashboardPage(self)

            dashboard.protocol(
                "WM_DELETE_WINDOW",
                lambda: self.tutup_aplikasi(dashboard)
            )

            self.withdraw()

        except Exception as e:
            messagebox.showerror(
                "Error",
                f"Terjadi kesalahan: {e}"
            )
            print("Error Login:", e)

    def tutup_aplikasi(self, dashboard):
        dashboard.destroy()
        self.destroy()
