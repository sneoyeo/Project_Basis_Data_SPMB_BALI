CREATE DATABASE IF NOT EXISTS db_spmb_bali;

USE db_spmb_bali;
-- MySQL dump 10.13  Distrib 8.0.46, for Win64 (x86_64)
--
-- Host: localhost    Database: db_spmb_bali
-- ------------------------------------------------------
-- Server version	8.0.46

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `jalur`
--

DROP TABLE IF EXISTS `jalur`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `jalur` (
  `ID_Jalur` varchar(10) NOT NULL,
  `Jalur` varchar(50) NOT NULL,
  PRIMARY KEY (`ID_Jalur`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `jalur`
--

LOCK TABLES `jalur` WRITE;
/*!40000 ALTER TABLE `jalur` DISABLE KEYS */;
INSERT INTO `jalur` VALUES ('AF01','Afirmasi (Keluarga Ekonomi Tidak Mampu)'),('DM01','Domisili (Kependudukan)'),('PR01','Prestasi (Kemampuan Akademik)'),('PR02','Prestasi (Kepemimpinan)'),('PR03','Prestasi (Nonakademik Olahraga)'),('PR04','Prestasi (Nonakademik Olahraga)');
/*!40000 ALTER TABLE `jalur` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `pendaftaran`
--

DROP TABLE IF EXISTS `pendaftaran`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `pendaftaran` (
  `No_Pendaftaran` varchar(25) NOT NULL,
  `NISN` varchar(10) NOT NULL,
  `ID_Jalur` varchar(10) NOT NULL,
  `Nilai_Akhir` decimal(5,2) DEFAULT NULL,
  `Tanggal_Pendaftaran` date DEFAULT NULL,
  `Tahun_Ajaran` varchar(9) DEFAULT NULL,
  PRIMARY KEY (`No_Pendaftaran`),
  KEY `NISN` (`NISN`),
  KEY `ID_Jalur` (`ID_Jalur`),
  CONSTRAINT `pendaftaran_ibfk_1` FOREIGN KEY (`NISN`) REFERENCES `siswa` (`NISN`),
  CONSTRAINT `pendaftaran_ibfk_2` FOREIGN KEY (`ID_Jalur`) REFERENCES `jalur` (`ID_Jalur`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `pendaftaran`
--

LOCK TABLES `pendaftaran` WRITE;
/*!40000 ALTER TABLE `pendaftaran` DISABLE KEYS */;
INSERT INTO `pendaftaran` VALUES ('476101280046385','108033792','DM01',126.67,'2026-06-22','2026/2027'),('476101280052111','115556463','DM01',126.66,'2026-06-23','2026/2027'),('476101280053059','105999733','DM01',126.67,'2026-06-24','2026/2027'),('476101280057200','109257155','DM01',146.67,'2026-06-27','2026/2027'),('476101980046586','111979752','DM01',130.00,'2026-06-22','2026/2027'),('476101980046951','96409877','DM01',133.33,'2026-06-26','2026/2027'),('476101980049013','115800063','DM01',126.66,'2026-06-24','2026/2027'),('476101980050685','117946016','DM01',123.33,'2026-06-26','2026/2027'),('476101980054377','116660430','DM01',123.34,'2026-06-27','2026/2027'),('476101980054637','112772728','DM01',120.00,'2025-06-25','2026/2027'),('476101980060286','103219081','DM01',146.66,'2026-06-23','2026/2027'),('476102280022075','103345159','AF01',103.33,'2026-06-02','2026/2027'),('476102980042654','103559013','AF01',106.67,'2026-06-03','2026/2027'),('476103280007006','103527808','PR02',116.67,'2026-06-25','2026/2027'),('476103280008960','111973490','PR02',130.00,'2026-06-07','2026/2027'),('476103880010920','111544391','PR02',133.34,'2025-06-06','2026/2027'),('476109980007192','117742758','PR01',176.67,'2026-06-04','2026/2027'),('476109980017208','115005385','PR01',143.34,'2026-06-05','2026/2027'),('476111980013338','101222667','PR03',123.33,'2026-06-03','2026/2027'),('476111980045112','105721692','PR03',86.67,'2026-06-02','2026/2027');
/*!40000 ALTER TABLE `pendaftaran` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `pilihan_sekolah`
--

DROP TABLE IF EXISTS `pilihan_sekolah`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `pilihan_sekolah` (
  `No_Pendaftaran` varchar(25) NOT NULL,
  `ID_Sekolah` varchar(10) NOT NULL,
  `Status_Penerimaan` varchar(20) DEFAULT NULL,
  `ID_Staff` int DEFAULT NULL,
  `Tanggal_Verifikasi` date DEFAULT NULL,
  PRIMARY KEY (`No_Pendaftaran`,`ID_Sekolah`),
  KEY `ID_Sekolah` (`ID_Sekolah`),
  KEY `ID_Staff` (`ID_Staff`),
  CONSTRAINT `pilihan_sekolah_ibfk_1` FOREIGN KEY (`No_Pendaftaran`) REFERENCES `pendaftaran` (`No_Pendaftaran`),
  CONSTRAINT `pilihan_sekolah_ibfk_2` FOREIGN KEY (`ID_Sekolah`) REFERENCES `sekolah` (`ID_Sekolah`),
  CONSTRAINT `pilihan_sekolah_ibfk_3` FOREIGN KEY (`ID_Staff`) REFERENCES `staff` (`ID_Staff`),
  CONSTRAINT `pilihan_sekolah_chk_1` CHECK (((`Status_Penerimaan` is null) or (`Status_Penerimaan` in (_utf8mb4'Diterima',_utf8mb4'Tidak Diterima'))))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `pilihan_sekolah`
--

LOCK TABLES `pilihan_sekolah` WRITE;
/*!40000 ALTER TABLE `pilihan_sekolah` DISABLE KEYS */;
INSERT INTO `pilihan_sekolah` VALUES ('476101280046385','SKR01','Diterima',6,'2026-07-09'),('476101280046385','SKU01','Tidak Diterima',6,'2026-07-09'),('476101280052111','DWS01','Tidak Diterima',6,'2026-07-09'),('476101280052111','SKR01','Diterima',6,'2026-07-09'),('476101280053059','DWS01','Tidak Diterima',5,'2026-07-10'),('476101280053059','SKR01','Diterima',5,'2026-07-10'),('476101280057200','DWS01','Tidak Diterima',5,'2026-07-09'),('476101280057200','SKR01','Diterima',5,'2026-07-09'),('476101980046586','DWS01','Diterima',6,'2026-07-08'),('476101980046586','SKU01','Tidak Diterima',6,'2026-07-08'),('476101980046951','DWS01','Diterima',5,'2026-07-07'),('476101980046951','SKU01','Tidak Diterima',5,'2026-07-07'),('476101980049013','DWS01','Diterima',6,'2026-07-08'),('476101980049013','SKU01','Tidak Diterima',6,'2026-07-08'),('476101980050685','DWS01','Tidak Diterima',5,'2026-07-09'),('476101980050685','SKU01','Diterima',5,'2026-07-09'),('476101980054377','DWS01','Diterima',6,'2026-07-07'),('476101980054377','SKR01','Tidak Diterima',6,'2026-07-07'),('476101980054637','SKR01','Tidak Diterima',5,'2026-07-09'),('476101980054637','SKU01','Diterima',5,'2026-07-09'),('476101980060286','DWS01','Tidak Diterima',6,'2026-07-08'),('476101980060286','SKU01','Diterima',6,'2026-07-08'),('476102280022075','DWS01','Tidak Diterima',5,'2026-07-06'),('476102280022075','SKR01','Diterima',5,'2026-07-06'),('476102980042654','DWS01','Diterima',5,'2026-07-06'),('476102980042654','SKR01','Tidak Diterima',5,'2026-07-06'),('476103280007006','SKR01','Tidak Diterima',5,'2026-07-10'),('476103280007006','SKU01','Diterima',5,'2026-07-10'),('476103280008960','DWS01','Diterima',5,'2026-07-10'),('476103280008960','SKR01','Tidak Diterima',5,'2026-07-10'),('476103880010920','DWS01','Tidak Diterima',6,'2026-07-10'),('476103880010920','SKU01','Diterima',6,'2026-07-10'),('476109980007192','DWS01','Tidak Diterima',6,'2026-07-06'),('476109980007192','SKU01','Diterima',6,'2026-07-06'),('476109980017208','SKR01','Tidak Diterima',6,'2026-07-07'),('476109980017208','SKU01','Diterima',6,'2026-07-07'),('476111980013338','DWS01','Tidak Diterima',6,'2026-07-10'),('476111980013338','SKU01','Diterima',6,'2026-07-10'),('476111980045112','DWS01','Tidak Diterima',5,'2026-07-10'),('476111980045112','SKU01','Diterima',5,'2026-07-10');
/*!40000 ALTER TABLE `pilihan_sekolah` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `sekolah`
--

DROP TABLE IF EXISTS `sekolah`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `sekolah` (
  `ID_Sekolah` varchar(10) NOT NULL,
  `Nama_Sekolah` varchar(100) NOT NULL,
  PRIMARY KEY (`ID_Sekolah`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `sekolah`
--

LOCK TABLES `sekolah` WRITE;
/*!40000 ALTER TABLE `sekolah` DISABLE KEYS */;
INSERT INTO `sekolah` VALUES ('DWS01','SMA NEGERI 2 KUTA UTARA'),('SKR01','SMA NEGERI 1 KUTA UTARA'),('SKU01','SMA NEGERI 1 KUTA');
/*!40000 ALTER TABLE `sekolah` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `siswa`
--

DROP TABLE IF EXISTS `siswa`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `siswa` (
  `NISN` varchar(10) NOT NULL,
  `Nama` varchar(100) NOT NULL,
  PRIMARY KEY (`NISN`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `siswa`
--

LOCK TABLES `siswa` WRITE;
/*!40000 ALTER TABLE `siswa` DISABLE KEYS */;
INSERT INTO `siswa` VALUES ('101222667','Ni Kadek Milan Dinda Putri Cahyani'),('103219081','Khaira Afrin Rizana Betty'),('103345159','Rianty Kadek Hayuningtyas'),('103527808','Putu Kanaya Prameswari'),('103559013','Ni Putu Eka Yukti Kurniasari'),('105721692','I Made Agung Badrika Sugiri'),('105999733','I Gede Abimanyu Wijana Putra'),('108033792','Ni Putu Reisya Anandini Dwipayanti'),('109257155','Dewa Ayu Putu Pradnya Maheswari'),('111544391','Putu Deva Brahmantya Kesawa'),('111973490','Kadek Lidya Artika Putri'),('111979752','Ni Kadek Bunga Indria Putri'),('112772728','Ni Kadek Mahalayati Ping Wisesa Ayu Djaya'),('115005385','Sagung Istri Reedita Sari'),('115556463','Ni Made Diandra Namara Paramitha'),('115800063','Kadek Dwi Charlie Cahya Diatmika'),('116660430','Dewa Ayu Malika Mikeira'),('117742758','Putu Narendra Aryasuta Banuirawan'),('117946016','Ni Gusti Agung Putu Pradnya Paramita Citta Devi'),('96409877','Ni Kadek Racheal Dwi Harianti Dewi');
/*!40000 ALTER TABLE `siswa` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `staff`
--

DROP TABLE IF EXISTS `staff`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `staff` (
  `ID_Staff` int NOT NULL AUTO_INCREMENT,
  `ID_User` int NOT NULL,
  `Nama_Staff` varchar(100) NOT NULL,
  PRIMARY KEY (`ID_Staff`),
  UNIQUE KEY `ID_User` (`ID_User`),
  CONSTRAINT `staff_ibfk_1` FOREIGN KEY (`ID_User`) REFERENCES `user` (`ID_User`)
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `staff`
--

LOCK TABLES `staff` WRITE;
/*!40000 ALTER TABLE `staff` DISABLE KEYS */;
INSERT INTO `staff` VALUES (5,4,'Ngurah'),(6,5,'Mahendra');
/*!40000 ALTER TABLE `staff` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `user`
--

DROP TABLE IF EXISTS `user`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `user` (
  `ID_User` int NOT NULL AUTO_INCREMENT,
  `Username` varchar(50) NOT NULL,
  `Password_Hash` varchar(255) NOT NULL,
  `Role` varchar(20) NOT NULL,
  PRIMARY KEY (`ID_User`),
  UNIQUE KEY `Username` (`Username`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `user`
--

LOCK TABLES `user` WRITE;
/*!40000 ALTER TABLE `user` DISABLE KEYS */;
INSERT INTO `user` VALUES (3,'spmb.baliofficial','f31a18d53ca7f745ad1ca7938288c6a8726bd189c610d712ddf516966fe02ded','Admin'),(4,'spmb.baliverifikator','acf5c76aaa3eca50f6538b1c68ede8f9f84b9ae9a13a4b3c838b197d59e9b62d','Staff'),(5,'spmb.balipendaftaran','364165463cb93618a5ac17a46ec176e5a6db140b831aa88b95c0c69e108d4211','Staff');
/*!40000 ALTER TABLE `user` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-11-26 19:57:46
