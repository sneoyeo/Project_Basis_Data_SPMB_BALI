/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package db_spmb_bali.controller;

import db_spmb_bali.dao.StaffDAO;
import db_spmb_bali.model.Staff;
import java.sql.SQLException;
import java.util.List;
import java.util.logging.Level;
import java.util.logging.Logger;

/**
 *
 * @author ASUS
 */
public class StaffController {
 private static final Logger LOGGER =
            Logger.getLogger(StaffController.class.getName());

    private final StaffDAO staffDAO;

    public StaffController() {
        this.staffDAO = new StaffDAO();
    }

    public void createStaff(int idUser, String namaStaff) {
        try {
            staffDAO.insert(idUser, namaStaff);
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, "Gagal menambahkan staff", e);
            throw new RuntimeException(e);
        }
    }

    public List<Staff> getAllStaff() {
        try {
            return staffDAO.findAll();
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, "Gagal mengambil data staff", e);
            throw new RuntimeException(e);
        }
    }

    public int updateStaff(int idStaff, String namaStaff) {
        try {
            return staffDAO.update(idStaff, namaStaff);
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, "Gagal memperbarui data staff", e);
            throw new RuntimeException(e);
        }
    }

    public int deleteStaff(int idStaff) {
        try {
            return staffDAO.delete(idStaff);
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, "Gagal menghapus data staff", e);
            throw new RuntimeException(e);
        }
    }
}
