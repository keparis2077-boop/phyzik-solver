"""
Модуль для генерации SVG-графиков физических задач.
"""

import math


def generate_graph(graph_type, data):
    """
    Генерация SVG-графика.

    Args:
        graph_type: тип графика (kinematics, freefall, ballistics, ohm, energy,
                    pressure, newton, power, heat, lens, linear, quadratic, custom)
        data: словарь с числовыми данными задачи

    Returns:
        SVG-строка или None
    """
    try:
        width = 600
        height = 400
        margin = 60

        if graph_type in ('kinematics',):
            return _draw_kinematics(width, height, margin, data)
        elif graph_type in ('freefall',):
            return _draw_freefall(width, height, margin, data)
        elif graph_type in ('ballistics',):
            return _draw_ballistics(width, height, margin, data)
        elif graph_type in ('ohm', 'series', 'parallel'):
            return _draw_ohm(width, height, margin, data)
        elif graph_type in ('energy', 'work'):
            return _draw_energy(width, height, margin, data)
        elif graph_type in ('pressure', 'density', 'archimedes'):
            return _draw_pressure(width, height, margin, data)
        elif graph_type in ('newton', 'gravity'):
            return _draw_newton(width, height, margin, data)
        elif graph_type in ('power',):
            return _draw_power(width, height, margin, data)
        elif graph_type in ('heat',):
            return _draw_heat(width, height, margin, data)
        elif graph_type in ('lens', 'thin_lens', 'optical_power'):
            return _draw_lens(width, height, margin, data)
        elif graph_type in ('linear',):
            return _draw_linear(width, height, margin, data)
        elif graph_type in ('quadratic',):
            return _draw_quadratic(width, height, margin, data)
        else:
            return None
    except Exception:
        return None


def _safe_float(value, default):
    """Безопасное преобразование в float."""
    try:
        return float(value)
    except (ValueError, TypeError):
        return default


def _nice_range(min_val, max_val, steps=5):
    """Возвращает «красивые» границы для осей."""
    if max_val == min_val:
        max_val = min_val + 10
    range_val = max_val - min_val
    step = range_val / steps
    mag = 10 ** math.floor(math.log10(step))
    if step / mag <= 1:
        nice_step = mag
    elif step / mag <= 2:
        nice_step = 2 * mag
    elif step / mag <= 5:
        nice_step = 5 * mag
    else:
        nice_step = 10 * mag

    nice_min = math.floor(min_val / nice_step) * nice_step
    nice_max = math.ceil(max_val / nice_step) * nice_step
    return nice_min, nice_max, nice_step


def _to_svg_x(val, x_min, x_max, left, right):
    """Переводит математическое x в SVG x."""
    if x_max == x_min:
        return (left + right) / 2
    return left + (val - x_min) / (x_max - x_min) * (right - left)


def _to_svg_y(val, y_min, y_max, top, bottom):
    """Переводит математическое y в SVG y (инвертировано)."""
    if y_max == y_min:
        return (top + bottom) / 2
    return bottom - (val - y_min) / (y_max - y_min) * (bottom - top)


