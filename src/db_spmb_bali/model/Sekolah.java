/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package db_spmb_bali.model;

/**
 *
 * @author ASUS
 */
public class Sekolah {
     private String idSekolah;
    private String namaSekolah;

    public Sekolah() {
    }

    public Sekolah(String idSekolah, String namaSekolah) {
        this.idSekolah = idSekolah;
        this.namaSekolah = namaSekolah;
    }

    public String getIdSekolah() {
        return idSekolah;
    }

    public void setIdSekolah(String idSekolah) {
        this.idSekolah = idSekolah;
    }

    public String getNamaSekolah() {
        return namaSekolah;
    }

    public void setNamaSekolah(String namaSekolah) {
        this.namaSekolah = namaSekolah;
    }
}
