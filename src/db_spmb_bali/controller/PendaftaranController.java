/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package db_spmb_bali.controller;

import db_spmb_bali.dao.PendaftaranDAO;
import db_spmb_bali.model.Pendaftaran;
import java.sql.Date;
import java.sql.SQLException;
import java.util.List;
import java.math.BigDecimal;
import java.util.logging.Level;
import java.util.logging.Logger;


/**
 *
 * @author ASUS
 */
public class PendaftaranController {
private static final Logger LOGGER =
            Logger.getLogger(PendaftaranController.class.getName());

    private final PendaftaranDAO pendaftaranDAO;

    public PendaftaranController() {
        this.pendaftaranDAO = new PendaftaranDAO();
    }

    public void createPendaftaran(Pendaftaran pendaftaran) {
        try {
            pendaftaranDAO.insert(pendaftaran);
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, "Gagal membuat pendaftaran", e);
            throw new RuntimeException(e);
        }
    }

    public List<Pendaftaran> getAllPendaftaran() {
        try {
            return pendaftaranDAO.findAll();
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, "Gagal mengambil data pendaftaran", e);
            throw new RuntimeException(e);
        }
    }

    public int updatePendaftaran(Pendaftaran pendaftaran) {
        try {
            return pendaftaranDAO.update(pendaftaran);
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, "Gagal memperbarui pendaftaran", e);
            throw new RuntimeException(e);
        }
    }

    public int deletePendaftaran(String noPendaftaran) {
        try {
            return pendaftaranDAO.delete(noPendaftaran);
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, "Gagal menghapus pendaftaran", e);
            throw new RuntimeException(e);
        }
    }

    public BigDecimal getRataRataNilai() {
        try {
            return pendaftaranDAO.rataRataNilai();
        } catch (SQLException e) {
            LOGGER.log(Level.SEVERE, "Gagal menghitung rata-rata nilai", e);
            throw new RuntimeException(e);
        }
    }
}
