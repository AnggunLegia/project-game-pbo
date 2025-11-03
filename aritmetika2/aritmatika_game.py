import pygame
import random
import sys
import os
import time

pygame.init()

# ==============================
# KONFIGURASI DASAR
# ==============================
# FULLSCREEN OTOMATIS
screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
WIDTH, HEIGHT = screen.get_size()
pygame.display.set_caption("Game Aritmetika (Tambah & Kurang)")

# Warna
WHITE = (255, 255, 255)
BLACK = (30, 30, 30)
YELLOW = (240, 200, 60)
GRAY = (160, 160, 160)
SKIN = (255, 220, 180)
BLUE = (50, 150, 255)

clock = pygame.time.Clock()

# ==============================
# LOAD ASSET
# ==============================
ASSET_PATH = "assets"
bg_img = pygame.image.load(os.path.join(ASSET_PATH, "bgini.png"))
bg_img = pygame.transform.scale(bg_img, (WIDTH, HEIGHT))
bg_img_in = pygame.image.load(os.path.join(ASSET_PATH, "bg5.png"))
bg_img_in = pygame.transform.scale(bg_img_in, (WIDTH, HEIGHT))
img_dead = pygame.image.load(os.path.join(ASSET_PATH, "a1.png"))
img_dead = pygame.transform.scale(img_dead, (650, 650))

btn_play_img = pygame.image.load(os.path.join(ASSET_PATH, "btnp.png"))
btn_home_img = pygame.image.load(os.path.join(ASSET_PATH, "btn_hm1.png"))
btn_restart_img = pygame.image.load(os.path.join(ASSET_PATH, "btn_res.png"))
btn_quit_img = pygame.image.load(os.path.join(ASSET_PATH, "btnq.png"))  # tombol quit

#--musik--
sound_cd = pygame.mixer.Sound(os.path.join(ASSET_PATH, "musik//cd.mp3"))
sound_home = pygame.mixer.Sound(os.path.join(ASSET_PATH, "musik//home.mp3"))
sound_gameover = pygame.mixer.Sound(os.path.join(ASSET_PATH, "musik//end.mp3"))
pygame.mixer.music.load(os.path.join(ASSET_PATH, "musik//ms1.mp3"))
sound_win = pygame.mixer.Sound(os.path.join(ASSET_PATH, "musik//clap.mp3"))

# Font
try:
    font_big = pygame.font.Font(os.path.join(ASSET_PATH, "hd.ttf"), 72)
    font_big1 = pygame.font.Font(os.path.join(ASSET_PATH, "hd.ttf"), 90)
    font_mid = pygame.font.Font(os.path.join(ASSET_PATH, "hd.ttf"), 48)
    font_small = pygame.font.Font(os.path.join(ASSET_PATH, "hd.ttf"), 32)
except:
    font_big = pygame.font.SysFont("arial", 72)
    font_big1 = pygame.font.SysFont("arial", 90)
    font_mid = pygame.font.SysFont("arial", 48)
    font_small = pygame.font.SysFont("arial", 32)

#foto stikmen
child_frames = [
    pygame.image.load(os.path.join(ASSET_PATH, "a5.png")),
    pygame.image.load(os.path.join(ASSET_PATH, "a5a.png")),
    pygame.image.load(os.path.join(ASSET_PATH, "a4.png")),
    pygame.image.load(os.path.join(ASSET_PATH, "a3a.png")),
    pygame.image.load(os.path.join(ASSET_PATH, "a2.png")),
    pygame.image.load(os.path.join(ASSET_PATH, "a1.png")),
]

# ==============================
# VARIABEL GAME
# ==============================
STATE_HOME = "home"
STATE_INSTRUKSI = "instruksi"
STATE_COUNTDOWN = "countdown"
STATE_PLAY = "play"
STATE_GAMEOVER = "gameover"

state = STATE_HOME
level = 1
score = 0
soal_ke = 1
max_level = 10
soal_per_level = 3

TIME_LIMIT = 10
start_time = None
countdown_start = 0

# ANAK KECIL
child_x = 100
child_y = 40
child_fall = False
fall_speed = 0

# ==============================
# FUNGSI BANTUAN
# ==============================
def draw_text(text, font, color, x, y, center=True):
    render = font.render(text, True, color)
    rect = render.get_rect()
    if center:
        rect.center = (x, y)
    else:
        rect.topleft = (x, y)
    screen.blit(render, rect)

