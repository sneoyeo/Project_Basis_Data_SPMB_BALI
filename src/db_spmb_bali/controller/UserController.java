/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package db_spmb_bali.controller;

import db_spmb_bali.dao.UserDAO;
import db_spmb_bali.model.User;
import java.sql.SQLException;
import java.util.List;
import java.util.logging.Level;
import java.util.logging.Logger;

/**
 *
 * @author ASUS
 */
public class UserController {

    private static final Logger LOGGER =
            Logger.getLogger(UserController.class.getName());

    private final UserDAO userDAO;

    public UserController() {
        this.userDAO = new UserDAO();
    }

    public List<User> getAllUser() {
        try {
            return userDAO.findAll();
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, "Gagal mengambil data user", e);
            throw new RuntimeException(e);
        }
    }

    public User login(String username, String password) {
        try {
            return userDAO.authenticate(username, password);
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, "Gagal melakukan autentikasi user", e);
            throw new RuntimeException(e);
        }
    }

    public void createUser(
            String username, String password,
            String role, String namaStaff) {
        try {
            userDAO.insert(username, password, role, namaStaff);
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, "Gagal menambahkan user", e);
            throw new RuntimeException(e);
        }
    }

    public void updateUser(
            int idUser, String role,
            String passwordBaru, String namaStaff) {
        try {
            userDAO.update(idUser, role, passwordBaru, namaStaff);
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, "Gagal memperbarui user", e);
            throw new RuntimeException(e);
        }
    }

    public void deleteUser(int idUser) {
        try {
            userDAO.delete(idUser);
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, "Gagal menghapus user", e);
            throw new RuntimeException(e);
        }
    }
}