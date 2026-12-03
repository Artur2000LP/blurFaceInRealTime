# Rostros borrosos en tiempo real

Aplicación de visión por computadora hecha con Python y OpenCV. Usa la cámara para detectar rostros de frente y permite ajustar el desenfoque, el brillo y la presentación del video desde una interfaz redimensionable.

**Autor:** [Arturo Letona Porras](https://arturoletonaporras.com/)

## Requisitos

- Python instalado.
- Una cámara conectada o disponible para el sistema.
- OpenCV 4.x y NumPy.

Instala las dependencias desde PowerShell:

```powershell
python -m pip install "opencv-python<5" numpy
```

Se recomienda OpenCV 4.x porque este programa utiliza `CascadeClassifier`, que no está disponible en el paquete principal de OpenCV 5.

## Ejecutar

Desde la carpeta principal del repositorio:

```powershell
python .\1_Trackbar_y_rostros_borrosos\blurFaceInRealTime.py
```

También puedes entrar primero en esta carpeta y ejecutar:

```powershell
python .\blurFaceInRealTime.py
```

La aplicación usa la cámara predeterminada del sistema. El archivo `haarcascade_frontalface_default.xml` contiene el clasificador preentrenado de OpenCV y debe permanecer en esta carpeta. No es necesario entrenarlo.

## Controles

| Control | Función |
| --- | --- |
| **Desenfoque** | Arrastra el deslizador para ajustar el desenfoque de los rostros detectados. En `0` queda apagado. |
| **Escala de grises** | Muestra el video en color o en escala de grises. |
| **Cuadro** | Muestra u oculta el rectángulo alrededor de los rostros. |
| **Brillo** | Ajusta el brillo. `0` es neutro; los valores negativos oscurecen y los positivos aclaran. |
| **Espejo** | Voltea horizontalmente la imagen. Inicia activado. |
| **CERRAR X** | Cierra la aplicación. También puedes usar la X de la ventana o pulsar **Esc**. |

Haz clic y arrastra los deslizadores. Haz clic en los interruptores para activar o desactivar cada opción. La imagen mantiene sus proporciones cuando cambias el tamaño de la ventana.

## Archivos

- `blurFaceInRealTime.py`: aplicación interactiva actual.
- `haarcascade_frontalface_default.xml`: clasificador de rostros preentrenado que usa OpenCV.
- `trackbarVideo.py`: ejemplo original de referencia, conservado sin cambios.
- `trackbarImage.py`: ejemplo original para trabajar con una imagen.
