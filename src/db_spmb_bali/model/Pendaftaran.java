/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package db_spmb_bali.model;

import java.sql.Date;
import java.math.BigDecimal;
/**
 *
 * @author ASUS
 */
    public class Pendaftaran {
        private String noPendaftaran;
        private String nisn;
        private String nama;
        private String idJalur;
        private String jalur;
        private BigDecimal nilaiAkhir;
        private String tanggal;
        private String tahunAjaran;
        private int jumlah;

        public Pendaftaran() {
        }

    public Pendaftaran(String noPendaftaran, String nisn,
                           String nama, String idJalur, String jalur,
                           BigDecimal nilaiAkhir, String tanggal,
                           String tahunAjaran, int jumlah) {
            this.noPendaftaran = noPendaftaran;
            this.nisn = nisn;
            this.nama = nama;
            this.idJalur = idJalur;
            this.jalur = jalur;
            this.nilaiAkhir = nilaiAkhir;
            this.tanggal = tanggal;
            this.tahunAjaran = tahunAjaran;
            this.jumlah = jumlah;
        }

        public String getNoPendaftaran() {
            return noPendaftaran;
        }

        public void setNoPendaftaran(String noPendaftaran) {
            this.noPendaftaran = noPendaftaran;
        }

        public String getNisn() {
            return nisn;
        }

        public void setNisn(String nisn) {
            this.nisn = nisn;
        }

        public String getNama() {
            return nama;
        }

        public void setNama(String nama) {
            this.nama = nama;
        }

        public String getIdJalur() {
            return idJalur;
        }

        public void setIdJalur(String idJalur) {
            this.idJalur = idJalur;
        }

        public String getJalur() {
            return jalur;
        }

        public void setJalur(String jalur) {
            this.jalur = jalur;
        }

        public BigDecimal getNilaiAkhir() {
            return nilaiAkhir;
        }

        public void setNilaiAkhir(BigDecimal nilaiAkhir) {
            this.nilaiAkhir = nilaiAkhir;
        }

        public String getTanggal() {
            return tanggal;
        }

        public void setTanggal(String tanggal) {
            this.tanggal = tanggal;
        }

        public String getTahunAjaran() {
            return tahunAjaran;
        }

        public void setTahunAjaran(String tahunAjaran) {
            this.tahunAjaran = tahunAjaran;
        }

        public int getJumlah() {
            return jumlah;
        }

        public void setJumlah(int jumlah) {
            this.jumlah = jumlah;
        }
}
