CREATE DATABASE IF NOT EXISTS dbglamping;
USE dbglamping;

-- 1. tipoidentificar
CREATE TABLE tipoidentificar (
    idtipoidentificacion INT AUTO_INCREMENT PRIMARY KEY,
    nombretipoidentificacion VARCHAR(50) NOT NULL
);

-- 2. cargo
CREATE TABLE cargo (
    idcargo INT AUTO_INCREMENT PRIMARY KEY,
    nombrecargo VARCHAR(100) NOT NULL
);

-- 3. servicio
CREATE TABLE servicio (
    idservicio INT AUTO_INCREMENT PRIMARY KEY,
    nombreservicio VARCHAR(100) NOT NULL
);

-- 4. metododepago
CREATE TABLE metododepago (
    idmetododepago INT AUTO_INCREMENT PRIMARY KEY,
    nombremetodo VARCHAR(100) NOT NULL
);

-- 5. tipodepago.
CREATE TABLE tipodepago (
    idpago INT AUTO_INCREMENT PRIMARY KEY,
    fechapago DATE,
    idmetododepago INT,
    FOREIGN KEY (idmetododepago) REFERENCES metododepago(idmetododepago)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);

-- 6. persona
CREATE TABLE persona (
    idpersona INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    apellido VARCHAR(100) NOT NULL,
    direccion VARCHAR(150),
    telefono VARCHAR(20),
    email VARCHAR(100),
    idtipoidentificacion INT,
    cedula VARCHAR(50),
    FOREIGN KEY (idtipoidentificacion) REFERENCES tipoidentificar(idtipoidentificacion)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);

-- 7. cliente
CREATE TABLE cliente (
    idcliente INT AUTO_INCREMENT PRIMARY KEY,
    idpersona INT,
    estado ENUM('Activo','Inactivo') DEFAULT 'Activo',
    FOREIGN KEY (idpersona) REFERENCES persona(idpersona)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);

-- 8. trabajador
CREATE TABLE trabajador (
    idtrabajador INT AUTO_INCREMENT PRIMARY KEY,
    idpersona INT,
    idcargo INT,
    estado ENUM('Activo','Inactivo') DEFAULT 'Activo',
    FOREIGN KEY (idpersona) REFERENCES persona(idpersona)
        ON DELETE CASCADE
        ON UPDATE CASCADE,
    FOREIGN KEY (idcargo) REFERENCES cargo(idcargo)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);

-- 9. tipohabitacion
CREATE TABLE tipohabitacion (
    idtipohabitacion INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    precio DECIMAL(10,2),
    imagen VARCHAR(255),
    estado ENUM('Disponible','No Disponible') DEFAULT 'Disponible'
);

-- 10. habitaciones
CREATE TABLE habitaciones (
    idhabitacion INT AUTO_INCREMENT PRIMARY KEY,
    numero VARCHAR(10) NOT NULL,
    idtipohabitacion INT,
    estado ENUM('Disponible','Ocupada','Mantenimiento') DEFAULT 'Disponible',
    FOREIGN KEY (idtipohabitacion) REFERENCES tipohabitacion(idtipohabitacion)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);

-- 11. paquete
CREATE TABLE paquete (
    idpaquete INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    descripcion TEXT,
    monto DECIMAL(10,2),
    imagen VARCHAR(255),
    estado ENUM('Activo','Inactivo') DEFAULT 'Activo',
    descuento DECIMAL(5,2),
    numeropersonas INT
);

-- 12. producto
CREATE TABLE producto (
    idproducto INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    precio DECIMAL(10,2),
    idservicio INT,
    estado ENUM('Activo','Inactivo') DEFAULT 'Activo',
    FOREIGN KEY (idservicio) REFERENCES servicio(idservicio)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);

