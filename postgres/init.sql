
CREATE TABLE IF NOT EXISTS usuarios (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    correo VARCHAR(150) UNIQUE NOT NULL,
    fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO usuarios (nombre, correo)
VALUES
    ('Karen', 'karen@proyecto.com'),
    ('Usuario de prueba', 'prueba@proyecto.com')
ON CONFLICT (correo) DO NOTHING;
