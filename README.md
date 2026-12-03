# Desenfoque de rostros en tiempo real

Detección y desenfoque facial con Python y OpenCV.

![Demostración de desenfoque facial](ofuscacion-derostro.gif)

**Autor:** [Arturo Letona Porras](https://arturoletonaporras.com/)

## Ejecutar

```powershell
python -m pip install "opencv-python<5" numpy
python .\1_Trackbar_y_rostros_borrosos\blurFaceInRealTime.py
```

Ejecuta el segundo comando desde la carpeta principal del repositorio. Se requiere una cámara. El clasificador XML ya está entrenado; no necesitas entrenarlo.

## Controles

- **Desenfoque:** ajusta cuánto se difuminan los rostros.
- **Escala de grises**, **Cuadro**, **Brillo** y **Espejo:** activa o ajusta cada efecto. Espejo inicia activado.
- **CERRAR X**, la X de la ventana o **Esc:** cierra el programa.
