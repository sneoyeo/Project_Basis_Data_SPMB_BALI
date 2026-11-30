/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package db_spmb_bali.model;

/**
 *
 * @author ASUS
 */
public class Staff {
    private int idStaff;
    private int idUser;
    private String namaStaff;

    public Staff() {
    }

    public Staff(int idStaff, String namaStaff) {
        this.idStaff = idStaff;
        this.namaStaff = namaStaff;
    }

    public Staff(int idStaff, int idUser, String namaStaff) {
        this.idStaff = idStaff;
        this.idUser = idUser;
        this.namaStaff = namaStaff;
    }

    public int getIdStaff() {
        return idStaff;
    }
    
    public void setIdStaff(int idStaff) {
        this.idStaff = idStaff;
    }

    public int getIdUser() {
        return idUser;
    }
    
    public void setIdUser(int idUser) {
        this.idUser = idUser;
    }

    public String getNamaStaff() {
        return namaStaff;
    }

    public void setNamaStaff(String namaStaff) {
        this.namaStaff = namaStaff;
    }
}

