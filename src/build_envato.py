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

# ================= bộ soni-sokell (Envato): Linh thẻ, trò chơi, icon nhỏ =================
E2 = '/home/claude/env2/trim/'
def env2(n):
    return Image.open(E2 + n + '.png').convert('RGBA')

CARD = {'c_hoai': 'bees_bee', 'c_bongchanh': 'cute_animals_eagle_emoji', 'c_an': 'cute_animals_otter_emoji',
        'c_co': 'cute_animals_monkey_emoji', 'c_tianuoi': 'cute_animals_dragon_emoji', 'c_linh': 'cute_animals_elephant_emoji',
        'c_lacomnep': 'cute_animals_pig_emoji', 'c_gio': 'cute_animals_rabbit_emoji', 'c_concon': 'cny_lion_dance',
        'c_duysen': 'cute_animals_bear_emoji', 'c_cauBe3': 'cute_animals_cat_emoji', 'c_antunai': 'cute_animals_dog_emoji',
        'c_thuyen': 'ocean_life_dolphin', 'c_bo': 'ocean_life_turtle', 'c_chienchien': 'cute_animals_chick_emoji',
        'c_hoatim': 'nature_and_ecology_blue_butterfly', 'c_aocham': 'cute_animals_deer_emoji', 'c_cogome': 'cny_fish',
        'c_ech': 'cute_animals_frog_emoji', 'c_hoco': 'cute_animals_tiger_emoji', 'c_thomoc': 'cute_animals_cow_emoji',
        'c_hokhanh': 'cute_animals_axolotl_emoji', 'c_cotutu': 'cute_animals_owl_emoji', 'c_khanlen': 'cute_animals_penguin_emoji',
        'c_hatthoc': 'cute_animals_hamster_emoji', 'c_thukhoa': 'cny_happy_chinese_new_year'}
import glob as _g
def pick(n):
    if os.path.exists(E2 + n + '.png'): return env2(n)
    m = sorted(_g.glob(E2 + n + '*.png'))
    assert m, n
    return Image.open(m[0]).convert('RGBA')
for c, n in CARD.items():
    save(pick(n), f'{A}cards/{c}.png', 320)

# icon nhỏ thanh trên: tim có cánh, sao, tai nghe nhạc
save(pick('heart_red'), A + 'ui/heart.png', 96)
save(pick('star_top'), A + 'ui/star.png', 96)
save(pick('romance_love_music'), A + 'icons/music.png', 96)

# trò chơi
for o, n in [('fish_orange', 'ocean_life_clown_fish'), ('fish_blue', 'ocean_life_dolphin'), ('fish_green', 'ocean_life_codfish'),
             ('fish_red', 'ocean_life_crab'), ('fish_brown', 'ocean_life_salmon'), ('fish_pink', 'ocean_life_starfish'),
             ('seaweed_green_a', 'ocean_life_seagrass'), ('seaweed_pink_a', 'ocean_life_sea_urchin'), ('rock_a', 'nature_and_ecology_boulder'),
             ('rod', 'survival_fishing_rod'), ('testtube', 'magic_and_mystic_magic_wand'), ('crystal', 'magic_and_mystic_crystal'),
             ('pot', 'magic_and_mystic_cauldron'), ('g1', 'organic_farming_seeding'), ('g2', 'organic_farming_plant'),
             ('g3', 'organic_farming_sprouts'), ('g4', 'flowers_tulip'), ('g5', 'organic_farming_sunflower'),
             ('tree', 'organic_farming_apple_tree'), ('bush', 'organic_farming_grass')]:
    save(pick(n), f'{A}game/{o}.png', 192)
cr = open(A + 'CREDITS.txt', encoding='utf-8').read()
if 'soni-sokell' not in cr:
    cr += ('- Linh thẻ, trò chơi, tim/sao/tai nghe: các bộ "3D Illustrations" của soni-sokell trên Envato Elements (Cute Animals, Kids Avatars, '
           'Bees, Nature and Ecology, Sky and Weather, Organic Farming, Quality Control, Gift Collection, Survival, Flowers, '
           'Magic and Mystic, Romance, Music Instruments, Study, Ocean Life), cùng giấy phép Envato Elements nói trên.\n')
    open(A + 'CREDITS.txt', 'w', encoding='utf-8').write(cr)
print('soni ok')

# ================= thầy cô dẫn đường + ảnh đại diện (EklipStudio, soni-sokell) =================
E3 = '/home/claude/env3/trim/'
def env3(n):
    return Image.open(E3 + n + '.png').convert('RGBA')
T = 'classroom_teacher_teacher_'
POSE_F = {'idle': 'holding_book', 'cheer0': 'with_idea', 'cheer1': 'holding_papers', 'think': 'checking_attendance',
          'talk': 'pointing_at_board', 'show': 'with_whiteboard', 'wide': 'with_idea', 'jump': 'with_idea',
          'run0': 'holding_papers', 'hurt': 'writing_on_paper', 'fallDown': 'writing_on_paper'}
POSE_M = {'idle': 'holding_globe', 'cheer0': 'clapping_hands', 'cheer1': 'clapping_hands', 'think': 'thinking',
          'talk': 'with_chalk_and_book', 'show': 'with_pointer_stick', 'wide': 'clapping_hands', 'jump': 'clapping_hands',
          'run0': 'at_desk', 'hurt': 'thinking', 'fallDown': 'thinking'}
import shutil as _sh
_sh.rmtree(A + 'chars', ignore_errors=True)
for g, P_ in [('ngan', POSE_F), ('mai', POSE_F), ('khoa', POSE_M), ('tung', POSE_M)]:
    for p, n in P_.items():
        save(env3(T + n), f'{A}chars/{g}_{p}.png', 240)

_sh.rmtree(A + 'ava', ignore_errors=True)
AVA_S = [f[:-4] for f in sorted(os.listdir(E2)) if f.startswith('kids_avatars_')] + \
        [f[:-4] for f in sorted(os.listdir(E3)) if f.startswith('student_life_')]
AVA_T = [f[:-4] for f in sorted(os.listdir(E3)) if f.startswith('classroom_teacher_') or f.startswith('women_professions_')]
import json as _j
ids = {'s': [], 't': []}
for i, n in enumerate(AVA_S):
    k = f's{i + 1:02d}'; ids['s'].append(k); save(pick(n) if n.startswith('kids') else env3(n), f'{A}ava/{k}.png', 160)
for i, n in enumerate(AVA_T):
    k = f't{i + 1:02d}'; ids['t'].append(k); save(env3(n), f'{A}ava/{k}.png', 160)
open(A + 'ava/list.json', 'w').write(_j.dumps(ids))
cr = open(A + 'CREDITS.txt', encoding='utf-8').read()
if 'EklipStudio' not in cr:
    cr += '- Thầy cô dẫn đường và ảnh đại diện: "Classroom Teacher", "Student Life", "Women Professions" của EklipStudio và "Kids Avatars" của soni-sokell trên Envato Elements, cùng giấy phép nói trên.\n'
    open(A + 'CREDITS.txt', 'w', encoding='utf-8').write(cr)
print('ava ok', len(ids['s']), len(ids['t']))

# Menu "Số liệu sáng kiến": ưu tiên gói Analytics 3D (spacepixelcreative); tạm dùng hình A/B của gói Quality Control
_an = '/home/claude/env4/chart.png'
save(Image.open(_an).convert('RGBA') if os.path.exists(_an) else env2('quality_control_ab_testing'), A + 'nav/chart.png', 96)
