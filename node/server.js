
const express = require('express');
const { Pool } = require('pg');

const app = express();
const PORT = 3000;

const pool = new Pool({
    host: process.env.DB_HOST,
    user: process.env.DB_USER,
    password: process.env.DB_PASSWORD,
    database: process.env.DB_NAME,
    port: process.env.DB_PORT
});

app.get('/', (req, res) => {
    res.send('¡Aplicacion Node.js funcionando correctamente!');
});

app.get('/db', async (req, res) => {
    try {
        const resultado = await pool.query('SELECT NOW()');
        res.json({
            mensaje: 'Conexion con PostgreSQL exitosa',
            fecha: resultado.rows[0].now
        });
    } catch (error) {
        res.status(500).json({
            error: 'No se pudo conectar con PostgreSQL'
        });
    }
});

app.listen(PORT, '0.0.0.0', () => {
    console.log(`Servidor ejecutandose en el puerto ${PORT}`);
});
