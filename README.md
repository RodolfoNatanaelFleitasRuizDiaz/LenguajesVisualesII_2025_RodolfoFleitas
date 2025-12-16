# 🎮 JUEGO DE MEMORIA - INFORMÁTICA v2.0

## 📋 Descripción

Juego educativo de memoria enfocado en componentes de hardware informático. Una completa reimaginación del diseño original con arquitectura moderna, interfaz mejorada y mejor experiencia de usuario.

**Alumno:** Rodolfo Natanael Fleitas Ruiz Diaz

## ✨ Características Nuevas

### 🏗️ Arquitectura Modular
- **Separación de responsabilidades**: Cada componente tiene una tarea específica
- **Código limpio y documentado**: Fácil de mantener y extender
- **Estructura OOP**: Clases bien definidas y reutilizables

### 🎨 Interfaz Moderna
- **Diseño minimalista oscuro**: Paleta de colores moderna y agradable
- **Animaciones fluidas**: Volteo 3D de tarjetas con perspectiva
- **Interfaz responsiva**: Se adapta a diferentes resoluciones
- **Emojis decorativos**: Interfaz más intuitiva y visual

### 🎮 Experiencia de Juego Mejorada
- **3 niveles de dificultad**: Casual, Normal y Experto
- **Sistema de puntuaciones**: Guarda en JSON para mejor legibilidad
- **Rankings persistentes**: Mantiene el top 10 de mejores jugadas
- **Animaciones de retroalimentación**: Visual feedback clara

### 🔧 Soluciones Técnicas
- **Gestión de estado**: Máquina de estados para control claro del flujo
- **Delta time**: Animaciones independientes de FPS
- **Manejo de eventos mejorado**: Sistema de callbacks para botones
- **Almacenamiento JSON**: Más robusto que archivos de texto

## 🚀 Cómo Ejecutar

### Prerequisitos
```powershell
# Instalar pygame si no lo tienes
pip install pygame
```

### Ejecutar el Juego
```powershell
# Desde la carpeta del proyecto
python juego_memoria_v2.py
```

O ejecuta directamente desde VS Code:
```powershell
python "c:\Users\HUSOHAN\Desktop\Todo Uninorte\Juego\Juego_de_MemoriaInfo\Rodolfo Natanael Fleitas Ruiz\Code\juego_memoria_v2.py"
```

## 🎯 Modos de Juego

### 🎮 Casual
- Grid: 4x4 (8 pares)
- Tiempo de memorización: 20 segundos
- Ideal para principiantes

### ⚡ Normal
- Grid: 4x6 (12 pares)
- Tiempo de memorización: 15 segundos
- Dificultad media

### 🔥 Experto
- Grid: 5x6 (15 pares)
- Tiempo de memorización: 12 segundos
- Para jugadores avanzados

## 📊 Sistema de Puntuaciones

Las puntuaciones se guardan en `rankings.json` con la siguiente información:
- **Nombre del jugador**
- **Número de intentos**
- **Tiempo total**
- **Nivel de dificultad**
- **Fecha**

Se mantiene un ranking del top 10.

## 🎨 Paleta de Colores

| Elemento | Color | RGB |
|----------|-------|-----|
| Fondo | Negro Profundo | (10, 10, 20) |
| Primario | Azul Brillante | (100, 150, 255) |
| Secundario | Rojo Suave | (255, 107, 107) |
| Éxito | Verde Limón | (100, 255, 150) |
| Texto | Blanco | (255, 255, 255) |

## 🔄 Mejoras Implementadas

### Antes vs Después

| Aspecto | v1 | v2 |
|--------|----|----|
| Arquitectura | Monolítica | Modular |
| Interfaces | Básica | Moderna |
| Animaciones | Ninguna | Fluidas |
| Efectos visuales | Mínimos | Dinámicos |
| Almacenamiento | TXT | JSON |
| Control de estado | Implícito | Explícito |
| Documentación | Escasa | Completa |
| Código limpio | ⭐⭐ | ⭐⭐⭐⭐⭐ |

## 📁 Estructura del Código

```
juego_memoria_v2.py
├── Config                  # Configuración centralizada
├── EstadoJuego            # Máquina de estados
├── GestorPuntuaciones     # Manejo de rankings
├── Tarjeta                # Lógica individual de tarjetas
├── Tablero                # Gestión del tablero completo
├── LogicaJuego            # Lógica principal del juego
├── Boton                  # Sistema de botones
├── PantallaJuego          # Renderizado y eventos
└── main                   # Punto de entrada
```

## 🎮 Controles

- **Mouse Click**: Seleccionar tarjetas
- **Botones**: Navegar por menús
- **ESC** (futuro): Pausa

## 🔮 Posibles Mejoras Futuras

1. **Efectos de Sonido**: Audio feedback
2. **Música de Fondo**: Ambiente sonoro
3. **Temas**: Cambiar colores
4. **Multiplayer**: Juego en red
5. **Pausar Juego**: Pausa en mitad del juego
6. **Tutorial**: Pantalla de ayuda
7. **Animaciones Avanzadas**: Partículas al ganar
8. **Logros**: Sistema de medallas

## ⚙️ Configuración Personalizable

Puedes personalizar el juego editando la clase `Config`:

```python
Config.SCREEN_WIDTH = 1000        # Ancho de pantalla
Config.SCREEN_HEIGHT = 800        # Alto de pantalla
Config.FPS = 60                   # Fotogramas por segundo
Config.CARD_SIZE = 90             # Tamaño de tarjetas
```

## 📝 Notas Técnicas

- **Motor**: Pygame 2.6.1+
- **Python**: 3.10+
- **Arquitectura**: Máquina de Estados
- **Patrón**: MVC (Model-View-Control)
- **Performance**: Optimizado para 60 FPS

## 🐛 Troubleshooting

### "ModuleNotFoundError: No module named 'pygame'"
```powershell
pip install pygame
```

### La pantalla es negra
- Espera a que cargue el menú (tarda unos segundos)
- Verifica que pygame está instalado correctamente

### Las tarjetas no aparecen
- Reinicia el juego
- Verifica la resolución de pantalla

## 📄 Licencia

Proyecto académico - Uso libre para fines educativos

## 👨‍💼 Información del Proyecto

- **Creado por**: Rodolfo Natanael Fleitas Ruiz Diaz
- **Versión**: 2.0
- **Última actualización**: Diciembre 2025
- **Estado**: Funcional y optimizado

---

¡Disfruta del juego! 🎮✨
