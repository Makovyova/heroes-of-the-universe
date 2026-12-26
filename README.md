# Heroes of the Universe / Герои мироздания

Учебный проект по бизнес-аналитике и геймдизайну: пошаговая RPG с пятью классами, двумя артефактами, пятью обычными боссами и финальным боссом из двух фаз.

## Что внутри

- `data/` — таблицы баланса (`таблица таблиц всего что есть.xlsx`): классы, оружие, броня, расходники, враги, боссы, локации, встречи, формулы.
- `bpmn/` — схемы процессов: торговля, исследование мира, битва.
- `docs/` — BPMN и Use Case (описание процессов и сценариев).
- `guidebook/` — HTML-гайдбук с 8-битными спрайтами (Canvas + Python-генератор).
- `tools/` — Python-скрипты генерации спрайтов (`Pillow`).

## Ключевые правила

- 5 классов: Рыцарь, Монах, Вор, Волшебник, Ниндзя.
- 2 артефакта: 1-й — с босса 1-го акта (Варвар), 2-й — с босса 2-го акта (Вампир).
- 5 обычных боссов: Варвар, Рыцарь, Слизь, Вампир, Тёмный культист.
- Финальный босс — 2 фазы: Маг (фаза 1) → Биомасса (фаза 2).
- Урон: `max(1, Atk − Def)`, где Def = база класса + броня.

## Как собрать гайдбук

```bash
pip install pillow
python tools/generate_art.py
# открыть guidebook/index.html в браузере
```

## 3. Структура репозитория

```
heroes-of-the-universe/
├── README.md
├── data/
│ └── таблица таблиц всего что есть.xlsx
├── bpmn/
│ ├── trade.bpmn
│ ├── movement.bpmn
│ └── battle.bpmn
├── docs/
│ └── BPMN и Use Case.docx
├── guidebook/
│ ├── index.html
│ └── assets/
│ ├── classes/ # knight.png, monk.png, ...
│ ├── bosses/ # barbarian.png, knight_boss.png, ...
│ ├── enemies/ # slime.png, wolf.png, ...
│ └── items/ # sword_rusty.png, potion_hp.png, ...
└── tools/
├── assets-spec.md
└── generate_art.py
```



## 4. `assets-spec.md` — стартовый список спрайтов

Для первого прохода достаточно **5 классов + 7 боссов + 8 иконок расходников** (20 врагов и 31 предмет экипировки можно добавить позже — генератор один и тот же).

```markdown
# Assets spec

## Классы (32×32, front-facing)
- classes/knight.png — Рыцарь: тяжёлые латы, щит, меч
- classes/monk.png — Монах: лёгкие одежды, посох
- classes/rogue.png — Вор: кожаная туника, кинжал
- classes/wizard.png — Волшебник: мантия, посох с кристаллом
- classes/ninja.png — Ниндзя: лёгкая броня, катана

## Боссы (48×48)
- bosses/barbarian.png — Варвар: рогатый шлем, топор, огонь
- bosses/knight_boss.png — Рыцарь-босс: золотые латы, большой щит
- bosses/slime.png — Слизь: большая зелёная капля
- bosses/vampire.png — Вампир: плащ, клыки, красные глаза
- bosses/cultist.png — Тёмный культист: капюшон, посох
- bosses/mage_phase1.png — Маг (фаза 1): синяя мантия, посох
- bosses/biomass_phase2.png — Биомасса (фаза 2): тёмная масса, щупальца

## Расходники (16×16)
- items/potion_hp.png — красное зелье
- items/potion_mp.png — синее зелье
- items/potion_hp_big.png — большое красное
- items/potion_mp_big.png — большое синее
- items/elixir.png — золотой эликсир
- items/antidote.png — зелёный антидот
- items/smoke_bomb.png — дымовая бомба
- items/return_stone.png — камень возврата
