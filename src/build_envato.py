# -*- coding: utf-8 -*-
"""Ghi đè biểu tượng bằng bộ "3D Icon Collection" của spacepixelcreative (Envato Elements, giấy phép của tài khoản người dùng).
Chạy sau build_fluent.py. Nguồn: /home/claude/env/trim/*.png (đã cắt sát, 512px)."""
import os
from PIL import Image
E = '/home/claude/env/trim/'
F = '/home/claude/fl/'
A = '/home/claude/v4/assets/'

def env(n):
    return Image.open(E + n + '.png').convert('RGBA')

def flu(n):
    return Image.open(F + n + '.png').convert('RGBA')

def save(im, path, size):
    """Giữ đủ màu (không giảm màu) để ảnh 3D không bị loang, lưu kích thước gấp đôi chỗ hiển thị."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    im = im.copy()
    im.thumbnail((size, size), Image.LANCZOS)
    c = Image.new('RGBA', (size, size))
    c.alpha_composite(im, ((size - im.width) // 2, (size - im.height) // 2))
    c.save(path, optimize=True)

def corner(base, small, scale=.42, pos='tr'):
    s = int(base.width * scale)
    b = small.copy(); b.thumbnail((s, s), Image.LANCZOS)
    im = Image.new('RGBA', base.size); im.alpha_composite(base)
    x = base.width - b.width if pos.endswith('r') else 0
    y = base.height - b.height if pos.startswith('b') else 0
    im.alpha_composite(b, (x, y)); return im

# biểu tượng Fluent còn dùng: lưu lại đủ màu cho nét
for n, o in [('fire', 'ui/fire'), ('star', 'ui/star'), ('red_heart', 'ui/heart'), ('coin', 'game/coin'), ('locked', 'icons/locked'), ('locked', 'road/lock'), ('door', 'nav/out'),
             ('headphone', 'icons/music'), ('light_bulb', 'ui/bulb'), ('speaking_head', 'icons/speaking')]:
    save(flu(n), A + o + '.png', 96)

# menu bên trái
for n, o in [('vacation_map', 'nav/map'), ('treasure_open_treasure_chest', 'nav/game'),              ('education_exam_paper', 'nav/clip'), ('education_backpack', 'nav/user'), ('social-media_group_chat', 'nav/users')]:
    save(env(n), A + o + '.png', 96)

save(flu('flower_playing_cards'), A + 'nav/cardi.png', 96)

# đường ải
for n, o in [('education_book', 'road/book'), ('back-to-school_pencil', 'road/pencil'), ('education_trophy', 'road/trophy')]:
    save(env(n), A + o + '.png', 160)

# khu học trong mỗi đảo
for n, z in [('education_graduation', 'tri'), ('back-to-school_notebook', 'vb'), ('education_school_board', 'tv'),
             ('education_exam_paper', 'de'), ('back-to-school_pencil_and_ruler', 'on')]:
    save(env(n), f'{A}zone/{z}.png', 128)

# loa hiệu ứng âm thanh: loa phóng thanh 3D; khi tắt thì xám
mg = env('social-media_megaphone'); save(mg, A + 'icons/audioOn.png', 96)
from PIL import ImageOps, ImageEnhance
g = ImageOps.grayscale(mg.convert('RGB')).convert('RGBA'); g.putalpha(mg.getchannel('A').point(lambda a: a * 6 // 10))
save(g, A + 'icons/audioOff.png', 96)

# rương, túi mù, thư
save(env('treasure_open_treasure_chest'), A + 'game/chest.png', 256)
save(env('social-media_gift'), A + 'game/bag.png', 192)
save(env('social-media_chat'), A + 'ui/mail.png', 96)
save(env('treasure_money_sack'), A + 'game/sack.png', 160)

# trò chơi: vườn chữ dùng chậu cây, bình tưới
save(env('agriculture_plant'), A + 'game/g3.png', 160)
save(env('agriculture_watering_can'), A + 'game/can.png', 160)

# bản đồ: đảo dừa 3D + biểu tượng chủ đề ở góc
ISL = {'D1': 'kite', 'D2': 'musical_notes', 'D3': 'two_hearts', 'D4': 'sheaf_of_rice', 'D5': 'artist_palette', 'D6': 'scroll',
       'D7': 'rocket', 'D8': 'mountain', 'D9': 'leaf_fluttering_in_wind', 'D10': 'books', 'TT': 'sparkles', 'LD': 'memo'}
isle = env('vacation_island')
for k, n in ISL.items():
    save(corner(isle, flu(n), .36, 'tr'), f'{A}map/isle_{k}.png', 320)

# huy hiệu
BAD = {'first': 'vacation_road_sign', 'reader': 'education_book', 'perfect1': 'education_medal', 'stars30': 'treasure_mvp',
       'fast': 'treasure_hourglass', 'streak7': 'treasure_gold_crown', 'legend': 'treasure_game_trophy', 'xp100': 'education_badge',
       'xp500': 'treasure_gem', 'isl1': 'vacation_island', 'cards10': 'social-media_gift', 'garden': 'agriculture_plant',
       'games5': 'treasure_open_treasure_chest', 'test1': 'education_exam_paper', 'test10': 'education_trophy',
       'luyende': 'back-to-school_pencil_and_ruler', 'writer': 'back-to-school_notebook', 'tutu': 'education_diploma',
       'isl2': 'vacation_map', 'isl3': 'treasure_golden_key', 'isl4': 'education_globe'}
for b, n in BAD.items():
    save(env(n), f'{A}badges/{b}.png', 128)

cr = open(A + 'CREDITS.txt', encoding='utf-8').read()
if 'spacepixelcreative' not in cr:
    cr += ('\nBIỂU TƯỢNG 3D (menu, đường ải, khu học, đảo, rương, huy hiệu)\n'
           '- Bộ "3D Icon Collection" của spacepixelcreative trên Envato Elements: Education, Back To School, Treasure, '
           'Social Media, Vacation V.2, Agriculture, Agriculture V.2. Tải bằng tài khoản Envato Elements trả phí của tác giả, '
           'giấy phép Envato Elements (dùng trong dự án này; không phân phối lại riêng lẻ các tệp ảnh).\n')
    open(A + 'CREDITS.txt', 'w', encoding='utf-8').write(cr)
print('envato ok')
