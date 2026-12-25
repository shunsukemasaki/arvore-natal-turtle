import math
import random
import turtle

# --- Configuração da tela ---
tela = turtle.Screen()
tela.setup(width=820, height=840)
tela.bgcolor("#060d1f")
tela.title("Árvore de Natal Interativa — Python turtle")
tela.tracer(0)

# --- 1. Cenário estático ---
t_cenario = turtle.Turtle()
t_cenario.speed(0)
t_cenario.hideturtle()


def retangulo(t, x, y, largura, altura, cor, borda=None):
    t.penup()
    t.goto(x, y)
    t.fillcolor(cor)
    t.pencolor(borda if borda else cor)
    t.begin_fill()
    for _ in range(2):
        t.forward(largura)
        t.left(90)
        t.forward(altura)
        t.left(90)
    t.end_fill()


def triangulo_camada(t, x_topo, y_topo, largura, altura, cor_esq, cor_dir):
    base_y = y_topo - altura
    for cor, sign in ((cor_esq, -1), (cor_dir, 1)):
        t.penup()
        t.goto(x_topo, y_topo)
        t.fillcolor(cor)
        t.pencolor(cor)
        t.begin_fill()
        t.goto(x_topo + sign * largura / 2, base_y)
        t.goto(x_topo, base_y)
        t.goto(x_topo, y_topo)
        t.end_fill()


def desenhar_gorro_noel(t, cx, cy):
    """Desenha um gorro vermelho do Papai Noel com aba e pompom no topo."""
    t.penup()
    t.goto(cx, cy + 16)

    t.penup()
    t.goto(cx - 34, cy - 4)
    t.fillcolor("#dc2626")
    t.pencolor("#991b1b")
    t.pensize(2)
    t.begin_fill()
    t.goto(cx - 12, cy + 56)
    t.goto(cx + 38, cy + 30)
    t.goto(cx + 34, cy - 4)
    t.goto(cx - 34, cy - 4)
    t.end_fill()

    t.penup()
    t.goto(cx + 6, cy + 44)
    t.fillcolor("#ef4444")
    t.pencolor("#ef4444")
    t.begin_fill()
    t.goto(cx + 36, cy + 28)
    t.goto(cx + 32, cy)
    t.goto(cx + 8, cy)
    t.end_fill()

    retangulo(t, cx - 42, cy - 16, 84, 18, "#f8fafc", "#cbd5e1")
    for dx in (-34, -17, 0, 17, 34):
        t.penup()
        t.goto(cx + dx, cy - 7)
        t.dot(14, "#f8fafc")

    ponta_x, ponta_y = cx + 42, cy + 31
    t.penup()
    t.goto(ponta_x, ponta_y)
    t.dot(22, "#f8fafc")
    t.goto(ponta_x + 3, ponta_y + 3)
    t.dot(10, "#ffffff")
    t.pensize(1)


def desenhar_presente(x, y, w, h, cor, fita, msg):
    retangulo(t_cenario, x, y, w, h, cor, "#0f172a")
    retangulo(t_cenario, x + w * 0.42, y, w * 0.16, h, fita)
    retangulo(t_cenario, x, y + h * 0.45, w, h * 0.16, fita)
    return (x, y, w, h, msg)


# Estrelas fixas no céu
rng_ceu = random.Random(42)
for _ in range(55):
    sx = rng_ceu.uniform(-395, 395)
    sy = rng_ceu.uniform(-120, 400)
    if abs(sx) < 150 and sy < 215:
        continue
    t_cenario.penup()
    t_cenario.goto(sx, sy)
    t_cenario.dot(rng_ceu.choice([2, 3, 4]), rng_ceu.choice(["#cbd5e1", "#f8fafc", "#fde68a"]))

# Colina / chão nevado
retangulo(t_cenario, -420, -430, 840, 185, "#dceefb")
t_cenario.penup()
t_cenario.goto(-420, -245)
t_cenario.fillcolor("#f1f8ff")
t_cenario.pencolor("#f1f8ff")
t_cenario.begin_fill()
for x in range(-420, 430, 40):
    t_cenario.goto(x, -245 + 14 * math.sin(x * 0.012))
t_cenario.goto(420, -430)
t_cenario.goto(-420, -430)
t_cenario.end_fill()

