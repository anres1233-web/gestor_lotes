CREATE DATABASE IF NOT EXISTS registro_semillas CHARACTER SET utf8mb4;
USE registro_semillas;

CREATE TABLE IF NOT EXISTS lotes (
    id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    cultivo VARCHAR(255) NOT NULL,
    area_m2 DOUBLE NOT NULL,
    descripcion TEXT NOT NULL,
    cantidad_semillas INT NOT NULL,
    CONSTRAINT cantidad_positiva CHECK (cantidad_semillas > 0)
);
