-- ======================================================
-- BASE DE DATOS
-- ======================================================
CREATE DATABASE IF NOT EXISTS proyecto_db;
USE proyecto_db;

-- ======================================================
-- TABLA USUARIOS
-- ======================================================
CREATE TABLE usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100),
    correo VARCHAR(150) UNIQUE,
    contrasena VARCHAR(255),
    rol ENUM('administrador','gerente','asistente'),
    creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);