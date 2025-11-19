# Changelog

Todos los cambios notables a este proyecto serán documentados en este archivo.

El formato está basado en [Keep a Changelog](https://keepachangelog.com/es/1.0.0/),
y este proyecto adhiere al [Versionado Semántico](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2025-11-19

### Añadido
- Implementación completa del juego Tres en Raya
- Interfaz de usuario en terminal con tablero visual
- Validación robusta de entrada del usuario
- Detección automática de victoria en filas, columnas y diagonales
- Detección de empates cuando el tablero está completo
- Manejo de excepciones personalizadas (`JuegoTerminacion`)
- Control de interrupciones con Ctrl+C
- Comandos especiales 'salir' y 'exit' para terminar el juego
- Soporte para múltiples partidas consecutivas
- Alternancia automática de turnos entre jugadores X y O
- Mensajes informativos claros para el usuario
- Documentación completa del código

### Características Técnicas
- Programación defensiva con validación completa de entrada
- Manejo de `ValueError` y `KeyboardInterrupt`
- Función `imprimir_tablero()` para visualización clara
- Función `comprobar_victoria()` optimizada para detectar todas las combinaciones ganadoras
- Función `tablero_lleno()` para detección de empates
- Función `pedir_movimiento()` con validación exhaustiva
- Estructura modular y fácil de mantener

### Probado
- ✅ Victoria en todas las combinaciones posibles (filas, columnas, diagonales)
- ✅ Detección correcta de empates
- ✅ Validación de entrada inválida
- ✅ Manejo de casillas ocupadas
- ✅ Funcionamiento de comandos especiales
- ✅ Control de interrupciones
- ✅ Partidas múltiples

### Documentación
- README.md completo con instrucciones de uso
- Comentarios detallados en el código
- Casos de prueba documentados