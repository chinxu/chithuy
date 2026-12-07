# -*- coding: utf-8 -*-
"""Ghi đè ảnh trong assets/ bằng Fluent Emoji 3D (Microsoft, MIT). Chạy sau build_assets.py."""
import os, shutil
from PIL import Image, ImageOps
F = '/home/claude/fl/'
A = '/home/claude/v4/assets/'

def load(n):
    return Image.open(F + n + '.png').convert('RGBA')

def save(im, path, size=None):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    im = im.convert('RGBA')
    if size:
        im.thumbnail((size, size), Image.LANCZOS)
    im.quantize(colors=256, method=Image.FASTOCTREE, dither=Image.NONE).save(path, optimize=True)

def badge(base, n, scale=.42, pos='br'):
    b = load(n); s = int(base.width * scale); b = b.resize((s, s), Image.LANCZOS)
    im = Image.new('RGBA', (base.width, base.height)); im.alpha_composite(base)
    x = base.width - s if pos.endswith('r') else 0
    y = base.height - s if pos.startswith('b') else 0
    im.alpha_composite(b, (x, y)); return im

# ---------- thầy cô dẫn đường: ảnh 3D + biểu cảm nhỏ ở góc
shutil.rmtree(A + 'chars', ignore_errors=True)
GV = {'ngan': 'woman_teacher_light', 'mai': 'woman_teacher_medium_light', 'khoa': 'man_teacher_light', 'tung': 'man_teacher_medium'}
POSE = {'idle': None, 'cheer0': 'partying_face', 'cheer1': 'smiling_face_with_hearts', 'hurt': 'worried_face', 'think': 'thinking_face',
        'talk': 'speech_balloon', 'wide': 'grinning_face_with_big_eyes', 'show': 'winking_face', 'jump': 'grinning_face_with_big_eyes',
        'run0': 'grinning_face_with_big_eyes', 'fallDown': 'worried_face'}
for k, src in GV.items():
    base = load(src)
    for p, b in POSE.items():
        save(badge(base, b) if b else base, f'{A}chars/{k}_{p}.png', 200)

# ---------- thanh trên cùng, túi mù, rương
for n, o in [('fire', 'ui/fire'), ('star', 'ui/star'), ('red_heart', 'ui/heart'), ('envelope', 'ui/mail'), ('coin', 'game/coin'),
             ('wrapped_gift', 'game/bag'), ('speaker_high_volume', 'icons/audioOn'), ('muted_speaker', 'icons/audioOff'), ('locked', 'icons/locked')]:
    save(load(n), A + o + '.png', 128)

# ---------- trò chơi
for n, o in [('chestnut', 'g1'), ('seedling', 'g2'), ('herb', 'g3'), ('tulip', 'g4'), ('sunflower', 'g5'),
             ('deciduous_tree', 'tree'), ('evergreen_tree', 'tree2'), ('herb', 'bush'),
             ('fish', 'fish_blue'), ('fish', 'fish_green'), ('tropical_fish', 'fish_orange'), ('tropical_fish', 'fish_red'),
             ('blowfish', 'fish_brown'), ('blowfish', 'fish_pink'), ('coral', 'seaweed_green_a'), ('coral', 'seaweed_pink_a'),
             ('rock', 'rock_a'), ('bubbles', 'bubble_a'), ('bubbles', 'bubble_c'),
             ('herb', 'flask_green'), ('droplet', 'flask_blue'), ('alembic', 'pot'), ('test_tube', 'testtube'), ('crystal_ball', 'crystal'),
             ('fishing_pole', 'rod')]:
    save(load(n), f'{A}game/{o}.png', 160)
save(load('canoe'), A + 'map/boat.png', 128)
save(load('sailboat'), A + 'map/ship1.png', 160)
save(load('ship'), A + 'map/ship2.png', 160)

# ---------- bản đồ: đảo 3D + biểu tượng chủ đề
ISL = {'D1': 'kite', 'D2': 'musical_notes', 'D3': 'two_hearts', 'D4': 'sheaf_of_rice', 'D5': 'artist_palette', 'D6': 'scroll',
       'D7': 'rocket', 'D8': 'mountain', 'D9': 'leaf_fluttering_in_wind', 'D10': 'books', 'TT': 'sparkles', 'LD': 'memo'}
