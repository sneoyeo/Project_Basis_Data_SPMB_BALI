/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package db_spmb_bali.dao;

import db_spmb_bali.model.User;
import db_spmb_bali.config.DBConnection;

import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.util.ArrayList;
import java.util.List;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;
import java.nio.charset.StandardCharsets;

/**
 *
 * @author ASUS
 */
public class UserDAO {
        private static final String SELECT_USER =
        "SELECT u.ID_User, u.Username, u.Role, " +
        "s.ID_Staff, s.Nama_Staff " +
        "FROM `user` u " +
        "LEFT JOIN staff s ON s.ID_User = u.ID_User ";

    // HASH PASSWORD
    private String sha256(String password) {
        try {
            MessageDigest md = MessageDigest.getInstance("SHA-256");
            byte[] hash = md.digest(
                password.getBytes(StandardCharsets.UTF_8)
            );

            StringBuilder hex = new StringBuilder();

            for (byte b : hash) {
                hex.append(String.format("%02x", b & 0xff));
            }

            return hex.toString();

        } catch (NoSuchAlgorithmException e) {
            throw new RuntimeException(e);
        }
    }

    // MAPPING DATA USER
    private User mapUser(ResultSet rs) throws SQLException {
        int staff = rs.getInt("ID_Staff");
        Integer idStaff = rs.wasNull() ? null : staff;

        return new User(
            rs.getInt("ID_User"),
            rs.getString("Username"),
            rs.getString("Role"),
            idStaff,
            rs.getString("Nama_Staff")
        );
    }

    // READ
    public List<User> findAll() throws SQLException {
        List<User> list = new ArrayList<>();
        String sql = SELECT_USER + "ORDER BY u.ID_User";

        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql);
             ResultSet rs = ps.executeQuery()) {

            while (rs.next()) {
                list.add(mapUser(rs));
            }
        }
        return list;
    }

    // LOGIN / AUTHENTICATE
    public User authenticate(String username, String password)
            throws SQLException {

        String sql = SELECT_USER +
                     "WHERE u.Username = ? AND u.Password_Hash = ?";

        try (Connection conn = DBConnection.getConnection();
             PreparedStatement ps = conn.prepareStatement(sql)) {

            ps.setString(1, username);
            ps.setString(2, sha256(password));

            try (ResultSet rs = ps.executeQuery()) {
                if (rs.next()) {
                    return mapUser(rs);
                }
            }
        }
        return null;
    }

    // CREATE
    public void insert(String username, String password,
                       String role, String namaStaff)
            throws SQLException {

        String sqlUser = "INSERT INTO `user` " +
                         "(Username, Password_Hash, Role) " +
                         "VALUES (?, ?, ?)";

        String sqlStaff = "INSERT INTO staff (ID_User, Nama_Staff) " +
                          "VALUES (?, ?)";

        try (Connection conn = DBConnection.getConnection()) {
            conn.setAutoCommit(false);

            try {
                int idUser;

                try (PreparedStatement ps = conn.prepareStatement(
                       sqlUser, java.sql.Statement.RETURN_GENERATED_KEYS)) {

                    ps.setString(1, username);
                    ps.setString(2, sha256(password));
                    ps.setString(3, role);
                    ps.executeUpdate();

                    try (ResultSet rs = ps.getGeneratedKeys()) {
                        if (!rs.next()) {
                            throw new SQLException(
                                "ID_User gagal dibuat."
                            );
                        }
                        idUser = rs.getInt(1);
                    }
                }

                if (namaStaff != null && !namaStaff.trim().isEmpty()) {
                    try (PreparedStatement ps =
                            conn.prepareStatement(sqlStaff)) {

                        ps.setInt(1, idUser);
                        ps.setString(2, namaStaff);
                        ps.executeUpdate();
                    }
                }

                conn.commit();

            } catch (SQLException e) {
                conn.rollback();
                throw e;

            } finally {
                conn.setAutoCommit(true);
            }
        }
    }

    // UPDATE
    public void update(int idUser, String role,
                       String passwordBaru, String namaStaff)
            throws SQLException {

        String sqlUser = "UPDATE `user` SET Role = ? WHERE ID_User = ?";
        String sqlPassword = "UPDATE `user` SET Password_Hash = ? " +
                             "WHERE ID_User = ?";

        String sqlCekStaff =
            "SELECT ID_Staff FROM staff WHERE ID_User = ?";

        String sqlUpdateStaff =
            "UPDATE staff SET Nama_Staff = ? WHERE ID_User = ?";

        String sqlInsertStaff =
            "INSERT INTO staff (ID_User, Nama_Staff) VALUES (?, ?)";

        try (Connection conn = DBConnection.getConnection()) {
            conn.setAutoCommit(false);

            try {
                try (PreparedStatement ps = conn.prepareStatement(sqlUser)) {
                    ps.setString(1, role);
                    ps.setInt(2, idUser);
                    ps.executeUpdate();
                }

                if (passwordBaru != null && !passwordBaru.isEmpty()) {
                    try (PreparedStatement ps =
                            conn.prepareStatement(sqlPassword)) {

                        ps.setString(1, sha256(passwordBaru));
                        ps.setInt(2, idUser);
                        ps.executeUpdate();
                    }
                }

                if (namaStaff != null && !namaStaff.trim().isEmpty()) {
                    boolean staffAda;

                    try (PreparedStatement ps =
                            conn.prepareStatement(sqlCekStaff)) {

                        ps.setInt(1, idUser);

                        try (ResultSet rs = ps.executeQuery()) {
                            staffAda = rs.next();
                        }
                    }

                    String sql = staffAda
                        ? sqlUpdateStaff : sqlInsertStaff;

                    try (PreparedStatement ps = conn.prepareStatement(sql)) {
                        ps.setString(1, namaStaff);
                        ps.setInt(2, idUser);
                        ps.executeUpdate();
                    }
                }

                conn.commit();

            } catch (SQLException e) {
                conn.rollback();
                throw e;

            } finally {
                conn.setAutoCommit(true);
            }
        }
    }

    // DELETE
    public void delete(int idUser) throws SQLException {
        String sqlStaff = "DELETE FROM staff WHERE ID_User = ?";
        String sqlUser = "DELETE FROM `user` WHERE ID_User = ?";

        try (Connection conn = DBConnection.getConnection()) {
            conn.setAutoCommit(false);

            try {
                try (PreparedStatement ps =
                        conn.prepareStatement(sqlStaff)) {

                    ps.setInt(1, idUser);
                    ps.executeUpdate();
                }

                try (PreparedStatement ps =
                        conn.prepareStatement(sqlUser)) {

                    ps.setInt(1, idUser);
                    ps.executeUpdate();
                }

                conn.commit();

            } catch (SQLException e) {
                conn.rollback();
                throw e;

            } finally {
                conn.setAutoCommit(true);
            }
        }
    }
}
