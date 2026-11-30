/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package db_spmb_bali.model;

/**
 *
 * @author ASUS
 */
public class User {
     private int idUser;
    private String username;
    private String passwordHash;
    private String role;

    public User() {
    }

    public User(int idUser, String username, String role,
            Integer idStaff, String namaStaff) {
        this.idUser = idUser;
        this.username = username;
        this.passwordHash = passwordHash;
        this.role = role;
    }

    public int getIdUser() {
        return idUser;
    }

    public void setIdUser(int idUser) {
        this.idUser = idUser;
    }

    public String getUsername() {
        return username;
    }

    public void setUsername(String username) {
        this.username = username;
    }

    public String getPasswordHash() {
        return passwordHash;
    }

    public void setPasswordHash(String passwordHash) {
        this.passwordHash = passwordHash;
    }

    public String getRole() {
        return role;
    }

    public void setRole(String role) {
        this.role = role;
    }
}