def _build_svg(x_label, y_label, x_min, x_max, y_min, y_max,
               lines, width, height, margin):
    """Создаёт полный SVG с осями, подписями и линиями."""
    left = margin
    right = width - margin
    top = margin
    bottom = height - margin

    x_start, x_end, x_step = _nice_range(x_min, x_max)
    y_start, y_end, y_step = _nice_range(y_min, y_max)

    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">\n'
    svg += f'  <rect width="{width}" height="{height}" fill="#f8f9fa" rx="12"/>\n'

    # Оси
    svg += f'  <line x1="{left}" y1="{bottom}" x2="{right}" y2="{bottom}" stroke="#333" stroke-width="1.5"/>\n'
    svg += f'  <line x1="{left}" y1="{top}" x2="{left}" y2="{bottom}" stroke="#333" stroke-width="1.5"/>\n'

    # Сетка
    svg += '  <g stroke="#e0e0e0" stroke-width="0.5" stroke-dasharray="4,4">\n'
    for i in range(1, 6):
        x = left + (right - left) * i / 6
        svg += f'    <line x1="{x:.1f}" y1="{top}" x2="{x:.1f}" y2="{bottom}"/>\n'
    for i in range(1, 6):
        y = top + (bottom - top) * i / 6
        svg += f'    <line x1="{left}" y1="{y:.1f}" x2="{right}" y2="{y:.1f}"/>\n'
    svg += '  </g>\n'

    # Подписи по X
    num_x_ticks = 6
    for i in range(num_x_ticks + 1):
        val = x_start + (x_end - x_start) * i / num_x_ticks
        x = _to_svg_x(val, x_start, x_end, left, right)
        y = bottom + 18
        svg += f'  <text x="{x:.1f}" y="{y}" text-anchor="middle" font-size="11" fill="#666">{val:.1f}</text>\n'

    # Подписи по Y
    num_y_ticks = 6
    for i in range(num_y_ticks + 1):
        val = y_start + (y_end - y_start) * i / num_y_ticks
        y = _to_svg_y(val, y_start, y_end, top, bottom)
        svg += f'  <text x="{left - 8}" y="{y + 4}" text-anchor="end" font-size="11" fill="#666">{val:.1f}</text>\n'

    # Заголовки осей
    svg += f'  <text x="{(left + right) / 2}" y="{height - 5}" text-anchor="middle" font-size="13" fill="#333" font-weight="bold">{x_label}</text>\n'
    svg += f'  <text x="14" y="{(top + bottom) / 2}" text-anchor="middle" font-size="13" fill="#333" font-weight="bold" transform="rotate(-90, 14, {(top + bottom) / 2})">{y_label}</text>\n'

    # Линии графиков
    for line in lines:
        points = line['points']
        color = line.get('color', '#667eea')
        width_line = line.get('width', 2.5)
        dash = line.get('dash', '')
        dash_attr = f' stroke-dasharray="{dash}"' if dash else ''
        svg += f'  <polyline points="{points}" fill="none" stroke="{color}" stroke-width="{width_line}"{dash_attr}/>\n'

    svg += '</svg>\n'
    return svg


def _build_points(func, x_min, x_max, num_points, x_start, x_end, y_start, y_end, left, right, top, bottom):
    """Строит строку точек polyline."""
    points = []
    for i in range(num_points + 1):
        x = x_min + (x_max - x_min) * i / num_points
        y = func(x)
        if math.isfinite(y) and y_start <= y <= y_end:
            sx = _to_svg_x(x, x_start, x_end, left, right)
            sy = _to_svg_y(y, y_start, y_end, top, bottom)
            sx = max(left, min(right, sx))
            sy = max(top, min(bottom, sy))
            points.append(f"{sx:.1f},{sy:.1f}")
    return " ".join(points)


# ==================== ФИЗИЧЕСКИЕ ГРАФИКИ ====================

def _draw_kinematics(width, height, margin, data):
    """s = v0*t + a*t^2/2"""
    v0 = _safe_float(data.get('v0', 0), 0)
    a = _safe_float(data.get('a', 1), 1)
    t_max = _safe_float(data.get('t', 10), 10)
    if t_max <= 0:
        t_max = 10

    def s(t):
        return v0 * t + 0.5 * a * t * t

    t_vals = [0, t_max * 0.25, t_max * 0.5, t_max * 0.75, t_max]
    y_vals = [s(t) for t in t_vals]
    y_min = 0
    y_max = max(y_vals) * 1.2 if max(y_vals) > 0 else 10

    lines = [{
        'points': _build_points(s, 0, t_max, 200, 0, t_max, y_min, y_max, margin, width - margin, margin, height - margin),
        'color': '#667eea',
        'width': 2.5
    }]

    return _build_svg("t (с)", "s (м)", 0, t_max, y_min, y_max, lines, width, height, margin)


def _draw_freefall(width, height, margin, data):
    """h = g*t^2/2"""
    g = 9.8
    t_max = _safe_float(data.get('t', 5), 5)
    if t_max <= 0:
        t_max = 5

    def h(t):
        return 0.5 * g * t * t

    t_vals = [0, t_max * 0.5, t_max]
    y_vals = [h(t) for t in t_vals]
    y_max = max(y_vals) * 1.2 if max(y_vals) > 0 else 10

    lines = [{
        'points': _build_points(h, 0, t_max, 200, 0, t_max, 0, y_max, margin, width - margin, margin, height - margin),
        'color': '#f093fb',
        'width': 2.5
    }]

    return _build_svg("t (с)", "h (м)", 0, t_max, 0, y_max, lines, width, height, margin)


