/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package db_spmb_bali.model;

/**
 *
 * @author ASUS
 */
public class Jalur {
     private String idJalur;
    private String jalur;

    public Jalur() {
    }

    public Jalur(String idJalur, String jalur) {
        this.idJalur = idJalur;
        this.jalur = jalur;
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
}
