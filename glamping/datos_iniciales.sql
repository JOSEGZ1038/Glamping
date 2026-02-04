-- DATOS INICIALES PARA GLAMPING

-- tipoidentificar
INSERT INTO tipoidentificar (nombretipoidentificacion) VALUES ('Cédula'), ('Pasaporte'), ('DNI');

-- cargo
INSERT INTO cargo (nombrecargo) VALUES ('Gerente'), ('Recepcionista'), ('Limpieza');

-- servicio
INSERT INTO servicio (nombreservicio) VALUES ('Spa'), ('Restaurante'), ('Piscina');

-- metododepago
INSERT INTO metododepago (nombremetodo) VALUES ('Efectivo'), ('Tarjeta'), ('Transferencia');

-- DATOS INICIALES PARA GLAMPING

-- tipoidentificar
INSERT INTO tipoidentificar (nombretipoidentificacion) VALUES 
('Cédula de Ciudadanía'),
-- DATOS INICIALES PARA GLAMPING

-- tipoidentificar
INSERT INTO tipoidentificar (nombretipoidentificacion) VALUES 
('Cédula de Ciudadanía'),
('Tarjeta de Identidad'),
('Pasaporte');

-- cargo
INSERT INTO cargo (nombrecargo) VALUES 
('Administrador'),
('Recepcionista'),
('Housekeeping'),
('Gerente'),
('Mantenimiento'),
('Seguridad');

-- servicio
INSERT INTO servicio (nombreservicio) VALUES 
('Spa'),
('Restaurant'),
('Bar'),
('Piscina'),
('Gimnasio'),
('Tours'),
('Transporte'),
('Lavandería');

-- metododepago
INSERT INTO metododepago (nombremetodo) VALUES 
('Efectivo'),
('Tarjeta de Crédito'),
('Tarjeta de Débito'),
('Transferencia Bancaria'),
('PSE'),
('Nequi'),
('Daviplata');

-- tipohabitacion
INSERT INTO tipohabitacion (nombre, precio, estado) VALUES 
('Habitación Estándar', 150000.00, 'Disponible'),
('Habitación Deluxe', 250000.00, 'Disponible'),
('Suite Junior', 350000.00, 'Disponible'),
('Suite Presidencial', 500000.00, 'Disponible'),
('Cabaña Familiar', 400000.00, 'Disponible');

-- habitaciones
INSERT INTO habitaciones (numero, idtipohabitacion, estado) VALUES 
('101', 1, 'Disponible'),
('102', 1, 'Disponible'),
('103', 1, 'Disponible'),
('201', 2, 'Disponible'),
('202', 2, 'Disponible'),
('301', 3, 'Disponible'),
('401', 4, 'Disponible'),
('C01', 5, 'Disponible'),
('C02', 5, 'Disponible');

-- paquete
INSERT INTO paquete (nombre, descripcion, monto, estado, descuento, numeropersonas) VALUES 
('Escapada Romántica', 'Paquete especial para parejas incluye cena romántica y spa', 450000.00, 'Activo', 10.00, 2),
('Aventura Familiar', 'Paquete familiar con actividades para toda la familia', 800000.00, 'Activo', 15.00, 4),
('Relax Total', 'Paquete de relajación con spa completo y masajes', 350000.00, 'Activo', 5.00, 1),
('Fin de Semana Ejecutivo', 'Paquete para ejecutivos con servicios premium', 600000.00, 'Activo', 8.00, 1);

-- producto
INSERT INTO producto (nombre, precio, idservicio, estado) VALUES 
('Masaje Relajante', 80000.00, 1, 'Activo'),
('Facial Hidratante', 60000.00, 1, 'Activo'),
('Cena Gourmet', 120000.00, 2, 'Activo'),
('Almuerzo Ejecutivo', 45000.00, 2, 'Activo'),
('Cocktail Premium', 25000.00, 3, 'Activo'),
('Tour Ecológico', 95000.00, 6, 'Activo'),
('Transporte Aeropuerto', 50000.00, 7, 'Activo'),
('Servicio de Lavandería', 15000.00, 8, 'Activo');

-- permisos
INSERT INTO permisos (nombrepermiso, estado, descripcion) VALUES ('Ver dashboard', 'Activo', 'Acceso al dashboard');

-- rolespermisos
INSERT INTO rolespermisos (idrol, idpermiso) VALUES (1, 1);
('Tarjeta de Identidad'),
