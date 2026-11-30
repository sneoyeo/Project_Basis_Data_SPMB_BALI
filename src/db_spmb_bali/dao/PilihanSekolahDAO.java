/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package db_spmb_bali.dao;

import db_spmb_bali.model.PilihanSekolah;
import db_spmb_bali.config.DBConnection;

import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.util.ArrayList;
import java.util.List;
import java.sql.Types;
/**
 *
 * @author ASUS
 */
public class PilihanSekolahDAO {
    
    public List<PilihanSekolah> findAll() throws SQLException {
        List<PilihanSekolah> list = new ArrayList<>();

        String sql = "SELECT ps.No_Pendaftaran, ps.ID_Sekolah, " +
                     "s.Nama AS Nama_Siswa, sk.Nama_Sekolah, " +
                     "ps.Status_Penerimaan, ps.ID_Staff, " +
                     "ps.Tanggal_Verifikasi " +
                     "FROM pilihan_sekolah ps " +
                     "JOIN pendaftaran p ON ps.No_Pendaftaran = p.No_Pendaftaran " +
                     "JOIN siswa s ON p.NISN = s.NISN " +
                     "JOIN sekolah sk ON ps.ID_Sekolah = sk.ID_Sekolah " +
                     "ORDER BY ps.No_Pendaftaran";

        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql);
             ResultSet rs = ps.executeQuery()) {

            while (rs.next()) {
                int staff = rs.getInt("ID_Staff");
                Integer idStaff = rs.wasNull() ? null : staff;

                list.add(new PilihanSekolah(
                    rs.getString("No_Pendaftaran"),
                    rs.getString("ID_Sekolah"),
                    rs.getString("Nama_Siswa"),
                    rs.getString("Nama_Sekolah"),
                    rs.getString("Status_Penerimaan"),
                    idStaff,
                    rs.getString("Tanggal_Verifikasi")
                ));
            }
        }
        return list;
    }

    public void insert(String noPendaftaran, String idSekolah)
            throws SQLException {

        String sql = "INSERT INTO pilihan_sekolah " +
                     "(No_Pendaftaran, ID_Sekolah) VALUES (?, ?)";

        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {

            ps.setString(1, noPendaftaran);
            ps.setString(2, idSekolah);
            ps.executeUpdate();
        }
    }
    
    public int verifikasi(String noPendaftaran, String idSekolah,
                          String status, Integer idStaff, String tanggal)
            throws SQLException {

        String sql = "UPDATE pilihan_sekolah SET Status_Penerimaan = ?, " +
                     "ID_Staff = ?, Tanggal_Verifikasi = ? " +
                     "WHERE No_Pendaftaran = ? AND ID_Sekolah = ?";

        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {

            ps.setString(1, status);

            if (idStaff == null) {
                ps.setNull(2, Types.INTEGER);
            } else {
                ps.setInt(2, idStaff);
            }

            ps.setString(3, tanggal);
            ps.setString(4, noPendaftaran);
            ps.setString(5, idSekolah);

            return ps.executeUpdate();
        }
    }
    
    public int delete(String noPendaftaran, String idSekolah)
            throws SQLException {

        String sql = "DELETE FROM pilihan_sekolah " +
                     "WHERE No_Pendaftaran = ? AND ID_Sekolah = ?";

        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {

            ps.setString(1, noPendaftaran);
            ps.setString(2, idSekolah);

            return ps.executeUpdate();
        }
    }
}
