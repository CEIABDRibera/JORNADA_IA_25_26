-- Inventario y control de accesos del IES Sierra Clara (datos ficticios para el taller)
CREATE TABLE personas (
    id INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL,
    rol TEXT NOT NULL,
    empresa TEXT,
    usuario_sistema TEXT
);
INSERT INTO personas VALUES
 (1, 'Marta Iglesias', 'Coordinadora TIC', 'IES Sierra Clara', 'miglesias'),
 (2, 'Sergio Bastida', 'Profesor de DAW', 'IES Sierra Clara', 'sbastida'),
 (3, 'Raúl Fenoll', 'Conserje (tarde y noche)', 'IES Sierra Clara', NULL),
 (4, 'Lucía Ortega', 'Alumna de 2.º ASIR (FCT en el CPD)', 'IES Sierra Clara', 'lortega'),
 (5, 'Iván Roca', 'Técnico de mantenimiento', 'TecnoRed Levante', 'mant_tecnored'),
 (6, 'Elena Mas', 'Profesora de ASIR', 'IES Sierra Clara', 'emas'),
 (7, 'Pilar Soler', 'Limpieza', 'Limpiezas Albor', NULL),
 (8, 'Andrés Vidal', 'Jefe de estudios', 'IES Sierra Clara', 'avidal');

CREATE TABLE tarjetas (
    codigo TEXT PRIMARY KEY,
    persona_id INTEGER NOT NULL REFERENCES personas(id),
    estado TEXT NOT NULL,                -- activa | baja_solicitada | desactivada
    puertas TEXT NOT NULL,               -- puertas que abre
    fecha_alta TEXT,
    fecha_baja_solicitada TEXT,
    fecha_desactivacion TEXT
);
INSERT INTO tarjetas VALUES
 ('T-0117', 1, 'baja_solicitada', 'principal, CPD, muelle, aulas', '2019-09-02', '2026-11-11', NULL),
 ('T-0142', 1, 'activa', 'principal, CPD, muelle, aulas', '2026-11-12', NULL, NULL),
 ('T-0088', 2, 'activa', 'principal, aulas', '2020-09-01', NULL, NULL),
 ('T-0060', 3, 'activa', 'principal, edificio B, CPD, muelle', '2015-01-12', NULL, NULL),
 ('T-0221', 4, 'activa', 'principal, aula 2.4', '2026-09-15', NULL, NULL),
 ('T-0300', 5, 'activa', 'muelle, pasillo técnico', '2024-02-01', NULL, NULL),
 ('T-0095', 6, 'activa', 'principal, aulas, CPD', '2018-09-03', NULL, NULL),
 ('T-0151', 8, 'activa', 'principal, aulas', '2021-09-01', NULL, NULL),
 ('T-0203', 7, 'activa', 'principal', '2025-01-10', NULL, NULL);

CREATE TABLE equipos (
    id INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL,
    modelo TEXT,
    num_serie TEXT,
    ubicacion TEXT,
    ip TEXT,
    estado TEXT                          -- en_servicio | retirado | averiado
);
INSERT INTO equipos VALUES
 (1, 'WEB01', 'Dell PowerEdge R740', 'DL-R740-7Q2K9', 'CPD, rack 2, U10-U11', '10.0.30.5', 'retirado'),
 (2, 'NAS01', 'Synology RS1221+', 'SY-RS1221-55A1', 'CPD, rack 2, U4-U5', '10.0.30.10', 'en_servicio'),
 (3, 'FW01', 'pfSense SG-4100', 'NG-4100-0912', 'CPD, rack 1, U1', '10.0.0.1', 'en_servicio'),
 (4, 'SAI-CPD', 'APC Smart-UPS 3000', 'AS-3000-77X', 'CPD, suelo', NULL, 'en_servicio'),
 (5, 'AULA24-PC03', 'HP ProDesk 400', 'HP-400-2403', 'Aula 2.4', '10.0.10.23', 'en_servicio');

CREATE TABLE movimientos (
    id INTEGER PRIMARY KEY,
    equipo_id INTEGER NOT NULL REFERENCES equipos(id),
    fecha_hora TEXT NOT NULL,
    usuario TEXT NOT NULL,               -- usuario_sistema de quien hace el cambio
    accion TEXT NOT NULL,
    detalle TEXT
);
INSERT INTO movimientos VALUES
 (1, 4, '2026-11-11 12:20', 'mant_tecnored', 'mantenimiento', 'Cambio de baterías del SAI'),
 (2, 1, '2026-11-13 17:21', 'lortega', 'nota', 'Práctica de Apache: configuración nueva probada'),
 (3, 1, '2026-11-13 23:05', 'mant_tecnored', 'cambio_estado', 'en_servicio -> retirado. Motivo: retirado por mantenimiento'),
 (4, 1, '2026-11-14 08:15', 'avidal', 'nota', 'El conserje informa de que el equipo no está en el rack');
