/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package db_spmb_bali.dao;

import db_spmb_bali.model.Staff;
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
public class StaffDAO {
      public List<Staff> findAll() throws SQLException {
        List<Staff> list = new ArrayList<>();
        String sql = "SELECT ID_Staff, Nama_Staff FROM staff ORDER BY Nama_Staff";

        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql);
             ResultSet rs = ps.executeQuery()) {

            while (rs.next()) {
                list.add(new Staff(
                    rs.getInt("ID_Staff"),
                    rs.getString("Nama_Staff")
                ));
            }
        }
        return list;
    }
      
    public void insert(int idUser, String namaStaff) throws SQLException {
        String sql = "INSERT INTO staff (ID_User, Nama_Staff) VALUES (?, ?)";

        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {

            ps.setInt(1, idUser);
            ps.setString(2, namaStaff);
            ps.executeUpdate();
        }
    }

    public int update(int idStaff, String namaStaff) throws SQLException {
        String sql = "UPDATE staff SET Nama_Staff = ? WHERE ID_Staff = ?";

        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {

            ps.setString(1, namaStaff);
            ps.setInt(2, idStaff);

            return ps.executeUpdate();
        }
    }

    public int delete(int idStaff) throws SQLException {
        String sql = "DELETE FROM staff WHERE ID_Staff = ?";

        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {

            ps.setInt(1, idStaff);
            return ps.executeUpdate();
        }
    }
}