for f in os.listdir(A + 'map'):
    if f.startswith('isle'): os.remove(A + 'map/' + f)
isle = load('desert_island')
for k, n in ISL.items():
    save(badge(isle, n, .4, 'tr'), f'{A}map/isle_{k}.png', 220)

# ---------- Linh thẻ
CARD = {'c_hoai': 'boy_light', 'c_bongchanh': 'bird', 'c_an': 'boy_medium', 'c_co': 'child_medium_light', 'c_tianuoi': 'man_farmer_medium',
        'c_linh': 'military_helmet', 'c_lacomnep': 'leaf_fluttering_in_wind', 'c_gio': 'wind_face', 'c_concon': 'backpack',
        'c_duysen': 'man_teacher_medium_light', 'c_ech': 'frog', 'c_hoco': 'tiger', 'c_thomoc': 'axe', 'c_hokhanh': 'compass',
        'c_cotutu': 'owl', 'c_cauBe3': 'hibiscus', 'c_antunai': 'girl_light', 'c_thuyen': 'sailboat', 'c_bo': 'man_medium_light',
        'c_chienchien': 'baby_chick', 'c_hoatim': 'hyacinth', 'c_aocham': 'dress', 'c_cogome': 'woman_farmer_medium_light',
        'c_khanlen': 'scarf', 'c_hatthoc': 'sheaf_of_rice', 'c_thukhoa': 'trophy'}
for c, n in CARD.items():
    save(load(n), f'{A}cards/{c}.png', 200)

# ---------- biểu tượng: nút ải, menu, huy hiệu, giọng đọc
for n, o in [('speaking_head', 'icons/speaking'), ('open_book', 'road/book'), ('pencil', 'road/pencil'), ('trophy', 'road/trophy'),
             ('locked', 'road/lock'), ('light_bulb', 'ui/bulb'), ('world_map', 'nav/map'), ('video_game', 'nav/game'),
             ('joker', 'nav/cardi'), ('memo', 'nav/clip'), ('student_light', 'nav/user'), ('school', 'nav/users'), ('door', 'nav/out'), ('musical_note', 'icons/music')]:
    save(load(n), A + o + '.png', 128)
BAD = {'first': 'footprints', 'reader': 'books', 'perfect1': 'hundred_points', 'stars30': 'glowing_star', 'fast': 'high_voltage',
       'streak3': 'fire', 'streak7': 'crown', 'xp100': 'star', 'xp500': 'shooting_star', 'isl1': 'kite', 'isl2': 'musical_notes',
       'tutu': 'magic_wand', 'cards10': 'joker', 'legend': 'crown', 'garden': 'sunflower', 'games5': 'compass', 'test1': 'memo',
       'test10': 'trophy', 'isl3': 'two_hearts', 'isl4': 'sheaf_of_rice', 'luyende': 'graduation_cap', 'writer': 'writing_hand_light',
       'listener': 'speaking_head'}
for b, n in BAD.items():
    save(load(n), f'{A}badges/{b}.png', 128)

# ---------- ghi công
cr = open(A + 'CREDITS.txt', encoding='utf-8').read()
if 'Fluent Emoji' not in cr:
    cr = cr.replace('- Ảnh đại diện thầy cô:', '- Fluent Emoji 3D – Microsoft (github.com/microsoft/fluentui-emoji), giấy phép MIT: thầy cô dẫn đường, Linh thẻ, đảo, cây, hoa, cá, xu, sao, lửa…\n- (bản cũ) Ảnh đại diện thầy cô:')
    cr = cr.replace('- (bản cũ) Ảnh đại diện thầy cô: phong cách "Avataaars" của Pablo Stanley (avataaars.com), dùng tự do cho mục đích cá nhân và thương mại; tạo bằng thư viện DiceBear.\n', '')
open(A + 'CREDITS.txt', 'w', encoding='utf-8').write(cr)
print('fluent ok', len(os.listdir(A + 'chars')), len(os.listdir(A + 'map')))
