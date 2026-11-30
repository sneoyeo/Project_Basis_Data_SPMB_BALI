/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package db_spmb_bali.model;

/**
 *
 * @author ASUS
 */
public class Siswa {
    private String nisn;
    private String nama;

    public Siswa() {
    }

    public Siswa(String nisn, String nama, int jumlah) {
    this.nisn = nisn;
    this.nama = nama;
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

}
