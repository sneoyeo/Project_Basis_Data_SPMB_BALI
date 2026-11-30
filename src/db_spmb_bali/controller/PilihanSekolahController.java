/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package db_spmb_bali.controller;

import db_spmb_bali.dao.PilihanSekolahDAO;
import db_spmb_bali.model.PilihanSekolah;
import java.sql.Date;
import java.sql.SQLException;
import java.util.List;
import java.util.logging.Level;
import java.util.logging.Logger;

/**
 *
 * @author ASUS
 */
public class PilihanSekolahController {
    private static final Logger LOGGER =
            Logger.getLogger(PilihanSekolahController.class.getName());

    private final PilihanSekolahDAO pilihanDAO;

    public PilihanSekolahController() {
        this.pilihanDAO = new PilihanSekolahDAO();
    }

    public void createPilihanSekolah(
            String noPendaftaran, String idSekolah) {
        try {
            pilihanDAO.insert(noPendaftaran, idSekolah);
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, "Gagal menambahkan pilihan sekolah", e);
            throw new RuntimeException(e);
        }
    }

    public List<PilihanSekolah> getAllPilihanSekolah() {
        try {
            return pilihanDAO.findAll();
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, "Gagal mengambil pilihan sekolah", e);
            throw new RuntimeException(e);
        }
    }

    public int verifikasiPilihanSekolah(
            String noPendaftaran,
            String idSekolah,
            String status,
            Integer idStaff,
            String tanggal) {
        try {
            return pilihanDAO.verifikasi(
                    noPendaftaran,
                    idSekolah,
                    status,
                    idStaff,
                    tanggal
            );
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, "Gagal memverifikasi pilihan sekolah", e);
            throw new RuntimeException(e);
        }
    }

    public int deletePilihanSekolah(
            String noPendaftaran, String idSekolah) {
        try {
            return pilihanDAO.delete(noPendaftaran, idSekolah);
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, "Gagal menghapus pilihan sekolah", e);
            throw new RuntimeException(e);
        }
    }
}