# Tronco marrom
TRONCO_BOX = (-36, -268, 72, 85)
retangulo(t_cenario, *TRONCO_BOX, "#5c351c", "#3a1f0e")
retangulo(t_cenario, -12, -268, 20, 85, "#7d4a29")

# Camadas da árvore
camadas = [
    (125, 175, 110, "#14532d", "#166534"),
    (185, 118, 122, "#15803d", "#16a34a"),
    (245, 54, 132, "#166534", "#22c55e"),
    (310, -14, 138, "#14532d", "#16a34a"),
    (365, -82, 125, "#0f3d21", "#15803d"),
]
for largura, y_topo, altura, cor_esq, cor_dir in camadas:
    triangulo_camada(t_cenario, 0, y_topo, largura, altura, cor_esq, cor_dir)

# Guirlanda dourada
t_cenario.pencolor("#fbbf24")
t_cenario.pensize(3)
faixas = [
    (-34, 135, 38, 108),
    (-66, 75, 70, 42),
    (-98, 10, 102, -30),
    (-132, -55, 136, -102),
]
for x1, y1, x2, y2 in faixas:
    t_cenario.penup()
    t_cenario.goto(x1, y1)
    for p in range(19):
        u = p / 18
        px = x1 + (x2 - x1) * u
        py = y1 + (y2 - y1) * u - 14 * math.sin(math.pi * u)
        t_cenario.goto(px, py)
        t_cenario.pendown()

# Presentes clicáveis
presentes = [
    desenhar_presente(-145, -280, 68, 52, "#dc2626", "#fde047", "Um bug a menos em produção!"),
    desenhar_presente(78, -282, 74, 58, "#0284c7", "#f8fafc", "Café quentinho e uptime 100%!"),
    desenhar_presente(158, -276, 54, 42, "#9333ea", "#fbcfe8", "Boas festas e ótimos commits!"),
]

# Gorro do Papai Noel no topo
GORRO_POS = (0, 194)
desenhar_gorro_noel(t_cenario, *GORRO_POS)

# --- 2. Pisca-pisca animado ---
t_luzes = turtle.Turtle()
t_luzes.speed(0)
t_luzes.hideturtle()

paletas_luzes = [
    ("#ff3b30", "#ff9e99"),
    ("#ffcc00", "#fff3b0"),
    ("#38bdf8", "#bae6fd"),
    ("#f472b6", "#fbcfe8"),
    ("#c084fc", "#e9d5ff"),
]

luzes = []
rng_luz = random.Random(7)
for y_min, y_max, max_x in [
    (102, 155, 42),
    (42, 105, 70),
    (-22, 42, 100),
    (-92, -25, 128),
    (-195, -96, 152),
]:
    for _ in range(9):
        y = rng_luz.uniform(y_min, y_max)
        fator = (y_max - y + 15) / (y_max - y_min + 30)
        lim = max(18, max_x * (0.45 + 0.55 * fator))
        x = rng_luz.uniform(-lim, lim)
        cor_base, cor_brilho = rng_luz.choice(paletas_luzes)
        luzes.append((x, y, cor_base, cor_brilho, rng_luz.randrange(5)))

MODOS = ["normal", "festa", "off"]
modo_idx = 0
tick_luz = 0
pausado = False
pulse_gorro = 0
rajada_ativa = False
timer_rajada = 0


def desenhar_luzes():
    global tick_luz
    t_luzes.clear()
    modo = MODOS[modo_idx]

    for idx, (x, y, cor_base, cor_brilho, fase) in enumerate(luzes):
        if modo == "off":
            acesa = False
        elif modo == "festa":
            acesa = ((tick_luz + idx) % 2) == 0
        else:
            acesa = ((tick_luz + fase + idx) % 3) != 0

        t_luzes.penup()
        t_luzes.goto(x, y)
        if acesa:
            t_luzes.dot(17 if modo == "festa" else 15, cor_base)
            t_luzes.dot(9 if modo == "festa" else 8, cor_brilho)
        else:
            t_luzes.dot(9, "#1f2937")

    if not pausado:
        tick_luz = (tick_luz + 1) % 60
    intervalo = 160 if modo == "festa" else 320
    tela.update()
    tela.ontimer(desenhar_luzes, intervalo)


