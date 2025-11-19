# 🎮 Tres en Raya (Tic-Tac-Toe)

Un juego completo de Tres en Raya desarrollado en Python con manejo avanzado de excepciones y validación robusta de entrada.

## 📋 Descripción

Este proyecto implementa el clásico juego de Tres en Raya (Tic-Tac-Toe) en la terminal, diseñado como práctica educativa con énfasis en:
- Manejo de excepciones personalizadas
- Validación de entrada del usuario
- Programación defensiva
- Interfaz de usuario clara y amigable

## 🎯 Características

- ✅ **Interfaz visual clara**: Tablero de 3×3 con separadores visuales
- ✅ **Validación completa**: Control de entrada inválida, posiciones ocupadas y fuera de rango
- ✅ **Manejo de excepciones**: Control de `KeyboardInterrupt` y excepciones personalizadas
- ✅ **Detección automática**: Victoria en filas, columnas y diagonales, además de empates
- ✅ **Comandos especiales**: Opción de salir escribiendo 'salir' o 'exit' en cualquier momento
- ✅ **Partidas múltiples**: Opción de jugar múltiples partidas consecutivas
- ✅ **Turnos alternados**: Control automático entre jugadores X y O

## 🚀 Instalación y Uso

### Requisitos
- Python 3.6 o superior
- No requiere librerías externas

### Ejecución
```bash
# Clonar el repositorio
git clone https://github.com/tu-usuario/tres-en-raya.git
cd tres-en-raya

# Ejecutar el juego
python practico_completo.py
```

## 🎲 Cómo Jugar

1. **Inicio**: El juego mostrará un tablero vacío numerado del 1 al 9
2. **Turnos**: Los jugadores alternan entre X y O
3. **Movimientos**: Ingresa un número del 1 al 9 para elegir la casilla
4. **Objetivo**: Consigue tres símbolos iguales en línea (horizontal, vertical o diagonal)
5. **Salir**: Escribe 'salir' o presiona Ctrl+C en cualquier momento

### Ejemplo de Tablero
```
 1 | 2 | 3 
-----------
 4 | 5 | 6 
-----------
 7 | 8 | 9 
```

## 🔧 Estructura del Código

### Funciones Principales

- **`imprimir_tablero(tablero)`**: Muestra el estado actual del tablero
- **`comprobar_victoria(tablero, jugador)`**: Verifica si un jugador ha ganado
- **`tablero_lleno(tablero)`**: Detecta empates cuando el tablero está completo
- **`pedir_movimiento(tablero, jugador)`**: Maneja la entrada del usuario con validación
- **`partida()`**: Controla el flujo de una partida completa
- **`main()`**: Función principal con manejo de múltiples partidas

### Excepciones Personalizadas

- **`JuegoTerminacion`**: Excepción para terminar el juego de forma controlada

## 🧪 Casos de Prueba

El código ha sido probado exitosamente para:
- ✅ Victoria en filas, columnas y diagonales
- ✅ Detección de empates
- ✅ Validación de entrada (números fuera de rango, casillas ocupadas)
- ✅ Manejo de comandos especiales ('salir', 'exit')
- ✅ Control de interrupciones (Ctrl+C)
- ✅ Partidas múltiples consecutivas

## 👨‍🎓 Información del Desarrollador

- **Estudiante**: Campo Vivero, Diego Alfonso
- **Grupo**: 213023_81
- **Fecha**: Noviembre 2025

## 📝 Licencia

Este proyecto está desarrollado con fines educativos como parte de una práctica académica.

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Si encuentras algún error o tienes sugerencias de mejora:

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/nueva-caracteristica`)
3. Commit tus cambios (`git commit -am 'Agregar nueva característica'`)
4. Push a la rama (`git push origin feature/nueva-caracteristica`)
5. Abre un Pull Request

## 📞 Contacto

Si tienes preguntas o sugerencias, no dudes en abrir un issue en este repositorio.

---
*Desarrollado como práctica educativa - Universidad/Institución*