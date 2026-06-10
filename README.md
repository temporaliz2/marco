# 🛠️ Mini Suite — 3 herramientas en 1

Una aplicación de escritorio hecha en Python puro (tkinter) con diseño oscuro moderno.

---

## ✨ Funciones

### 🧮 Calculadora
- Operaciones básicas: suma, resta, multiplicación, división
- Porcentaje, cambio de signo y borrado
- Vista previa del resultado en tiempo real
- Historial de las últimas 20 operaciones

### 📋 Monitor de Hábitos & To-Do
- Agrega tareas con categorías: Tarea, Hábito, Meta, Urgente
- Marca tareas como completadas (con tachado visual)
- **Barra de progreso** con porcentaje de completado
- Eliminación individual de tareas
- **Persistencia automática** en `mini_suite_data.json`

### 🔄 Conversor de Unidades
- 5 categorías:
  - 🌡️ Temperatura (Celsius, Fahrenheit, Kelvin)
  - 📏 Longitud (metro, km, milla, pie, pulgada…)
  - 💱 Monedas (USD, EUR, DOP, GBP, JPY, MXN, COP, BTC)
  - ⚖️ Masa (kg, g, libra, onza, tonelada)
  - 💻 Datos digitales (Bit, Byte, KB, MB, GB, TB)
- Conversión en tiempo real al escribir
- Botón de intercambio (swap) de unidades

---

## 🚀 Instalación y uso

```bash
# Clonar el repositorio
git clone https://github.com/TU_USUARIO/mini-suite.git
cd mini-suite

# Ejecutar (no requiere dependencias externas)
python app.py
```

### Requisitos
- Python 3.8 o superior
- `tkinter` (incluido en Python estándar)
  - En Linux puede requerir: `sudo apt install python3-tk`

---

## 📁 Archivos

```
mini-suite/
├── app.py                  # Aplicación principal
├── mini_suite_data.json    # Datos guardados (se crea automático)
└── README.md
```

---

## 🎨 Diseño

Tema oscuro con paleta personalizada: fondo `#0F1117`, acento violeta `#7C6FF7` y cian `#5EEAD4`.
Fuentes: Segoe UI + Consolas (disponibles por defecto en Windows y la mayoría de sistemas).

---

## 📝 Licencia

MIT — Libre para usar, modificar y distribuir.
