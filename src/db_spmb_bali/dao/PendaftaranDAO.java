/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package db_spmb_bali.dao;

import db_spmb_bali.model.Pendaftaran;
import db_spmb_bali.config.DBConnection;

import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.util.ArrayList;
import java.util.List;
import java.math.BigDecimal;

/**
 *
 * @author ASUS
 */
public class PendaftaranDAO {
    public List<Pendaftaran> findAll() throws SQLException {
        List<Pendaftaran> list = new ArrayList<>();

        String sql = "SELECT p.No_Pendaftaran, p.NISN, s.Nama, " +
                     "p.ID_Jalur, j.Jalur, p.Nilai_Akhir, " +
                     "p.Tanggal_Pendaftaran, p.Tahun_Ajaran, " +
                     "(SELECT COUNT(*) FROM pilihan_sekolah ps " +
                     "WHERE ps.No_Pendaftaran = p.No_Pendaftaran) AS jumlah " +
                     "FROM pendaftaran p " +
                     "JOIN siswa s ON p.NISN = s.NISN " +
                     "JOIN jalur j ON p.ID_Jalur = j.ID_Jalur " +
                     "ORDER BY p.No_Pendaftaran";

        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql);
             ResultSet rs = ps.executeQuery()) {

            while (rs.next()) {
                list.add(new Pendaftaran(
                    rs.getString("No_Pendaftaran"),
                    rs.getString("NISN"),
                    rs.getString("Nama"),
                    rs.getString("ID_Jalur"),
                    rs.getString("Jalur"),
                    rs.getBigDecimal("Nilai_Akhir"),
                    rs.getString("Tanggal_Pendaftaran"),
                    rs.getString("Tahun_Ajaran"),
                    rs.getInt("jumlah")
                ));
            }
        }
        return list;
    }
    
    public void insert(Pendaftaran p) throws SQLException {
        String sql = "INSERT INTO pendaftaran " +
                     "(No_Pendaftaran, NISN, ID_Jalur, Nilai_Akhir, " +
                     "Tanggal_Pendaftaran, Tahun_Ajaran) " +
                     "VALUES (?, ?, ?, ?, ?, ?)";

        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {

            ps.setString(1, p.getNoPendaftaran());
            ps.setString(2, p.getNisn());
            ps.setString(3, p.getIdJalur());
            ps.setBigDecimal(4, p.getNilaiAkhir());
            ps.setString(5, p.getTanggal());
            ps.setString(6, p.getTahunAjaran());

            ps.executeUpdate();
        }
    }

    public int update(Pendaftaran p) throws SQLException {
        String sql = "UPDATE pendaftaran SET ID_Jalur = ?, " +
                     "Nilai_Akhir = ?, Tanggal_Pendaftaran = ?, " +
                     "Tahun_Ajaran = ? WHERE No_Pendaftaran = ?";

        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {

            ps.setString(1, p.getIdJalur());
            ps.setBigDecimal(2, p.getNilaiAkhir());
            ps.setString(3, p.getTanggal());
            ps.setString(4, p.getTahunAjaran());
            ps.setString(5, p.getNoPendaftaran());

            return ps.executeUpdate();
        }
    }

    public int delete(String noPendaftaran) throws SQLException {
        String sql = "DELETE FROM pendaftaran WHERE No_Pendaftaran = ?";

        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {

            ps.setString(1, noPendaftaran);
            return ps.executeUpdate();
        }
    }

    public BigDecimal rataRataNilai() throws SQLException {
        String sql = "SELECT ROUND(AVG(Nilai_Akhir), 2) FROM pendaftaran";

        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql);
             ResultSet rs = ps.executeQuery()) {

            if (rs.next()) {
                return rs.getBigDecimal(1);
            }
        }
        return BigDecimal.ZERO;
    }
}
