from pathlib import Path

import cv2
import numpy as np


WINDOW_NAME = 'Rostros en tiempo real'
FONT = cv2.FONT_HERSHEY_SIMPLEX

COLORS = {
    'background': (24, 28, 36),
    'panel': (31, 37, 47),
    'card': (41, 48, 60),
    'card_border': (55, 64, 78),
    'text': (239, 243, 248),
    'muted': (155, 166, 181),
    'accent': (205, 145, 72),
    'track': (75, 86, 102),
    'green': (92, 205, 145),
    'red': (90, 102, 222),
}

settings = {
    'Blur': 0,
    'Gray': False,
    'Marco': False,
    'Brillo': 100,
    'Espejo': True,
}

control_rects = {}
active_slider = None
close_button_rect = (0, 0, 0, 0)
app_state = {'running': True}


def draw_text(image, text, position, scale=0.48, color=None, thickness=1):
    if color is None:
        color = COLORS['text']
    cv2.putText(image, text, position, FONT, scale, color, thickness, cv2.LINE_AA)


def set_slider_from_x(name, x):
    control = control_rects.get(name)
    if not control:
        return
    left, right = control['slider']
    ratio = min(1.0, max(0.0, (x - left) / max(1, right - left)))
    settings[name] = round(ratio * control['max_value'])


def handle_mouse(event, x, y, _flags, _userdata):
    global active_slider

    if event == cv2.EVENT_LBUTTONDOWN:
        x1, y1, x2, y2 = close_button_rect
        if x1 <= x <= x2 and y1 <= y <= y2:
            app_state['running'] = False
            return

        for name, control in control_rects.items():
            x1, y1, x2, y2 = control['rect']
            if x1 <= x <= x2 and y1 <= y <= y2:
                if control['type'] == 'toggle':
                    settings[name] = not settings[name]
                else:
                    active_slider = name
                    set_slider_from_x(name, x)
                break

    elif event == cv2.EVENT_MOUSEMOVE and active_slider is not None:
        set_slider_from_x(active_slider, x)

    elif event == cv2.EVENT_LBUTTONUP:
        active_slider = None


def draw_controls(width, image):
    global control_rects, close_button_rect

    control_rects = {}
    columns = 5 if width >= 1100 else (3 if width >= 740 else 2)
    rows = (len(settings) + columns - 1) // columns
    margin = 18
    gap = 12
    group_height = 48
    group_width = (width - margin * 2 - gap * (columns - 1)) // columns
    panel_bottom = 35 + 8 + rows * group_height + (rows - 1) * 7 + 8

    cv2.rectangle(image, (0, 0), (width, panel_bottom), COLORS['panel'], -1)
    draw_text(image, 'ROSTROS', (margin, 25), 0.48, COLORS['text'], 1)
    close_button_width = 82
    close_button_rect = (width - margin - close_button_width, 8, width - margin, 29)
    button_x1, button_y1, button_x2, button_y2 = close_button_rect
    cv2.rectangle(image, (button_x1, button_y1), (button_x2, button_y2), COLORS['card'], -1)
    cv2.rectangle(image, (button_x1, button_y1), (button_x2, button_y2), COLORS['card_border'], 1)
    draw_text(image, 'CERRAR  X', (button_x1 + 9, button_y1 + 15), 0.34, COLORS['text'])
    draw_text(image, 'CAMARA ACTIVA', (button_x1 - 124, 23), 0.34, COLORS['muted'])
    cv2.line(image, (margin, 34), (width - margin, 34), COLORS['card_border'], 1, cv2.LINE_AA)

    labels = {
        'Blur': 'Desenfoque',
        'Gray': 'Escala de grises',
        'Marco': 'Cuadro',
        'Brillo': 'Brillo',
        'Espejo': 'Espejo',
    }
    for index, name in enumerate(labels):
        row, column = divmod(index, columns)
        x1 = margin + column * (group_width + gap)
        y1 = 43 + row * (group_height + 7)
        x2 = x1 + group_width
        draw_text(image, labels[name], (x1, y1 + 13), 0.38, COLORS['muted'])

        if name in ('Blur', 'Brillo'):
            max_value = 15 if name == 'Blur' else 200
            value = settings[name]
            shown_value = f'{value}' if name == 'Blur' else f'{value - 100:+d}'
            value_size = cv2.getTextSize(shown_value, FONT, 0.40, 1)[0][0]
            draw_text(image, shown_value, (x2 - value_size, y1 + 13), 0.40, COLORS['text'])

            left, right = x1, x2
            track_y = y1 + 35
            cv2.line(image, (left, track_y), (right, track_y), COLORS['track'], 3, cv2.LINE_AA)
            knob_x = left + round((right - left) * value / max_value)
            cv2.line(image, (left, track_y), (knob_x, track_y), COLORS['accent'], 3, cv2.LINE_AA)
            cv2.circle(image, (knob_x, track_y), 5, COLORS['accent'], -1, cv2.LINE_AA)
            control_rects[name] = {
                'type': 'slider',
                'rect': (x1, track_y - 10, x2, track_y + 10),
                'slider': (left, right),
                'max_value': max_value,
            }
        else:
            is_on = settings[name]
            toggle_x = x2 - 38
            toggle_y = y1 + 28
            toggle_color = COLORS['accent'] if is_on else COLORS['track']
            cv2.rectangle(image, (toggle_x, toggle_y), (x2, toggle_y + 14), toggle_color, -1)
            knob_x = x2 - 7 if is_on else toggle_x + 7
            cv2.circle(image, (knob_x, toggle_y + 7), 5, COLORS['text'], -1, cv2.LINE_AA)
            control_rects[name] = {
                'type': 'toggle',
                'rect': (x1, y1, x2, y1 + group_height),
            }

        if column < columns - 1 and index < len(labels) - 1:
            separator_x = x2 + gap // 2
            cv2.line(image, (separator_x, y1 + 3), (separator_x, y1 + group_height - 4), COLORS['card_border'], 1)

    return panel_bottom