# --- 3. Neve caindo ---
t_neve = turtle.Turtle()
t_neve.speed(0)
t_neve.hideturtle()

flocos = [
    {
        "x": random.uniform(-405, 405),
        "y": random.uniform(-240, 415),
        "r": random.choice([3, 4, 5, 6]),
        "vy": random.uniform(1.4, 3.6),
        "drift": random.uniform(0.02, 0.06),
        "fase": random.uniform(0, math.tau),
    }
    for _ in range(70)
]
passo_neve = 0


def animar_neve():
    global passo_neve, pulse_gorro
    t_neve.clear()
    if not pausado:
        passo_neve += 1
    for f in flocos:
        if not pausado:
            f["y"] -= f["vy"]
            f["x"] += math.sin(passo_neve * f["drift"] + f["fase"]) * 0.9
            if f["y"] < -255:
                f["y"] = random.uniform(370, 425)
                f["x"] = random.uniform(-405, 405)
        t_neve.penup()
        t_neve.goto(f["x"], f["y"])
        t_neve.dot(f["r"], "#e2e8f0")


    tela.update()
    tela.ontimer(animar_neve, 45)


# --- 4. Painel de status / comandos (HUD superior direito) ---
t_hud = turtle.Turtle()
t_hud.speed(0)
t_hud.hideturtle()


def atualizar_hud():
    t_hud.clear()
    px, py, pw, ph = 168, 165, 224, 232
    retangulo(t_hud, px, py, pw, ph, "#0f172a", "#334155")

    nomes_modo = {"normal": "Normal", "festa": "Festa", "off": "Desligado"}
    linhas = [
        ("PAINEL", "#fbbf24", 12, "bold"),
        (f"Luzes: {nomes_modo[MODOS[modo_idx]]}", "#4ade80", 10, "bold"),
        (f"Animação: {'Pausada' if pausado else 'Ativa'}", "#f87171" if pausado else "#38bdf8", 10, "bold"),
        (f"Nevasca: {'Extra' if rajada_ativa else 'Normal'}", "#bae6fd", 10, "normal"),
        ("SEP", "#475569", 9, "normal"),
        ("[SPACE] Pausar/Retomar", "#e2e8f0", 9, "normal"),
        ("[R] Limpar mensagens", "#e2e8f0", 9, "normal"),
        ("Clique para interagir!", "#cbd5e1", 9, "normal"),
    ]

    y_cursor = py + ph - 26
    for texto, cor, tamanho, estilo in linhas:
        if texto == "SEP":
            t_hud.penup()
            t_hud.goto(px + 14, y_cursor + 5)
            t_hud.pencolor(cor)
            t_hud.pensize(1)
            t_hud.pendown()
            t_hud.goto(px + pw - 14, y_cursor + 5)
            t_hud.penup()
        else:
            t_hud.penup()
            t_hud.goto(px + 14, y_cursor)
            t_hud.pencolor(cor)
            t_hud.write(texto, align="left", font=("DejaVu Sans", tamanho, estilo))
        y_cursor -= 23
    tela.update()


# --- 5. Balão superior e mensagem colorida no chão de neve ---
t_msg = turtle.Turtle()
t_msg.speed(0)
t_msg.hideturtle()
timer_msg = 0

t_chao = turtle.Turtle()
t_chao.speed(0)
t_chao.hideturtle()
timer_chao = 0

CORES_CHAO = ["#dc2626", "#15803d", "#0369a1", "#7e22ce", "#c2410c"]
idx_cor_chao = 0


def prox_cor_chao():
    global idx_cor_chao
    cor = CORES_CHAO[idx_cor_chao % len(CORES_CHAO)]
    idx_cor_chao += 1
    return cor


#def mostrar_mensagem(texto, cor_borda="#fbbf24"):
#    global timer_msg
#    t_msg.clear()
#    largura = max(240, len(texto) * 9 + 36)
#    cx = -105
#    retangulo(t_msg, cx - largura / 2, 315, largura, 54, "#0f172a", cor_borda)
#    t_msg.penup()
#    t_msg.goto(cx, 330)
#    t_msg.pencolor("#f8fafc")
#    t_msg.write(texto, align="center", font=("DejaVu Sans", 12, "bold"))
#    tela.update()

