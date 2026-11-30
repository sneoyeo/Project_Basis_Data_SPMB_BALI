/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package db_spmb_bali.controller;

import db_spmb_bali.dao.SekolahDAO;
import db_spmb_bali.model.Sekolah;
import java.sql.SQLException;
import java.util.List;
import java.util.logging.Level;
import java.util.logging.Logger;

/**
 *
 * @author ASUS
 */
public class SekolahController {
     private static final Logger LOGGER =
            Logger.getLogger(SekolahController.class.getName());

    private final SekolahDAO sekolahDAO;

    public SekolahController() {
        this.sekolahDAO = new SekolahDAO();
    }

    public int createSekolah(Sekolah sekolah) {
        try {
            sekolahDAO.insert(sekolah);
            return 1;
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, "Gagal menambahkan sekolah", e);
            throw new RuntimeException(e);
        }
    }

    public List<Sekolah> getAllSekolah() {
        try {
            return sekolahDAO.findAll();
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, "Gagal mengambil data sekolah", e);
            throw new RuntimeException(e);
        }
    }

    public int updateSekolah(Sekolah sekolah) {
        try {
            return sekolahDAO.update(sekolah);
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, "Gagal memperbarui data sekolah", e);
            throw new RuntimeException(e);
        }
    }

    public int deleteSekolah(String idSekolah) {
        try {
            return sekolahDAO.delete(idSekolah);
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, "Gagal menghapus data sekolah", e);
            throw new RuntimeException(e);
        }
    }
}