# Instrucciones para Subir a GitHub

## 🚀 Pasos para subir el proyecto a GitHub

### 1. Preparar el repositorio local
```bash
# Navegar al directorio del proyecto
cd "c:\Users\USUARIO\OneDrive\Escritorio\Base de datos"

# Inicializar repositorio Git
git init

# Agregar archivos al staging
git add .

# Hacer el primer commit
git commit -m "Initial commit: Tres en Raya completo con documentación"
```

### 2. Crear repositorio en GitHub
1. Ve a [GitHub.com](https://github.com) e inicia sesión
2. Haz clic en el botón "New repository" (verde)
3. Nombra el repositorio: `tres-en-raya`
4. Descripción: "Juego de Tres en Raya en Python con manejo de excepciones"
5. Marca como **público** (recomendado para proyectos educativos)
6. **NO** marques "Initialize with README" (ya tenemos uno)
7. Haz clic en "Create repository"

### 3. Conectar y subir
```bash
# Agregar el remote origin (reemplaza 'tu-usuario' con tu nombre de usuario de GitHub)
git remote add origin https://github.com/tu-usuario/tres-en-raya.git

# Cambiar a la rama principal (por si usa 'master' por defecto)
git branch -M main

# Subir el código
git push -u origin main
```

### 4. Verificar la subida
- El README.md se mostrará automáticamente en la página principal
- Verifica que todos los archivos están presentes
- Asegúrate de que la documentación se vea correctamente

## 📁 Archivos incluidos en el repositorio

- ✅ `tres_en_raya.py` - Código principal del juego
- ✅ `practico_completo.py` - Versión de desarrollo/comparación
- ✅ `README.md` - Documentación principal
- ✅ `CHANGELOG.md` - Historial de cambios
- ✅ `CONTRIBUTING.md` - Guía de contribución
- ✅ `LICENSE` - Licencia MIT
- ✅ `.gitignore` - Archivos a ignorar por Git
- ✅ `project.yml` - Metadatos del proyecto
- ✅ `GITHUB_SETUP.md` - Este archivo con instrucciones

## 🎯 Después de subir

### Configurar el repositorio
1. **About**: Agrega descripción y topics en GitHub
   - Descripción: "Juego de Tres en Raya en Python con manejo avanzado de excepciones"
   - Topics: `python`, `game`, `tic-tac-toe`, `educational`, `terminal-game`

2. **Issues**: Habilita issues para reportes de bugs y sugerencias

3. **Wiki** (opcional): Para documentación adicional

4. **Pages** (opcional): Para una página web del proyecto

### Comandos útiles para futuras actualizaciones
```bash
# Verificar estado
git status

# Agregar cambios
git add .

# Hacer commit con mensaje descriptivo
git commit -m "Descripción del cambio"

# Subir cambios
git push origin main

# Ver historial
git log --oneline
```

### URL del repositorio
Una vez creado, tu repositorio estará disponible en:
`https://github.com/tu-usuario/tres-en-raya`

## 🏷️ Crear una Release (Versión)

Para crear una versión oficial:

1. Ve a tu repositorio en GitHub
2. Haz clic en "Releases" → "Create a new release"
3. Tag: `v1.0.0`
4. Title: `Primera versión estable`
5. Descripción: Copia el contenido del CHANGELOG.md
6. Publica la release

## 🔗 Enlaces importantes

- [Guía de GitHub](https://docs.github.com/es)
- [Markdown Guide](https://www.markdownguide.org/)
- [Conventional Commits](https://www.conventionalcommits.org/)
- [Semantic Versioning](https://semver.org/)

¡Tu proyecto está listo para GitHub! 🎉