-- 13. paquetehabitaciones
CREATE TABLE paquetehabitaciones (
    idpaquetehabitacion INT AUTO_INCREMENT PRIMARY KEY,
    idhabitacion INT,
    idpaquete INT,
    cantidad INT,
    subtotal DECIMAL(10,2),
    FOREIGN KEY (idhabitacion) REFERENCES habitaciones(idhabitacion)
        ON DELETE CASCADE
        ON UPDATE CASCADE,
    FOREIGN KEY (idpaquete) REFERENCES paquete(idpaquete)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);

-- 14. productopaquete
CREATE TABLE productopaquete (
    idproductopaquete INT AUTO_INCREMENT PRIMARY KEY,
    idpaquete INT,
    idproducto INT,
    cantidad INT,
    subtotal DECIMAL(10,2),
    FOREIGN KEY (idpaquete) REFERENCES paquete(idpaquete)
        ON DELETE CASCADE
        ON UPDATE CASCADE,
    FOREIGN KEY (idproducto) REFERENCES producto(idproducto)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);

-- 15. factura
CREATE TABLE factura (
    idfactura INT AUTO_INCREMENT PRIMARY KEY,
    fecha DATE,
    monto DECIMAL(10,2),
    idtipodepago INT NOT NULL,
    FOREIGN KEY (idtipodepago) REFERENCES tipodepago(idpago)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);

-- 16. reservas
CREATE TABLE reservas (
    idreserva INT AUTO_INCREMENT PRIMARY KEY,
    idcliente INT,
    idtrabajador INT,
    idpaquete INT,
    fechareserva DATE,
    fechaingreso DATE,
    fechasalida DATE,
    idfactura INT,
    FOREIGN KEY (idcliente) REFERENCES cliente(idcliente)
        ON DELETE CASCADE
        ON UPDATE CASCADE,
    FOREIGN KEY (idtrabajador) REFERENCES trabajador(idtrabajador)
        ON DELETE CASCADE
        ON UPDATE CASCADE,
    FOREIGN KEY (idpaquete) REFERENCES paquete(idpaquete)
        ON DELETE CASCADE
        ON UPDATE CASCADE,
    FOREIGN KEY (idfactura) REFERENCES factura(idfactura)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);

-- 17. usuarios
CREATE TABLE usuarios (
    idusuario INT AUTO_INCREMENT PRIMARY KEY,
    idpersona INT NOT NULL,
    usuario VARCHAR(50) NOT NULL UNIQUE,
    contrasena VARCHAR(255) NOT NULL,
    estado ENUM('Activo','Inactivo') DEFAULT 'Activo',
    fechacreacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    ultimoacceso TIMESTAMP NULL,
    FOREIGN KEY (idpersona) REFERENCES persona(idpersona)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);

-- 18. roles
CREATE TABLE roles (
    idrol INT AUTO_INCREMENT PRIMARY KEY,
    nombrerol VARCHAR(100) NOT NULL UNIQUE,
    estado ENUM('Activo','Inactivo') DEFAULT 'Activo',
    idusuario INT,
    fechacreacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (idusuario) REFERENCES usuarios(idusuario)
        ON DELETE SET NULL
        ON UPDATE CASCADE
);

-- 19. permisos
CREATE TABLE permisos (
    idpermiso INT AUTO_INCREMENT PRIMARY KEY,
    nombrepermiso VARCHAR(100) NOT NULL UNIQUE,
    estado ENUM('Activo','Inactivo') DEFAULT 'Activo',
    descripcion TEXT,
    fechacreacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 20. rolespermisos (tabla intermedia)
CREATE TABLE rolespermisos (
    idrolpermiso INT AUTO_INCREMENT PRIMARY KEY,
    idrol INT NOT NULL,
    idpermiso INT NOT NULL,
    fechaasignacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (idrol) REFERENCES roles(idrol)
        ON DELETE CASCADE
        ON UPDATE CASCADE,
    FOREIGN KEY (idpermiso) REFERENCES permisos(idpermiso)
        ON DELETE CASCADE
        ON UPDATE CASCADE,
    UNIQUE KEY unique_rol_permiso (idrol, idpermiso)
);

