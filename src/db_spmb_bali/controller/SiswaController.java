/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package db_spmb_bali.controller;

import db_spmb_bali.dao.SiswaDAO;
import db_spmb_bali.model.Siswa;

import java.sql.SQLException;
import java.util.List;
import java.util.logging.Level;
import java.util.logging.Logger;

/**
 *
 * @author ASUS
 */
public class SiswaController {
   private static final Logger LOGGER =
            Logger.getLogger(SiswaController.class.getName());

    private final SiswaDAO siswaDAO;

    public SiswaController() {
        this.siswaDAO = new SiswaDAO();
    }

    public int createSiswa(Siswa siswa) {
        try {
            siswaDAO.insert(siswa);
            return 1;
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, "Gagal menambahkan siswa", e);
            throw new RuntimeException(e);
        }
    }

    public List<Siswa> getAllSiswa() {
        try {
            return siswaDAO.findAll();
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, "Gagal mengambil data siswa", e);
            throw new RuntimeException(e);
        }
    }

    public int updateSiswa(Siswa siswa) {
        try {
            return siswaDAO.update(siswa);
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, "Gagal memperbarui data siswa", e);
            throw new RuntimeException(e);
        }
    }

    public int deleteSiswa(String nisn) {
        try {
            return siswaDAO.delete(nisn);
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, "Gagal menghapus data siswa", e);
            throw new RuntimeException(e);
        }
    }
}