def _draw_ballistics(width, height, margin, data):
    """Траектория: x = v0*cos(a)*t, y = v0*sin(a)*t - g*t^2/2"""
    import math
    v0 = _safe_float(data.get('v0', 20), 20)
    alpha = _safe_float(data.get('alpha', 45), 45)
    if v0 <= 0:
        v0 = 20
    if alpha <= 0 or alpha >= 90:
        alpha = 45

    g = 9.8
    alpha_rad = math.radians(alpha)

    t_flight = 2 * v0 * math.sin(alpha_rad) / g
    if t_flight <= 0:
        t_flight = 1

    def x(t):
        return v0 * math.cos(alpha_rad) * t

    def y(t):
        return v0 * math.sin(alpha_rad) * t - 0.5 * g * t * t

    x_max = x(t_flight) * 1.1 if x(t_flight) > 0 else 10
    y_max = v0 ** 2 * math.sin(alpha_rad) ** 2 / (2 * g) * 1.3

    lines = [{
        'points': _build_points(lambda t: y(t), 0, t_flight, 200, 0, x_max, 0, y_max, margin, width - margin, margin, height - margin),
        'color': '#43e97b',
        'width': 2.5
    }]

    return _build_svg("L (м)", "H (м)", 0, x_max, 0, y_max, lines, width, height, margin)


def _draw_ohm(width, height, margin, data):
    """I = U/R"""
    R = _safe_float(data.get('R', 10), 10)
    if R <= 0:
        R = 10
    U_max = _safe_float(data.get('U', 10), 10)

    def I(U):
        return U / R

    lines = [{
        'points': _build_points(I, 0, U_max, 100, 0, U_max, 0, U_max / R * 1.2, margin, width - margin, margin, height - margin),
        'color': '#4facfe',
        'width': 2.5
    }]

    return _build_svg("U (В)", "I (А)", 0, U_max, 0, U_max / R * 1.2, lines, width, height, margin)


def _draw_energy(width, height, margin, data):
    """E_кин + E_пот = const"""
    m = _safe_float(data.get('m', 1), 1)
    g = 9.8
    H = _safe_float(data.get('H', 10), 10)
    if H <= 0:
        H = 10

    E_total = m * g * H

    def E_k(h):
        return max(0, E_total - m * g * h)

    def E_p(h):
        return m * g * h

    lines = [
        {
            'points': _build_points(E_k, 0, H, 200, 0, H, 0, E_total * 1.2, margin, width - margin, margin, height - margin),
            'color': '#fa709a',
            'width': 2,
            'dash': '5,3'
        },
        {
            'points': _build_points(E_p, 0, H, 200, 0, H, 0, E_total * 1.2, margin, width - margin, margin, height - margin),
            'color': '#fee140',
            'width': 2,
            'dash': '5,3'
        }
    ]

    return _build_svg("h (м)", "E (Дж)", 0, H, 0, E_total * 1.2, lines, width, height, margin)


def _draw_pressure(width, height, margin, data):
    """P = F/S"""
    F = _safe_float(data.get('F', 100), 100)
    S_max = _safe_float(data.get('S', 10), 10)
    if S_max <= 0:
        S_max = 10

    def P(S):
        return F / S if S > 0.01 else 0

    S_start = 0.1
    y_max = P(S_start) * 1.2

    lines = [{
        'points': _build_points(P, S_start, S_max, 200, S_start, S_max, 0, y_max, margin, width - margin, margin, height - margin),
        'color': '#fa709a',
        'width': 2.5
    }]

    return _build_svg("S (м²)", "P (Па)", S_start, S_max, 0, y_max, lines, width, height, margin)


def _draw_newton(width, height, margin, data):
    """F = m*a — зависимость силы от массы при фиксированном ускорении"""
    a = _safe_float(data.get('a', 10), 10)
    if a <= 0:
        a = 10
    m_max = _safe_float(data.get('m', 10), 10)
    if m_max <= 0:
        m_max = 10

    def F(m):
        return m * a

    lines = [{
        'points': _build_points(F, 0, m_max, 100, 0, m_max, 0, m_max * a * 1.2, margin, width - margin, margin, height - margin),
        'color': '#f5576c',
        'width': 2.5
    }]

    return _build_svg("m (кг)", "F (Н)", 0, m_max, 0, m_max * a * 1.2, lines, width, height, margin)