#    timer_msg += 1
#    token = timer_msg

    def limpar():
        if token == timer_msg:
            t_msg.clear()
            tela.update()

    tela.ontimer(limpar, 3200)


def escrever_no_chao(texto, cor="#dc2626", tamanho=15, duracao=3500):
    global timer_chao
    t_chao.clear()

    y_chao = -355
    t_chao.penup()
    t_chao.goto(2, y_chao - 2)
    t_chao.pencolor("#cbd5e1")
    t_chao.write(texto, align="center", font=("DejaVu Sans", tamanho, "bold"))

    t_chao.penup()
    t_chao.goto(0, y_chao)
    t_chao.pencolor(cor)
    t_chao.write(texto, align="center", font=("DejaVu Sans", tamanho, "bold"))
    tela.update()

    timer_chao += 1
    token = timer_chao

    def limpar():
        if token == timer_chao:
            t_chao.clear()
            tela.update()

    if duracao > 0:
        tela.ontimer(limpar, duracao)


def dentro_box(x, y, box):
    bx, by, bw, bh = box[:4]
    return bx <= x <= bx + bw and by <= y <= by + bh


def dentro_copa(x, y):
    if not (-207 <= y <= 175):
        return False
    progresso = (175 - y) / 382
    meia_largura = 15 + progresso * 180
    return abs(x) <= meia_largura


def ativar_rajada_neve(x, y):
    global rajada_ativa, timer_rajada
    for _ in range(14):
        flocos.append(
            {
                "x": x + random.uniform(-40, 40),
                "y": y + random.uniform(-15, 25),
                "r": random.choice([4, 6, 7]),
                "vy": random.uniform(1.8, 4.0),
                "drift": random.uniform(0.03, 0.08),
                "fase": random.uniform(0, math.tau),
            }
        )
    if len(flocos) > 130:
        del flocos[:14]

    rajada_ativa = True
    timer_rajada += 1
    token = timer_rajada
    atualizar_hud()

    def reset_rajada():
        global rajada_ativa
        if token == timer_rajada:
            rajada_ativa = False
            atualizar_hud()

    tela.ontimer(reset_rajada, 4000)


def ao_clicar(x, y):
    global modo_idx, pulse_gorro

    if math.hypot(x - GORRO_POS[0], y - (GORRO_POS[1] + 12)) <= 54:
        pulse_gorro = 12
        escrever_no_chao("HO HO HO, FELIZ NATAL!", "#dc2626", 17)
        return

    for box in presentes:
        if dentro_box(x, y, box):
            escrever_no_chao(box[4], prox_cor_chao(), 15)
            return

    if dentro_box(x, y, TRONCO_BOX):
        escrever_no_chao("Raízes firmes e ano novo cheio de paz!", "#92400e", 14)
        return

    if dentro_copa(x, y):
        modo_idx = (modo_idx + 1) % len(MODOS)
        nomes = {"normal": "Pisca-pisca: normal", "festa": "Pisca-pisca: modo festa!", "off": "Luzes apagadas"}
        cores_modo = {"normal": "#15803d", "festa": "#7e22ce", "off": "#334155"}
        atualizar_hud()
        escrever_no_chao(nomes[MODOS[modo_idx]], cores_modo[MODOS[modo_idx]], 15)
        return

    ativar_rajada_neve(x, y)
    escrever_no_chao("Nevasca ativada!", "#0369a1", 15)


def alternar_pausa():
    global pausado
    pausado = not pausado
    atualizar_hud()
    texto = "Animação pausada" if pausado else "Animação retomada"
    escrever_no_chao(texto, "#c2410c" if pausado else "#15803d", 14)


def limpar_msg():
    global timer_chao
    timer_chao += 1
    t_chao.clear()
    tela.update()

tela.onclick(ao_clicar)
tela.listen()
tela.onkey(alternar_pausa, "space")
tela.onkey(limpar_msg, "r")
tela.onkey(limpar_msg, "R")

atualizar_hud()
escrever_no_chao("Feliz Natal — clique nos elementos da cena!", "#dc2626", 15, duracao=0)
desenhar_luzes()
animar_neve()
tela.update()
tela.mainloop()
