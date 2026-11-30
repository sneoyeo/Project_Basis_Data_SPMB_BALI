/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package db_spmb_bali.dao;

import db_spmb_bali.config.DBConnection;
import db_spmb_bali.model.Siswa;
import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.util.ArrayList;
import java.util.List;
/**
 *
 * @author ASUS
 */
public class SiswaDAO {
      public List<Siswa> findAll() throws SQLException {
        String sql = "SELECT s.NISN, s.Nama, COUNT(p.No_Pendaftaran) AS jumlah "
                + "FROM siswa s LEFT JOIN pendaftaran p ON p.NISN = s.NISN "
                + "GROUP BY s.NISN, s.Nama ORDER BY s.Nama";

        List<Siswa> list = new ArrayList<>();

        try (Connection c = DBConnection.getConnection();
             PreparedStatement ps = c.prepareStatement(sql);
             ResultSet rs = ps.executeQuery()) {

            while (rs.next()) {
                list.add(new Siswa(
                        rs.getString("NISN"),
                        rs.getString("Nama"),
                        rs.getInt("jumlah")
                ));
            }
        }

        return list;
    }

    public void insert(Siswa s) throws SQLException {
        String sql = "INSERT INTO siswa (NISN, Nama) VALUES (?, ?)";

        try (Connection c = DBConnection.getConnection();
             PreparedStatement ps = c.prepareStatement(sql)) {

            ps.setString(1, s.getNisn());
            ps.setString(2, s.getNama());
            ps.executeUpdate();
        }
    }

    public int update(Siswa s) throws SQLException {
        String sql = "UPDATE siswa SET Nama = ? WHERE NISN = ?";

        try (Connection c = DBConnection.getConnection();
             PreparedStatement ps = c.prepareStatement(sql)) {

            ps.setString(1, s.getNama());
            ps.setString(2, s.getNisn());

            return ps.executeUpdate();
        }
    }

    public int delete(String nisn) throws SQLException {
        String sql = "DELETE FROM siswa WHERE NISN = ?";

        try (Connection c = DBConnection.getConnection();
             PreparedStatement ps = c.prepareStatement(sql)) {

            ps.setString(1, nisn);
            return ps.executeUpdate();
        }
    }
}