def _draw_power(width, height, margin, data):
    """P = A/t"""
    A = _safe_float(data.get('A', 100), 100)
    t_max = _safe_float(data.get('t', 10), 10)
    if t_max <= 0:
        t_max = 10

    def P(t):
        return A / t if t > 0.01 else 0

    t_start = 0.1
    y_max = P(t_start) * 1.2

    lines = [{
        'points': _build_points(P, t_start, t_max, 200, t_start, t_max, 0, y_max, margin, width - margin, margin, height - margin),
        'color': '#a18cd1',
        'width': 2.5
    }]

    return _build_svg("t (с)", "P (Вт)", t_start, t_max, 0, y_max, lines, width, height, margin)


def _draw_heat(width, height, margin, data):
    """Q = c*m*T"""
    c = _safe_float(data.get('c', 4200), 4200)
    m = _safe_float(data.get('m', 1), 1)
    if c <= 0:
        c = 4200
    if m <= 0:
        m = 1
    T_max = _safe_float(data.get('T', 100), 100)

    def Q(T):
        return c * m * T

    lines = [{
        'points': _build_points(Q, 0, T_max, 200, 0, T_max, 0, c * m * T_max * 1.1, margin, width - margin, margin, height - margin),
        'color': '#43e97b',
        'width': 2.5
    }]

    return _build_svg("T (°C)", "Q (Дж)", 0, T_max, 0, c * m * T_max * 1.1, lines, width, height, margin)


def _draw_lens(width, height, margin, data):
    """1/f = 1/d + 1/f_img => f_img = f*d/(d-f)"""
    f = _safe_float(data.get('f', 10), 10)
    if f <= 0:
        f = 10

    d_min = f * 1.1
    d_max = f * 5

    def f_img(d):
        if d > f:
            return f * d / (d - f)
        return 0

    f_img_max = f_img(d_min) * 1.2

    lines = [{
        'points': _build_points(f_img, d_min, d_max, 200, d_min, d_max, 0, f_img_max, margin, width - margin, margin, height - margin),
        'color': '#ffecd2',
        'width': 2.5
    }]

    return _build_svg("d (см)", "f_img (см)", d_min, d_max, 0, f_img_max, lines, width, height, margin)


def _draw_linear(width, height, margin, data):
    """y = ax + b"""
    a = _safe_float(data.get('a', 1), 1)
    b = _safe_float(data.get('b', 0), 0)
    x_max = _safe_float(data.get('x_range', (10,))[0] if isinstance(data.get('x_range'), (list, tuple)) else 10, 10)

    def y(x):
        return a * x + b

    y_vals = [y(0), y(x_max)]
    y_min = min(y_vals) * 1.2
    y_max = max(y_vals) * 1.2

    lines = [{
        'points': _build_points(y, 0, x_max, 100, 0, x_max, y_min, y_max, margin, width - margin, margin, height - margin),
        'color': '#667eea',
        'width': 2.5
    }]

    return _build_svg(0, x_max, y_min, y_max, lines, width, height, margin)


def _draw_quadratic(width, height, margin, data):
    """y = ax^2 + bx + c"""
    a = _safe_float(data.get('a', 1), 1)
    b = _safe_float(data.get('b', 0), 0)
    c = _safe_float(data.get('c', 0), 0)

    x_max = _safe_float(data.get('x_range', (10,))[0] if isinstance(data.get('x_range'), (list, tuple)) else 10, 10)

    def y(x):
        return a * x * x + b * x + c

    x_vals = [0, x_max]
    y_vals = [y(x) for x in x_vals]
    y_min = min(y_vals) * 1.2
    y_max = max(y_vals) * 1.2

    lines = [{
        'points': _build_points(y, 0, x_max, 200, 0, x_max, y_min, y_max, margin, width - margin, margin, height - margin),
        'color': '#f093fb',
        'width': 2.5
    }]

    return _build_svg(0, x_max, y_min, y_max, lines, width, height, margin)
