/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package db_spmb_bali.model;

import java.sql.Date;

/**
 *
 * @author ASUS
 */
public class PilihanSekolah {
    private String noPendaftaran;
    private String idSekolah;
    private String namaSiswa;
    private String namaSekolah;
    private String statusPenerimaan;
    private Integer idStaff;
    private String tanggalVerifikasi;

    public PilihanSekolah() {
    }

    public PilihanSekolah(String noPendaftaran, String idSekolah,
                      String namaSiswa, String namaSekolah,
                      String statusPenerimaan, Integer idStaff,
                      String tanggalVerifikasi) {

        this.noPendaftaran = noPendaftaran;
        this.idSekolah = idSekolah;
        this.namaSiswa = namaSiswa;
        this.namaSekolah = namaSekolah;
        this.statusPenerimaan = statusPenerimaan;
        this.idStaff = idStaff;
        this.tanggalVerifikasi = tanggalVerifikasi;
}

    public String getNoPendaftaran() {
        return noPendaftaran;
    }

    public void setNoPendaftaran(String noPendaftaran) {
        this.noPendaftaran = noPendaftaran;
    }

    public String getIdSekolah() {
        return idSekolah;
    }

    public void setIdSekolah(String idSekolah) {
        this.idSekolah = idSekolah;
    }

    public String getStatusPenerimaan() {
        return statusPenerimaan;
    }

    public void setStatusPenerimaan(String statusPenerimaan) {
        this.statusPenerimaan = statusPenerimaan;
    }

    public int getIdStaff() {
        return idStaff;
    }

    public void setIdStaff(int idStaff) {
        this.idStaff = idStaff;
    }

    public String getTanggalVerifikasi() {
        return tanggalVerifikasi;
    }

    public void setTanggalVerifikasi(String tanggalVerifikasi) {
        this.tanggalVerifikasi = tanggalVerifikasi;
    }
}
