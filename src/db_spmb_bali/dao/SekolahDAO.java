/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package db_spmb_bali.dao;

import db_spmb_bali.model.Sekolah;
import db_spmb_bali.config.DBConnection;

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
public class SekolahDAO {
   public List<Sekolah> findAll() throws SQLException {
        List<Sekolah> list = new ArrayList<>();
        String sql = "SELECT ID_Sekolah, Nama_Sekolah FROM sekolah ORDER BY Nama_Sekolah";

        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql);
             ResultSet rs = ps.executeQuery()) {

            while (rs.next()) {
                list.add(new Sekolah(
                    rs.getString("ID_Sekolah"),
                    rs.getString("Nama_Sekolah")
                ));
            }
        }
        return list;
    }
   
    public void insert(Sekolah s) throws SQLException {
        String sql = "INSERT INTO sekolah (ID_Sekolah, Nama_Sekolah) VALUES (?, ?)";

        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {

            ps.setString(1, s.getIdSekolah());
            ps.setString(2, s.getNamaSekolah());
            ps.executeUpdate();
        }
    }
    
    public int update(Sekolah s) throws SQLException {
        String sql = "UPDATE sekolah SET Nama_Sekolah = ? WHERE ID_Sekolah = ?";

        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {

            ps.setString(1, s.getNamaSekolah());
            ps.setString(2, s.getIdSekolah());

            return ps.executeUpdate();
        }
    }

    public int delete(String idSekolah) throws SQLException {
        String sql = "DELETE FROM sekolah WHERE ID_Sekolah = ?";

        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {

            ps.setString(1, idSekolah);
            return ps.executeUpdate();
        }
    }
}
