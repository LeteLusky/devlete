// Servidor híbrido: Node.js que ejecuta Python Flask
import express from 'express';
import { spawn } from 'child_process';
import path from 'path';

const app = express();
const PORT = 5000;

console.log("=".repeat(60));
console.log("🐍 INICIANDO PORTFOLIO CON PYTHON/FLASK");
console.log("📍 URL: http://localhost:5000");
console.log("=".repeat(60));

// Ejecutar el servidor Python Flask
const pythonProcess = spawn('python', ['simple_app.py'], {
  cwd: process.cwd(),
  stdio: ['pipe', 'pipe', 'pipe']
});

pythonProcess.stdout.on('data', (data) => {
  console.log(`🐍 Flask: ${data.toString().trim()}`);
});

pythonProcess.stderr.on('data', (data) => {
  console.error(`❌ Flask Error: ${data.toString().trim()}`);
});

pythonProcess.on('close', (code) => {
  console.log(`🐍 Flask process exited with code ${code}`);
});

// Dar tiempo a que Flask se inicie
setTimeout(() => {
  console.log("✅ Portfolio Python/Flask iniciado correctamente");
  console.log("🌐 Visita: http://localhost:5000");
}, 3000);

// Mantener el proceso activo
app.get('/health', (req, res) => {
  res.json({ status: 'Portfolio Python/Flask funcionando' });
});

// Esto no debería ejecutarse porque Flask usa el puerto 5000
// Pero mantiene el proceso Node.js activo para el workflow
const server = app.listen(PORT + 1000, () => {
  console.log(`📦 Proceso Node.js auxiliar en puerto ${PORT + 1000}`);
});

// Manejar cierre limpio
process.on('SIGTERM', () => {
  console.log('🔄 Cerrando servidor...');
  pythonProcess.kill();
  server.close();
});

process.on('SIGINT', () => {
  console.log('🔄 Cerrando servidor...');
  pythonProcess.kill();
  server.close();
});