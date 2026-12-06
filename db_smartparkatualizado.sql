-- --------------------------------------------------------
-- Servidor:                     127.0.0.1
-- Versão do servidor:           8.0.46 - MySQL Community Server - GPL
-- OS do Servidor:               Win64
-- HeidiSQL Versão:              12.21.0.7344
-- --------------------------------------------------------

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET NAMES utf8 */;
/*!50503 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;


-- Copiando estrutura do banco de dados para db_smartpark
CREATE DATABASE IF NOT EXISTS `db_smartpark` /*!40100 DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci */ /*!80016 DEFAULT ENCRYPTION='N' */;
USE `db_smartpark`;

-- Copiando estrutura para tabela db_smartpark.movimentacoes
CREATE TABLE IF NOT EXISTS `movimentacoes` (
  `id_movimentacao` int NOT NULL AUTO_INCREMENT,
  `entrada` datetime NOT NULL,
  `saida` datetime NOT NULL,
  `valor` decimal(10,2) NOT NULL,
  `placa` varchar(10) DEFAULT NULL,
  `modelo` varchar(50) DEFAULT NULL,
  PRIMARY KEY (`id_movimentacao`)
) ENGINE=InnoDB AUTO_INCREMENT=11 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- Copiando dados para a tabela db_smartpark.movimentacoes: ~3 rows (aproximadamente)
DELETE FROM `movimentacoes`;
INSERT INTO `movimentacoes` (`id_movimentacao`, `entrada`, `saida`, `valor`, `placa`, `modelo`) VALUES
	(8, '2026-12-05 10:50:35', '2026-12-05 10:50:46', 10.00, '4444', 'jeta'),
	(9, '2026-12-05 10:52:53', '2026-12-05 10:53:18', 10.00, '1111', 'corolla'),
	(10, '2026-12-05 11:05:09', '2026-12-05 11:05:26', 15.00, '1111', 'bmw');

-- Copiando estrutura para tabela db_smartpark.veiculos
CREATE TABLE IF NOT EXISTS `veiculos` (
  `id_veiculos` int NOT NULL AUTO_INCREMENT,
  `modelo` varchar(50) NOT NULL,
  `placa` varchar(10) NOT NULL,
  PRIMARY KEY (`id_veiculos`)
) ENGINE=InnoDB AUTO_INCREMENT=17 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- Copiando dados para a tabela db_smartpark.veiculos: ~1 rows (aproximadamente)
DELETE FROM `veiculos`;
INSERT INTO `veiculos` (`id_veiculos`, `modelo`, `placa`) VALUES
	(13, 'versa', '3322');

/*!40103 SET TIME_ZONE=IFNULL(@OLD_TIME_ZONE, 'system') */;
/*!40101 SET SQL_MODE=IFNULL(@OLD_SQL_MODE, '') */;
/*!40014 SET FOREIGN_KEY_CHECKS=IFNULL(@OLD_FOREIGN_KEY_CHECKS, 1) */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40111 SET SQL_NOTES=IFNULL(@OLD_SQL_NOTES, 1) */;
