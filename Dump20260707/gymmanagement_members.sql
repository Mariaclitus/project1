-- MySQL dump 10.13  Distrib 8.0.44, for Win64 (x86_64)
--
-- Host: localhost    Database: gymmanagement
-- ------------------------------------------------------
-- Server version	8.0.44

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
-- Table structure for table `members`
--

DROP TABLE IF EXISTS `members`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `members` (
  `member_id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(50) DEFAULT NULL,
  `age` int DEFAULT NULL,
  `gender` varchar(10) DEFAULT NULL,
  `phone` varchar(15) DEFAULT NULL,
  `join_date` date DEFAULT NULL,
  PRIMARY KEY (`member_id`)
) ENGINE=InnoDB AUTO_INCREMENT=38 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `members`
--

LOCK TABLES `members` WRITE;
/*!40000 ALTER TABLE `members` DISABLE KEYS */;
INSERT INTO `members` VALUES (1,'Arun',21,'Male','9876543210','2026-01-10'),(2,'Karthik',22,'Male','9876543211','2026-02-15'),(3,'Priya',20,'Female','9876543212','2026-03-05'),(4,'Divya',23,'Female','9876543213','2026-04-12'),(5,'Rahul',24,'Male','9876543214','2026-05-01'),(6,'sooriya',NULL,NULL,'12454',NULL),(7,'mouli',6,'male','42251','2026-06-20'),(8,'Arun',21,'Male','9876543210','2026-01-10'),(9,'Karthik',22,'Male','9876543211','2026-02-15'),(10,'Priya',20,'Female','9876543212','2026-03-05'),(11,'Divya',23,'Female','9876543213','2026-04-12'),(12,'Rahul',24,'Male','9876543214','2026-05-01'),(13,'Arun',21,'Male','9876543210','2026-01-10'),(14,'Karthik',22,'Male','9876543211','2026-02-15'),(15,'Priya',20,'Female','9876543212','2026-03-05'),(16,'Divya',23,'Female','9876543213','2026-04-12'),(17,'Rahul',24,'Male','9876543214','2026-05-01'),(18,'Arun',21,'Male','9876543210','2026-01-10'),(19,'Karthik',22,'Male','9876543211','2026-02-15'),(20,'Priya',20,'Female','9876543212','2026-03-05'),(21,'Divya',23,'Female','9876543213','2026-04-12'),(22,'Rahul',24,'Male','9876543214','2026-05-01'),(23,'Surya',19,'Male','9876543215','2026-05-08'),(24,'Ananya',22,'Female','9876543216','2026-05-20'),(25,'Vijay',25,'Male','9876543217','2026-06-02'),(26,'Sneha',21,'Female','9876543218','2026-06-10'),(27,'Ajith',27,'Male','9876543219','2026-06-15'),(28,'Keerthana',23,'Female','9876543220','2026-06-18'),(29,'Praveen',24,'Male','9876543221','2026-06-20'),(30,'Nisha',20,'Female','9876543222','2026-06-22'),(31,'Rohit',26,'Male','9876543223','2026-06-24'),(32,'Meena',28,'Female','9876543224','2026-06-26'),(33,'Sathish',29,'Male','9876543225','2026-06-28'),(34,'Harini',22,'Female','9876543226','2026-07-01'),(35,'Kiran',23,'Male','9876543227','2026-07-03'),(36,'Aishwarya',21,'Female','9876543228','2026-07-05'),(37,'Gokul',25,'Male','9876543229','2026-07-08');
/*!40000 ALTER TABLE `members` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-07-07 12:15:29
