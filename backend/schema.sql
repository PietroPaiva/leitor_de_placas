-- Banco do Leitor de Placas
-- Uso: mysql -u root -p < schema.sql

CREATE DATABASE IF NOT EXISTS leitor_placas;
USE leitor_placas;

-- Cada placa é guardada uma vez só
CREATE TABLE IF NOT EXISTS veiculos (
  id INT AUTO_INCREMENT PRIMARY KEY,
  placa VARCHAR(7) NOT NULL UNIQUE
);

-- Cada linha é uma permanência no estacionamento.
-- Enquanto o carro está dentro, a saída fica vazia (NULL).
CREATE TABLE IF NOT EXISTS estadias (
  id INT AUTO_INCREMENT PRIMARY KEY,
  veiculo_id INT NOT NULL,
  entrada DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  saida DATETIME NULL,
  FOREIGN KEY (veiculo_id) REFERENCES veiculos(id)
);

-- Usuário usado pelo backend (descomente e troque a senha).
-- A senha precisa ter 8+ caracteres, com maiúscula, minúscula, número e símbolo.
-- CREATE USER IF NOT EXISTS 'placas'@'localhost' IDENTIFIED BY 'troque_esta_senha';
-- GRANT ALL PRIVILEGES ON leitor_placas.* TO 'placas'@'localhost';
-- FLUSH PRIVILEGES;