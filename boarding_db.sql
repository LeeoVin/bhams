-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Dec 11, 2025 at 11:18 AM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.0.30

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `boarding_db`
--

-- --------------------------------------------------------

--
-- Table structure for table `admin`
--

CREATE TABLE `admin` (
  `admin_id` int(11) NOT NULL,
  `admin_name` varchar(100) NOT NULL,
  `admin_pass` varchar(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `admin`
--

INSERT INTO `admin` (`admin_id`, `admin_name`, `admin_pass`) VALUES
(0, 'Admin', 'pass123');

-- --------------------------------------------------------

--
-- Table structure for table `payments`
--

CREATE TABLE `payments` (
  `payment_id` int(11) NOT NULL,
  `tenant_id` int(11) NOT NULL,
  `payment_date` date NOT NULL,
  `amount` decimal(10,2) NOT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `payments`
--

INSERT INTO `payments` (`payment_id`, `tenant_id`, `payment_date`, `amount`, `created_at`) VALUES
(1, 0, '2025-11-22', 960.00, '2025-11-22 04:10:31'),
(2, 0, '2025-08-10', 900.00, '2025-11-22 04:16:56'),
(3, 0, '2025-09-10', 900.00, '2025-11-22 04:16:56'),
(4, 0, '2025-10-10', 900.00, '2025-11-22 04:16:56'),
(5, 0, '2025-08-20', 850.00, '2025-11-22 04:16:56'),
(6, 0, '2025-09-20', 850.00, '2025-11-22 04:16:56'),
(7, 0, '2025-10-20', 850.00, '2025-11-22 04:16:56'),
(8, 0, '2025-08-02', 960.00, '2025-11-22 04:16:56'),
(9, 0, '2025-09-02', 960.00, '2025-11-22 04:16:57'),
(10, 0, '2025-10-02', 960.00, '2025-11-22 04:16:57'),
(11, 0, '2025-11-22', 850.00, '2025-11-22 04:17:51'),
(12, 0, '2025-11-22', 1000.00, '2025-11-22 04:18:08'),
(13, 0, '2025-11-26', 960.00, '2025-11-25 14:52:28'),
(14, 0, '2025-12-02', 960.00, '2025-12-02 09:00:57'),
(15, 0, '2025-12-02', 900.00, '2025-12-02 09:09:07'),
(16, 0, '2025-12-04', 850.00, '2025-12-04 04:16:52'),
(17, 0, '2025-12-04', 960.00, '2025-12-04 04:18:07'),
(18, 0, '2025-12-09', 850.00, '2025-12-09 09:15:03'),
(19, 0, '2025-12-09', 850.00, '2025-12-09 09:15:23'),
(20, 0, '2025-12-09', 850.00, '2025-12-09 09:15:48'),
(21, 0, '2025-12-09', 850.00, '2025-12-09 09:15:52'),
(22, 0, '2025-12-09', 850.00, '2025-12-09 09:15:55'),
(23, 0, '2025-12-09', 850.00, '2025-12-09 09:15:59'),
(24, 0, '2025-12-09', 700.00, '2025-12-09 09:17:53'),
(25, 0, '2025-12-09', 400.00, '2025-12-09 09:29:33'),
(26, 0, '2025-12-09', 1600.00, '2025-12-09 09:30:16'),
(27, 0, '2024-12-02', 800.00, '2025-12-09 09:54:18'),
(28, 0, '2025-01-02', 800.00, '2025-12-09 09:54:18'),
(29, 0, '2025-02-02', 800.00, '2025-12-09 09:54:18'),
(30, 0, '2025-03-02', 800.00, '2025-12-09 09:54:18'),
(31, 0, '2025-04-02', 800.00, '2025-12-09 09:54:18'),
(32, 0, '2025-05-02', 800.00, '2025-12-09 09:54:18'),
(33, 0, '2025-06-02', 800.00, '2025-12-09 09:54:18'),
(34, 0, '2025-07-02', 800.00, '2025-12-09 09:54:18'),
(35, 0, '2025-08-02', 800.00, '2025-12-09 09:54:18'),
(36, 0, '2025-12-09', 800.00, '2025-12-09 09:56:20'),
(37, 0, '2025-12-10', 800.00, '2025-12-09 10:01:17'),
(38, 0, '2025-12-10', 900.00, '2025-12-09 10:08:43'),
(39, 0, '2025-12-10', 850.00, '2025-12-09 11:16:07'),
(40, 0, '2025-12-10', 860.00, '2025-12-09 14:08:27'),
(41, 0, '2025-12-10', 860.00, '2025-12-09 14:08:33'),
(42, 0, '2025-12-10', 860.00, '2025-12-09 14:12:14'),
(43, 0, '2025-12-10', 50.00, '2025-12-09 14:12:31'),
(44, 0, '2025-12-10', 50.00, '2025-12-09 14:12:37'),
(45, 0, '2025-12-10', 50.00, '2025-12-09 14:12:54'),
(46, 0, '2025-12-10', 50.00, '2025-12-09 14:13:17'),
(47, 0, '2025-12-10', 50.00, '2025-12-09 14:13:31'),
(48, 0, '2025-12-10', 50.00, '2025-12-09 14:17:11'),
(49, 0, '2025-12-10', 50.00, '2025-12-09 14:19:29'),
(50, 0, '2025-12-10', 50.00, '2025-12-09 14:24:09'),
(51, 0, '2025-12-10', 50.00, '2025-12-09 14:34:00'),
(52, 0, '2025-12-10', 50.00, '2025-12-10 08:13:26'),
(53, 0, '2025-12-10', 50.00, '2025-12-10 08:13:35'),
(54, 0, '2025-12-10', 51790.00, '2025-12-10 08:17:59'),
(55, 0, '2025-12-11', 60000.00, '2025-12-10 22:32:30'),
(56, 0, '2025-12-11', 3600.00, '2025-12-11 04:07:08');

-- --------------------------------------------------------

--
-- Table structure for table `payment_history`
--

CREATE TABLE `payment_history` (
  `payhistory_id` int(11) NOT NULL,
  `tenant_id` int(11) NOT NULL,
  `payment_id` int(11) NOT NULL,
  `payment_dates` date NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `payment_history`
--

INSERT INTO `payment_history` (`payhistory_id`, `tenant_id`, `payment_id`, `payment_dates`) VALUES
(1, 4, 1, '2025-11-22'),
(2, 2, 2, '2025-08-10'),
(3, 2, 3, '2025-09-10'),
(4, 2, 4, '2025-10-10'),
(5, 3, 5, '2025-08-20'),
(6, 3, 6, '2025-09-20'),
(7, 3, 7, '2025-10-20'),
(8, 4, 8, '2025-08-02'),
(9, 4, 9, '2025-09-02'),
(10, 4, 10, '2025-10-02'),
(11, 3, 11, '2025-11-22'),
(12, 2, 12, '2025-11-22'),
(13, 4, 13, '2025-11-26'),
(14, 4, 14, '2025-12-02'),
(15, 2, 15, '2025-12-02'),
(16, 6, 16, '2025-12-04'),
(17, 4, 17, '2025-12-04'),
(18, 8, 18, '2025-12-09'),
(19, 8, 19, '2025-12-09'),
(20, 8, 20, '2025-12-09'),
(21, 8, 21, '2025-12-09'),
(22, 8, 22, '2025-12-09'),
(23, 8, 23, '2025-12-09'),
(24, 9, 24, '2025-12-09'),
(26, 10, 26, '2025-12-09'),
(27, 11, 19, '2024-12-02'),
(28, 11, 20, '2025-01-02'),
(29, 11, 21, '2025-02-02'),
(30, 11, 22, '2025-03-02'),
(31, 11, 23, '2025-04-02'),
(32, 11, 24, '2025-05-02'),
(33, 11, 25, '2025-06-02'),
(34, 11, 26, '2025-07-02'),
(35, 11, 27, '2025-08-02'),
(36, 11, 36, '2025-12-09'),
(37, 11, 37, '2025-12-10'),
(38, 12, 38, '2025-12-10'),
(39, 6, 39, '0000-00-00'),
(40, 15, 40, '0000-00-00'),
(41, 15, 41, '0000-00-00'),
(42, 15, 42, '0000-00-00'),
(43, 16, 43, '0000-00-00'),
(44, 16, 44, '0000-00-00'),
(45, 15, 45, '0000-00-00'),
(46, 16, 46, '0000-00-00'),
(47, 16, 47, '0000-00-00'),
(48, 16, 48, '0000-00-00'),
(49, 16, 49, '0000-00-00'),
(50, 17, 50, '0000-00-00'),
(51, 18, 51, '2025-12-10'),
(52, 4, 52, '0000-00-00'),
(53, 6, 53, '0000-00-00'),
(54, 4, 54, '0000-00-00'),
(55, 6, 55, '0000-00-00'),
(56, 14, 56, '0000-00-00');

-- --------------------------------------------------------

--
-- Table structure for table `tenants`
--

CREATE TABLE `tenants` (
  `tenant_id` int(11) NOT NULL,
  `first_name` varchar(100) NOT NULL,
  `last_name` varchar(100) NOT NULL,
  `room_number` varchar(20) NOT NULL,
  `contact` int(100) NOT NULL,
  `move_in` date NOT NULL,
  `move_out` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `monthly_rent` decimal(10,2) NOT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `tenant_status` varchar(20) NOT NULL,
  `last_paid` date DEFAULT NULL,
  `balance` decimal(10,2) NOT NULL,
  `deposit` decimal(10,2) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tenants`
--

INSERT INTO `tenants` (`tenant_id`, `first_name`, `last_name`, `room_number`, `contact`, `move_in`, `move_out`, `monthly_rent`, `created_at`, `tenant_status`, `last_paid`, `balance`, `deposit`) VALUES
(2, 'Mitch', 'Reyes', '002', 2147483000, '2019-09-10', '2025-12-07 06:35:12', 900.00, '2025-12-07 06:35:12', 'Archived', '2025-12-02', 0.00, 1800.00),
(3, 'Leah', 'Santos', '02', 2147483647, '2025-11-20', '2025-12-07 06:35:12', 850.00, '2025-12-07 06:35:12', 'Archived', '2025-11-22', 0.00, 1700.00),
(4, 'Mark', 'Ramos', '03', 2147483647, '2020-10-02', '2025-12-10 08:17:59', 960.00, '2025-12-10 08:17:59', 'Renting', '2025-12-10', 0.00, 1920.00),
(5, 'Hana', 'Lascunah', '009', 2147483647, '2020-03-02', '2025-12-07 06:35:13', 700.00, '2025-12-07 06:35:13', 'Archived', '2025-11-20', 0.00, 1400.00),
(6, 'Sara', 'Alcantara', '005', 2147483647, '2020-03-11', '2025-12-10 22:46:29', 850.00, '2025-12-10 22:46:29', 'Renting', '2025-12-11', -3950.00, 1700.00),
(11, 'Maya', 'Alcantara', '010', 2147483647, '2024-11-02', '2025-12-10 08:13:12', 800.00, '2025-12-10 08:13:12', 'Renting', '2025-12-10', 250.00, 1600.00),
(14, 'Anthony', 'Cruz', '014', 2147483647, '2025-06-12', '2025-12-11 04:07:08', 900.00, '2025-12-11 04:07:08', 'Renting', '2025-12-11', 0.00, 1800.00),
(15, 'Mayumi', 'Sanchez', '006', 2147483647, '2025-08-25', '2025-12-10 22:46:30', 860.00, '2025-12-10 22:46:30', 'Renting', '2025-12-10', -910.00, 1720.00),
(18, 'Justine', 'Hernandez', '014', 2147483647, '2025-09-23', '2025-12-09 10:00:00', 800.00, '2025-12-10 08:18:09', 'Archived', '2025-12-10', 750.00, 1600.00),
(19, 'Maria', 'Delos Santos', '015', 2147483647, '2025-12-09', '2025-12-10 10:00:00', 700.00, '2025-12-11 04:07:50', 'Archived', NULL, -700.00, 1400.00),
(20, 'Hana', 'Lovitos', '008', 2147483, '2025-12-11', '2025-12-11 04:12:01', 700.00, '2025-12-11 04:12:01', 'Renting', NULL, -700.00, 1400.00);

--
-- Indexes for dumped tables
--

--
-- Indexes for table `admin`
--
ALTER TABLE `admin`
  ADD PRIMARY KEY (`admin_id`);

--
-- Indexes for table `payments`
--
ALTER TABLE `payments`
  ADD PRIMARY KEY (`payment_id`);

--
-- Indexes for table `payment_history`
--
ALTER TABLE `payment_history`
  ADD PRIMARY KEY (`payhistory_id`);

--
-- Indexes for table `tenants`
--
ALTER TABLE `tenants`
  ADD PRIMARY KEY (`tenant_id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `payments`
--
ALTER TABLE `payments`
  MODIFY `payment_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=57;

--
-- AUTO_INCREMENT for table `payment_history`
--
ALTER TABLE `payment_history`
  MODIFY `payhistory_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=57;

--
-- AUTO_INCREMENT for table `tenants`
--
ALTER TABLE `tenants`
  MODIFY `tenant_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=21;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
