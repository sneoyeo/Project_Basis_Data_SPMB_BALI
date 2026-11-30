/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package db_spmb_bali.controller;

import db_spmb_bali.dao.JalurDAO;
import db_spmb_bali.model.Jalur;
import java.sql.SQLException;
import java.util.List;
import java.util.logging.Level;
import java.util.logging.Logger;

/**
 *
 * @author ASUS
 */
public class JalurController {
    private static final Logger LOGGER =
            Logger.getLogger(JalurController.class.getName());

    private final JalurDAO jalurDAO;

    public JalurController() {
        this.jalurDAO = new JalurDAO();
    }

    public int createJalur(Jalur jalur) {
        try {
            jalurDAO.insert(jalur);
            return 1;
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, "Gagal menambahkan jalur", e);
            throw new RuntimeException(e);
        }
    }

    public List<Jalur> getAllJalur() {
        try {
            return jalurDAO.findAll();
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, "Gagal mengambil data jalur", e);
            throw new RuntimeException(e);
        }
    }

    public int updateJalur(Jalur jalur) {
        try {
            return jalurDAO.update(jalur);
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, "Gagal memperbarui data jalur", e);
            throw new RuntimeException(e);
        }
    }

    public int deleteJalur(String idJalur) {
        try {
            return jalurDAO.delete(idJalur);
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, "Gagal menghapus data jalur", e);
            throw new RuntimeException(e);
        }
    }
}
