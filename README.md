CREATE TABLE usuario (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    tipo_identificacion VARCHAR(2) NOT NULL,
    numero_identificacion VARCHAR(20) UNIQUE NOT NULL,
    correo_electronico VARCHAR(100),
    telefono VARCHAR(20),
    direccion TEXT,
    provincia VARCHAR(50),
    canton VARCHAR(50),
    distrito VARCHAR(50),
    codigo_postal VARCHAR(10),
    tipo_usuario VARCHAR(10) NOT NULL,
    fecha_registro DATETIME
);

CREATE TABLE factura (
    id INT AUTO_INCREMENT PRIMARY KEY,
    numero_factura VARCHAR(20) UNIQUE NOT NULL,
    usuario_id INT NOT NULL,
    fecha_emision DATETIME NOT NULL,
    condicion_venta VARCHAR(2) NOT NULL,
    plazo_credito INT DEFAULT 0,
    medio_pago VARCHAR(2) NOT NULL,
    moneda VARCHAR(3) DEFAULT 'CRC',
    tipo_cambio DECIMAL(10,4) DEFAULT 1.0000,
    subtotal DECIMAL(12,2) NOT NULL,
    descuento DECIMAL(12,2) DEFAULT 0.00,
    impuesto DECIMAL(12,2) DEFAULT 0.00,
    total DECIMAL(12,2) NOT NULL,
    clave_hacienda VARCHAR(50),
    estado VARCHAR(15) DEFAULT 'pendiente',
    fecha_envio DATETIME,
    FOREIGN KEY (usuario_id) REFERENCES usuario(id)
);


INSERT INTO usuario (nombre, tipo_identificacion, numero_identificacion, correo_electronico, tipo_usuario)
VALUES
('Comercial XYZ', '02', '3101234567', 'info@xyz.com', 'emisor'),
('Juan Pérez', '01', '115480322', 'juanperez@gmail.com', 'receptor');

INSERT INTO factura (numero_factura, usuario_id, fecha_emision, condicion_venta, plazo_credito, medio_pago, subtotal, descuento, impuesto, total, estado)
VALUES
('F001-00001', 1, NOW(), '01', 0, '01', 10000.00, 0.00, 1300.00, 11300.00, 'pendiente'),
('F001-00002', 2, NOW(), '02', 15, '02', 5000.00, 0.00, 650.00, 5650.00, 'enviada');