def buat_soal(level):
    batas = 5 + level * 3
    a = random.randint(3, batas)
    b = random.randint(0, batas)
    op = random.choice(["+", "-"])
    hasil = a + b if op == "+" else a - b
    teks = f"{a} {op} {b}"
    return teks, hasil

def buat_opsi(jawaban_benar):
    opsi = [jawaban_benar]
    while len(opsi) < 4:
        salah = jawaban_benar + random.randint(-10, 10)
        if salah != jawaban_benar and salah not in opsi:
            opsi.append(salah)
    random.shuffle(opsi)
    return opsi

def nilai_huruf(skor):
    if skor >= 90:
        return "A"
    elif skor >= 75:
        return "B"
    elif skor >= 60:
        return "C"
    elif skor >= 40:
        return "D"
    else:
        return "E"

# ==============================
# HALAMAN HOME
# ==============================
def home_screen():
    screen.blit(bg_img, (0, 0))
    draw_text("ARITHMETICA", font_big1, "#e6dfc3", 950, HEIGHT // 3) #yg ada tagar itu buat warna, 950 itu posisi width

    # Tombol Play
    play_size = (400, 400)
    play_x = 750
    play_y = HEIGHT // 2 - play_size[1] // 2 + 50
    screen.blit(pygame.transform.scale(btn_play_img, play_size), (play_x, play_y))

    # Tombol Quit
    quit_size = (200, 200)
    quit_x = 60
    quit_y = HEIGHT - quit_size[1] - 10
    screen.blit(pygame.transform.scale(btn_quit_img, quit_size), (quit_x, quit_y))

    play_rect = pygame.Rect(play_x, play_y, *play_size)
    quit_rect = pygame.Rect(quit_x, quit_y, *quit_size)
    return play_rect, quit_rect

# ==============================
# INSTRUKSI
# ==============================
def instruksi_screen():
    screen.blit(bg_img_in, (0, 0))
    draw_text("INSTRUKSI", font_big, "#ffbd59", WIDTH // 2, 300)
    teks = [
        "Klik jawaban yang benar dari soal aritmatika.",
        "Kamu akan bermain hingga level 10.",
        "Setiap soal punya waktu 10 detik.",
        "Jawaban salah akan mengurangi waktu 2 detik.",
        "Tekan SPASI untuk mulai!"
    ]
    y = 400
    for t in teks:
        draw_text(t, font_small, WHITE, WIDTH // 2, y)
        y += 50

# ==============================
# COUNTDOWN
# ==============================
last_countdown_second = -1
def countdown_screen():
    global last_countdown_second  # pakai variabel global
    elapsed = int(time.time() - countdown_start)
    remaining = 3 - elapsed

    # Mainkan suara setiap detik baru (3, 2, 1)
    if remaining != last_countdown_second and remaining > 0:
        sound_cd.play()
        last_countdown_second = remaining

    screen.blit(bg_img_in, (0, 0))

    if remaining > 0:
        # Tampilkan angka countdown di tengah
        draw_text(str(remaining), font_big, WHITE, WIDTH // 2, HEIGHT // 2)
        return False
    else:
        # Saat countdown selesai, tampilkan teks "Mulai!" sebentar + suara akhir
        draw_text("Mulai!", font_big, YELLOW, WIDTH // 2, HEIGHT // 2)
        pygame.display.flip()

        # Mainkan efek suara mulai (kalau kamu punya file-nya)
        try:
            sound_start = pygame.mixer.Sound(os.path.join(ASSET_PATH, "musik//start.mp3"))
            sound_start.play()
        except:
            pass  # kalau file start.mp3 belum ada, lanjut aja

        pygame.time.wait(800)  # tahan 0.8 detik sebelum mulai game
        return True



# ==============================
# GAMEPLAY
# ==============================
def game_screen(teks_soal, opsi, skor, lvl, waktu_tersisa):
    global child_x, child_y, child_fall, fall_speed, child_frames

    # 🖼️ Background dan teks
    screen.blit(bg_img_in, (0, 0))
    draw_text(f"Level {lvl}", font_small, YELLOW, WIDTH // 2, 90)
    draw_text(teks_soal, font_big, WHITE, WIDTH // 2, 400)
    draw_text(f"Score: {skor}", font_small, WHITE, WIDTH - 120, 90)

    # 🟨 Progress bar
    bar_width = WIDTH - 200
    bar_x = 100
    bar_y = 240
    pygame.draw.rect(screen, WHITE, (bar_x, bar_y, bar_width, 20), 2)

    remaining_width = int((waktu_tersisa / TIME_LIMIT) * bar_width)
    pygame.draw.rect(screen, YELLOW, (bar_x, bar_y, remaining_width, 20))

    # ===============================
    # 🧒 FRAME KARAKTER
    # ===============================

    # Ubah ini buat atur kapan frame berganti (selain yang jatuh)
    frame_change_times = [8, 6, 4, 2, 0]  # total 5 frame, tiap detik ganti sesuai ini

    # Kalau belum jatuh → ganti frame sesuai waktu tersisa
    if not child_fall:
        if waktu_tersisa > frame_change_times[0]:
            index = 0
        elif waktu_tersisa > frame_change_times[1]:
            index = 1
        elif waktu_tersisa > frame_change_times[2]:
            index = 2
        elif waktu_tersisa > frame_change_times[3]:
            index = 3
        elif waktu_tersisa > frame_change_times[4]:
            index = 4
        else:
            index = 4  # tetap frame terakhir sebelum jatuh
        current_child = child_frames[index]
    else:
        # Saat jatuh → pakai frame ke-6 (indeks 5)
        current_child = child_frames[5]

# ===============================
# 🕹️ GERAKAN ANAK
# ===============================
    if not child_fall:
        progress = (TIME_LIMIT - waktu_tersisa) / TIME_LIMIT
        child_x = bar_x + bar_width - int(progress * bar_width) - 20

        # Hitung posisi agar anak selalu di atas bar, walau gambar besar
        child_height = 250  # sesuaikan sama ukuran di bawah
        child_y = bar_y - child_height + 50 # +20 untuk jarak kecil dari bar
        
        if waktu_tersisa <= 0.5:
            child_fall = True
            fall_speed = 0
    else:
        fall_speed += 1
        child_y += fall_speed
        child_x -= 3
        if child_y > HEIGHT + 100:
            child_y = HEIGHT + 100

# ===============================
# 📏 TAMPILKAN GAMBAR (DENGAN SCALE)
# ===============================
    child_width, child_height = 220, 220  # atur ukuran di sini
    scaled_child = pygame.transform.scale(current_child, (child_width, child_height))
    screen.blit(scaled_child, (child_x, int(child_y)))

    # ===============================
    # 🔘 PILIHAN JAWABAN
    # ===============================
    pos = [
        (WIDTH // 2 - 210, HEIGHT // 2 + 120),
        (WIDTH // 2 + 210, HEIGHT // 2 + 120),
        (WIDTH // 2 - 210, HEIGHT // 2 + 290),
        (WIDTH // 2 + 210, HEIGHT // 2 + 290)
    ]
    for i, o in enumerate(opsi):
        x, y = pos[i]
        pygame.draw.circle(screen, GRAY, (x, y), 60)
        draw_text(str(o), font_mid, BLACK, x, y)

# ==============================
# GAME OVER
# ==============================
def mati_screen():
    screen.blit(bg_img_in, (0, 0))
    draw_text("Waktu Habis!", font_big, (255, 50, 50), WIDTH // 2,  250)
    screen.blit(img_dead, ( 540, 180))
    pygame.display.flip()
    pygame.time.delay(2000)

def gameover_screen(skor):
    huruf = nilai_huruf(skor)

    screen.blit(bg_img_in, (0, 0))

    # 🏆 Kalau nilai A → tampilan fantastic
    if huruf == "A":
        draw_text("FANTASTIC!", font_big, (255, 215, 0), WIDTH // 2, 240)
    else:
        draw_text("GAME SELESAI!", font_big, (255, 50, 50), WIDTH // 2, 240)

    draw_text(f"Skor: {skor}", font_mid, WHITE, WIDTH // 2, 370)
    draw_text(f"Nilai: {huruf}", font_big, WHITE, WIDTH // 2, 450)

    button_size = (200, 200)
    gap = 150
    y_btn = HEIGHT - 350
    home_x = WIDTH // 2 - gap - button_size[0] // 2
    restart_x = WIDTH // 2 + gap - button_size[0] // 2

    home_rect = pygame.Rect(home_x, y_btn, *button_size)
    restart_rect = pygame.Rect(restart_x, 545, *button_size)

    screen.blit(pygame.transform.scale(btn_home_img, button_size), home_rect.topleft)
    screen.blit(pygame.transform.scale(btn_restart_img, button_size), restart_rect.topleft)
    draw_text("Home", font_small, WHITE, home_rect.centerx, y_btn + 240)
    draw_text("Restart", font_small, WHITE, restart_rect.centerx, y_btn + 240)

    # Kalau nilai A, tambahkan efek suara atau gambar tambahan (opsional)
    if huruf == "A":
        # contoh: bisa tambahkan efek musik kemenangan
        try:
            
            sound_win.play()
            pygame.mixer.music.stop()
            sound_gameover.stop()
        except:
            pass

    return home_rect, restart_rect

# ==============================
# MAIN LOOP
# ==============================
running = True
soal_teks, jawaban_benar = buat_soal(level)
opsi_jawaban = buat_opsi(jawaban_benar)

while running:
    waktu_tersisa = 0 if start_time is None else TIME_LIMIT - (time.time() - start_time)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.KEYDOWN:
            # ESC untuk keluar
            if event.key == pygame.K_ESCAPE:
                running = False
            if state == STATE_INSTRUKSI and event.key == pygame.K_SPACE:
                countdown_start = time.time()
                state = STATE_COUNTDOWN

        elif event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = pygame.mouse.get_pos()
            if state == STATE_HOME:
                play_rect, quit_rect = home_screen()
                if play_rect.collidepoint(mx, my):
                    state = STATE_INSTRUKSI
                elif quit_rect.collidepoint(mx, my):
                    running = False

            elif state == STATE_PLAY:
                pos = [
                    (WIDTH // 2 - 210, HEIGHT // 2 + 120),
                    (WIDTH // 2 + 210, HEIGHT // 2 + 120),
                    (WIDTH // 2 - 210, HEIGHT // 2 + 290),
                    (WIDTH // 2 + 210, HEIGHT // 2 + 290)
                ]
                for i, o in enumerate(opsi_jawaban):
                    x, y = pos[i]
                    if (mx - x) ** 2 + (my - y) ** 2 < 60 ** 2:
                        if o == jawaban_benar:
                            score += 10
                            soal_ke += 1
                            if soal_ke % 3 == 0:
                                level += 1
                            if level > max_level:
                                state = STATE_GAMEOVER
                            else:
                                soal_teks, jawaban_benar = buat_soal(level)
                                opsi_jawaban = buat_opsi(jawaban_benar)
                                start_time = time.time()
                                child_fall = False
                                child_y = 40
                                child_x = WIDTH - 150
                        else:
                            start_time -= 2

            elif state == STATE_GAMEOVER:
                home_rect, restart_rect = gameover_screen(score)
                if home_rect.collidepoint(mx, my):
                    state = STATE_HOME
                    score, level, soal_ke = 0, 1, 1
                    start_time = None
                    child_fall = False
                    child_y = 40
                    child_x = WIDTH - 150
                elif restart_rect.collidepoint(mx, my):
                    state = STATE_COUNTDOWN
                    countdown_start = time.time()
                    score, level, soal_ke = 0, 1, 1
                    soal_teks, jawaban_benar = buat_soal(level)
                    opsi_jawaban = buat_opsi(jawaban_benar)
                    child_fall = False
                    child_y = 40
                    child_x = WIDTH - 150

    # STATE HANDLER
    if state == STATE_HOME:
        sound_gameover.stop()
        sound_home.play()
        sound_win.stop()
        play_rect, quit_rect = home_screen()
    elif state == STATE_INSTRUKSI:
        instruksi_screen()
    elif state == STATE_COUNTDOWN:
        sound_home.stop()
        sound_gameover.stop()
        done = countdown_screen()
        if done:
            sound_cd.stop()
            start_time = time.time()
            pygame.mixer.music.play(-1)
            state = STATE_PLAY
            child_fall = False
            child_y = 40
            child_x = WIDTH - 150
    elif state == STATE_PLAY:
        if waktu_tersisa <= 0:
            pygame.mixer.music.stop()
            sound_gameover.play()
            mati_screen()
            state = STATE_GAMEOVER
        else:
            game_screen(soal_teks, opsi_jawaban, score, level, waktu_tersisa)
    elif state == STATE_GAMEOVER:
        gameover_screen(score)

    pygame.display.flip()
    clock.tick(30)

pygame.quit()
sys.exit()
