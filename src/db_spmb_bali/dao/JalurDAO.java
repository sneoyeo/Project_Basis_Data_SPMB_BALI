/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package db_spmb_bali.dao;

import db_spmb_bali.model.Jalur;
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
public class JalurDAO {
    
    public List<Jalur> findAll() throws SQLException {
        List<Jalur> list = new ArrayList<>();

        String sql = "SELECT ID_Jalur, Jalur FROM jalur ORDER BY ID_Jalur";

        try (Connection c = DBConnection.getConnection();
             PreparedStatement ps = c.prepareStatement(sql);
             ResultSet rs = ps.executeQuery()) {

            while (rs.next()) {
                list.add(new Jalur(
                        rs.getString(1),
                        rs.getString(2)
                ));
            }
        }

        return list;
    }
    public void insert(Jalur j) throws SQLException {
        String sql = "INSERT INTO jalur (ID_Jalur, Jalur) VALUES (?, ?)";

        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {

            ps.setString(1, j.getIdJalur());
            ps.setString(2, j.getJalur());
            ps.executeUpdate();
        }
    }

    public int update(Jalur j) throws SQLException {
        String sql = "UPDATE jalur SET Jalur = ? WHERE ID_Jalur = ?";

        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {

            ps.setString(1, j.getJalur());
            ps.setString(2, j.getIdJalur());

            return ps.executeUpdate();
        }
    }
     
    public int delete(String idJalur) throws SQLException {
        String sql = "DELETE FROM jalur WHERE ID_Jalur = ?";

        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {

            ps.setString(1, idJalur);
            return ps.executeUpdate();
        }
    }
    
}