def make_window_frame(camera_frame, width, height):
    canvas = np.full((height, width, 3), COLORS['background'], dtype=np.uint8)
    panel_bottom = draw_controls(width, canvas)

    footer_height = 22
    view_top = panel_bottom + 8
    view_bottom = max(view_top + 1, height - footer_height)
    view_width = max(1, width - 36)
    view_height = max(1, view_bottom - view_top - 8)

    if camera_frame.ndim == 2:
        camera_frame = cv2.cvtColor(camera_frame, cv2.COLOR_GRAY2BGR)

    source_height, source_width = camera_frame.shape[:2]
    scale = min(view_width / source_width, view_height / source_height)
    resized_width = max(1, round(source_width * scale))
    resized_height = max(1, round(source_height * scale))
    preview = cv2.resize(camera_frame, (resized_width, resized_height), interpolation=cv2.INTER_AREA)

    x = (width - resized_width) // 2
    y = view_top + (view_height - resized_height) // 2
    canvas[y:y + resized_height, x:x + resized_width] = preview

    draw_text(canvas, 'ESC  salir', (18, height - 8), 0.36, COLORS['muted'])
    return canvas


def get_window_size(default_width, default_height):
    try:
        _x, _y, width, height = cv2.getWindowImageRect(WINDOW_NAME)
        if width >= 320 and height >= 300:
            return width, height
    except cv2.error:
        pass
    return default_width, default_height


camera = cv2.VideoCapture(0)
if not camera.isOpened():
    raise SystemExit('No se pudo abrir la cámara. Revisa que esté conectada y disponible.')

cascade_path = Path(__file__).resolve().with_name('haarcascade_frontalface_default.xml')
face_classifier = cv2.CascadeClassifier(str(cascade_path))
if face_classifier.empty():
    camera.release()
    raise SystemExit(f'No se pudo cargar el clasificador: {cascade_path}')

cv2.namedWindow(WINDOW_NAME, cv2.WINDOW_NORMAL)
cv2.resizeWindow(WINDOW_NAME, 1100, 760)
cv2.setMouseCallback(WINDOW_NAME, handle_mouse)
window_width, window_height = 1100, 760

try:
    while app_state['running']:
        success, frame = camera.read()
        if not success:
            break

        if settings['Espejo']:
            frame = cv2.flip(frame, 1)

        detection_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_classifier.detectMultiScale(detection_frame, 1.3, 5)
        output_frame = detection_frame.copy() if settings['Gray'] else frame.copy()

        if settings['Blur'] > 0:
            kernel_size = settings['Blur'] * 2 + 1
            for (x, y, width, height) in faces:
                output_frame[y:y + height, x:x + width] = cv2.blur(
                    output_frame[y:y + height, x:x + width],
                    (kernel_size, kernel_size),
                )

        brightness_offset = settings['Brillo'] - 100
        if brightness_offset:
            output_frame = cv2.convertScaleAbs(output_frame, alpha=1, beta=brightness_offset)

        if settings['Marco']:
            box_color = 255 if settings['Gray'] else (92, 205, 145)
            for (x, y, width, height) in faces:
                cv2.rectangle(output_frame, (x, y), (x + width, y + height), box_color, 2)

        window_width, window_height = get_window_size(window_width, window_height)
        cv2.imshow(WINDOW_NAME, make_window_frame(output_frame, window_width, window_height))

        if cv2.waitKey(1) & 0xFF == 27:
            break

        try:
            if cv2.getWindowProperty(WINDOW_NAME, cv2.WND_PROP_VISIBLE) < 1:
                break
        except cv2.error:
            break
finally:
    camera.release()
    cv2.destroyAllWindows()
