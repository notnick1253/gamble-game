import random
import pygame
import json
import requests
import base64

# ------------------ Fenster und Pygame ------------------

pygame.init()

window_x = 600
window_y = 500

screen = pygame.display.set_mode((window_x, window_y))

pygame.display.set_caption("Gamba Gamba V.2")

clock = pygame.time.Clock()

# ------------------ GitHub ------------------

token = ""
tokenn = ['g', 'i', 't', 'h', 'u', 'b', '_', 'p', 'a', 't', '_', '1', '1', 'B', 'V', 'L', 'T', '6', 'I', 'Y', '0', '4', 'L', 'k', 't', 'm', 'L', 'u', 'Q', 'R', 's', 'J', 'h', '_', 'G', 'l', 'i', 'R', '0', 's', 'B', 'q', 'E', 'Y', 'E', 'X', 'R', '9', 'S', 'J', 'X', '6', 'j', 'o', 'g', '6', 'A', 'L', 'n', 'a', 'i', 'o', 'B', 'T', 'n','p', 'S', '5', 'B', 'M', 'N', 'b', '0', 'j', 'L', 'f', 'u', 'M', 'U', 'S', 'V', 'J', 'T', 'Y', 'L', 'A', 'r', 'H', 'V', 'v', 'G', 'h', 'A']
for x in tokenn:
    token += x

owner = "notnick1253"

repo = "acc_server"

branch = "main"

url = f"https://api.github.com/repos/{owner}/{repo}/contents/accounts"

headers = {
    "Accept": "application/vnd.github+json",
    "X-GitHub-Api-Version": "2022-11-28",
}
if token:
    headers["Authorization"] = f"Bearer {token}"

response = requests.get(
    f"https://api.github.com/repos/{owner}/{repo}/contents/assets/crates.json",
    headers=headers,
    params={"ref": branch},
    timeout=15,
)

response.raise_for_status()

content = base64.b64decode(response.json()["content"]).decode("utf-8")

crates_json = json.loads(content)

response = requests.get(
    f"https://api.github.com/repos/{owner}/{repo}/contents/assets/shop.json",
    headers=headers,
    params={"ref": branch},
    timeout=15,
)

response.raise_for_status()

content = base64.b64decode(response.json()["content"]).decode("utf-8")

shop_json = json.loads(content)

schrift = pygame.font.Font(None, 100)

class saving:
    def __init__(self, saved, notsaved):

        self.saved = saved

        self.notsaved = notsaved

    def save(self):

        self.saved = True

        self.notsaved = False

    def notsaving(self):

        self.notsaved = True

        self.saved = False

    def status(self):

        if self.saved:
            return "saved"

        elif self.notsaved:
            return "not saved!!!"

    def force_save(self):

        coins_on_file(coins)


class Skin:
    def __init__(self, skin_id):

        colors = crates_json["items"]["skins"][skin_id]["colors"]

        self.name = skin_id

        self.background = self._parse_rgb(colors["background"])

        self.outer_box = self._parse_rgb(colors["outer box"])

        self.inner_box = self._parse_rgb(colors["inner box"])

        self.slots = self._parse_rgb(colors["slots"])

        all_skins[skin_id] = self

    @staticmethod
    def _parse_rgb(value):

        return tuple(int(part.strip()) for part in value.strip("()").split(","))

    def apply(self):

        global background_color, outer_box_color, slots_color, inner_box_color, current_skin

        background_color = self.background

        outer_box_color = self.outer_box

        inner_box_color = self.inner_box

        slots_color = self.slots

        current_skin = self.name


class Crate:
    def __init__(self, crate_id):

        if crate_id in crates_json["special_crates"]:
            crate = crates_json["special_crates"][crate_id]

        else:
            crate = crates_json["crates"][crate_id]

        self.name = crate["name"]

        self.price = crate["price"]

        self.items = crate["items"]


class Shop:
    def __init__(self, row, id) -> None:

        global shop_max_y

        shop_max_y = 0

        self.row = row

        self.crate = Crate(id)

        shop_layout.setdefault(row, []).append(self.crate)

    def create_layout(layout):

        global shop_max_y

        for row, crates in layout.items():
            if not crates:
                continue

            gap = 10

            crate_width = (500 - (len(crates) - 1) * gap) / len(crates)

            crate_height = 100

            crate_y = 50 + ((crate_height + gap) * (int(row) - 1))

            for index, crate in enumerate(crates):
                x = 50 + index * (crate_width + gap)

                crate.rect = pygame.Rect(x, crate_y, crate_width, crate_height)

                crates_rect.append(crate)

            shop_max_y = max(shop_max_y, crate_y + crate_height + 50)

    def draw(crates):

        for crate in crates:
            center_x = crate.rect[0] + crate.rect[2] / 2

            center_y = crate.rect[1] + crate.rect[3] / 2 + scrool

            pygame.draw.rect(
                screen,
                (255, 255, 255),
                (crate.rect[0], crate.rect[1] + scrool, crate.rect[2], crate.rect[3]),
                1,
                10,
            )

            crate_name_surface = skin_menu_font.render(
                crate.name, False, (255, 255, 255)
            )

            crate_price_surface = skin_menu_font.render(
                f"{crate.price} coins", False, (255, 255, 255)
            )

            pygame.draw.rect(
                screen, (255, 255, 255), (center_x - 20, center_y - 20, 40, 40), 1
            )

            pygame.draw.rect(
                screen, (255, 255, 255), (center_x - 15, center_y - 15, 30, 30), 1
            )

            pygame.draw.line(
                screen,
                (255, 255, 255),
                (center_x - 15, center_y - 15),
                (center_x + 15, center_y + 15),
                1,
            )

            pygame.draw.line(
                screen,
                (255, 255, 255),
                (center_x + 15, center_y - 15),
                (center_x - 15, center_y + 15),
                1,
            )

            screen.blit(
                crate_name_surface,
                (
                    crate.rect[0]
                    + crate.rect[2] / 2
                    - crate_name_surface.get_width() / 2,
                    crate.rect[1] + 10 + scrool,
                ),
            )

            screen.blit(
                crate_price_surface,
                (
                    crate.rect[0]
                    + crate.rect[2] / 2
                    - crate_price_surface.get_width() / 2,
                    crate.rect[1] + crate.rect[3] - 20 + scrool,
                ),
            )

    def tooltip(crate):

        center_x = mouse_pos[0]

        center_y = mouse_pos[1]

        tooltip_text = f"Items: {', '.join(crate.items)}"

        tooltip_surface = skin_menu_fontt.render(tooltip_text, False, (255, 255, 255))

        tooltip_rect = tooltip_surface.get_rect(center=(center_x, center_y - 40))

        pygame.draw.rect(screen, (0, 0, 0), tooltip_rect.inflate(10, 10))

        screen.blit(tooltip_surface, tooltip_rect)


class Item:
    ...


class Slot:
    """Eine unabhängige Walze mit eigenem Ergebnis und eigener Animation."""

    def __init__(self, name, position, symbols_info, speed=300):
        self.name = name
        self.position = float(position)
        self.speed = float(speed)
        self.offset = 0.0
        self.is_spinning = False
        self.width = 70
        self.height = 100
        self.gap = 10
        self.symbols = self.create_symbols(symbols_info)
        if not self.symbols:
            raise ValueError(f"{self.name} hat keine gültigen Symbole.")

        self.symbol_offsets = []
        current_offset = 0
        for symbol in self.symbols:
            self.symbol_offsets.append(current_offset)
            current_offset += symbol["surface"].get_height() + self.gap
        self.total_height = float(current_offset)

        self.anchor_index = next(
            (
                index
                for index, symbol in enumerate(self.symbols)
                if symbol["name"] == "7"
            ),
            0,
        )
        anchor_surface = self.symbols[self.anchor_index]["surface"]
        self.anchor_center = (
            self.symbol_offsets[self.anchor_index] + anchor_surface.get_height() / 2
        )
        self.target_offset = None
        self.distance_to_stop = 0.0
        self.distance_travelled = 0.0
        self.target_symbol = None

    def create_symbols(self, info):
        required_keys = ("symbols", "type", "weight", "size")
        if any(key not in info for key in required_keys):
            raise ValueError("symbols_info braucht symbols, type, weight und size.")

        lengths = {len(info[key]) for key in required_keys}
        if len(lengths) != 1:
            raise ValueError(
                "Die Symbol-, Typ-, Gewicht- und Größenlisten müssen gleich lang sein."
            )

        symbols = []
        for name, kind, weight, size in zip(
            info["symbols"],
            info["type"],
            info["weight"],
            info["size"],
        ):
            if weight < 0:
                raise ValueError("Symbolgewichte dürfen nicht negativ sein.")

            if kind == "img":
                surface = pygame.transform.smoothscale(
                    pygame.image.load(f"gamble game/assets/{name}.svg"),
                    size,
                )
            elif kind == "text":
                surface = schrift.render(str(name), False, (255, 255, 255))
            elif kind == "text-combi":
                surface = schrift.render("".join(name), False, (255, 255, 255))
            else:
                continue

            symbols.append(
                {
                    "name": name,
                    "type": kind,
                    "weight": weight,
                    "surface": surface,
                }
            )

        if symbols and sum(symbol["weight"] for symbol in symbols) <= 0:
            raise ValueError("Mindestens ein Symbolgewicht muss größer als 0 sein.")
        return symbols

    def choose_symbol(self):
        return random.choices(
            self.symbols,
            weights=[symbol["weight"] for symbol in self.symbols],
            k=1,
        )[0]

    def get_target_offset(self, chosen_symbol):
        chosen_index = self.symbols.index(chosen_symbol)
        chosen_surface = chosen_symbol["surface"]
        chosen_center = (
            self.symbol_offsets[chosen_index] + chosen_surface.get_height() / 2
        )
        return (chosen_center - self.anchor_center) % self.total_height

    def start(self, chosen_symbol, distance_to_stop):
        """Startet mit festem Ergebnis und vorbereitetem Stopp-Abstand."""
        if self.is_spinning:
            return

        self.target_symbol = chosen_symbol
        self.target_offset = self.get_target_offset(chosen_symbol)
        self.distance_to_stop = max(0.0, float(distance_to_stop))
        self.distance_travelled = 0.0
        self.is_spinning = True

    def stop(self):
        """Setzt die Walze direkt auf ihr geplantes Ergebnis (z. B. beim Beenden)."""
        if not self.is_spinning:
            return
        self.offset = self.target_offset
        self.distance_travelled = self.distance_to_stop
        self.is_spinning = False

    def update(self, dt):
        if self.is_spinning and self.total_height > 0:
            step = max(0.0, self.speed * dt)
            remaining = self.distance_to_stop - self.distance_travelled
            if step >= remaining:
                self.offset = self.target_offset
                self.distance_travelled = self.distance_to_stop
                self.is_spinning = False
            else:
                self.offset = (self.offset + step) % self.total_height
                self.distance_travelled += step

    def draw(self, target_screen, center_x, center_y):
        column_rect = pygame.Rect(
            round(center_x + self.position - self.width / 2),
            round(center_y - self.height / 2),
            self.width,
            self.height,
        )
        pygame.draw.rect(target_screen, slots_color, column_rect)

        previous_clip = target_screen.get_clip()
        target_screen.set_clip(column_rect)
        start_y = center_y - self.anchor_center - self.offset

        for cycle in range(-2, 3):
            for index, symbol in enumerate(self.symbols):
                surface = symbol["surface"]
                y = start_y + self.symbol_offsets[index] + cycle * self.total_height
                x = center_x + self.position - surface.get_width() / 2
                target_screen.blit(surface, (round(x), round(y)))

        target_screen.set_clip(previous_clip)
        pygame.draw.rect(target_screen, inner_box_color, column_rect, 2)

        
class Slot_system:
    """Erstellt und steuert eine Anordnung aus drei oder fünf Walzen."""

    def __init__(self, name, amount, symbols_info, coin_reback_combis):
        if amount not in (3, 5):
            raise ValueError("Ein Slot-System muss 3 oder 5 Walzen haben.")
        self.name = name
        self.amount = amount
        self.slots = self.create_slots(symbols_info)
        self.chosen_symbols = []
        self.chosen_numbers = []
        self.last_result = []
        self.payout = False
        self.payout_combis = coin_reback_combis
        self.info = symbols_info
        self.bet_amount = 100

    def create_slots(self, symbols_info):
        slots = []
        for index in range(self.amount):
            position = (index - (self.amount - 1) / 2) * 80
            slot = Slot(
                name=f"{self.name}_{index + 1}",
                position=position,
                symbols_info=symbols_info,
                speed=600,
            )
            slots.append(slot)
        return slots

    @staticmethod
    def _symbol_label(symbol_name):
        if isinstance(symbol_name, (tuple, list)):
            return "".join(str(part) for part in symbol_name)
        return str(symbol_name)

    def choose_numbers(self):
        """Wählt vor dem Drehen das gewichtete Ergebnis jeder Walze."""
        self.chosen_symbols = [slot.choose_symbol() for slot in self.slots]
        self.chosen_numbers = [
            self._symbol_label(symbol["name"]) for symbol in self.chosen_symbols
        ]
        return list(self.chosen_numbers)

    def start(self):
        global coins
        if self.is_spinning:
            return list(self.chosen_numbers)

        if coins < self.bet_amount:
            return

        coins -= self.bet_amount
        self.payout = True

        # Alle Ergebnisse werden vor der Animation festgelegt.
        self.choose_numbers()
        self.last_result = []

        # Die erste Walze fährt mindestens zwei Runden. Jede weitere Walze
        # fährt eine zusätzliche volle Runde, nachdem die vorige gestoppt hat,
        # und wartet dann bis ihr gewähltes Symbol mittig ausgerichtet ist.
        track_height = self.slots[0].total_height
        planned_stops = []
        previous_stop_distance = None
        for index, (slot, chosen_symbol) in enumerate(
            zip(self.slots, self.chosen_symbols)
        ):
            target_offset = slot.get_target_offset(chosen_symbol)
            if index == 0:
                alignment_distance = (target_offset - slot.offset) % track_height
                stop_distance = 2 * track_height + alignment_distance
            else:
                offset_when_previous_stops = (
                    slot.offset + previous_stop_distance
                ) % track_height
                alignment_distance = (
                    target_offset - offset_when_previous_stops
                ) % track_height
                stop_distance = (
                    previous_stop_distance + track_height + alignment_distance
                )

            planned_stops.append(stop_distance)
            previous_stop_distance = stop_distance

        for slot, chosen_symbol, stop_distance in zip(
            self.slots,
            self.chosen_symbols,
            planned_stops,
        ):
            slot.start(chosen_symbol, stop_distance)
        return list(self.chosen_numbers)

    def stop(self):
        for slot in self.slots:
            slot.stop()

    def update(self, dt):
        for slot in self.slots:
            slot.update(dt)
        if not self.is_spinning and self.chosen_numbers:
            self.last_result = list(self.chosen_numbers)

        if not self.is_spinning and self.payout:
            self.coin_reback()

    @property
    def is_spinning(self):
        return any(slot.is_spinning for slot in self.slots)

    def draw(self, target_screen, center_x, center_y):
        for slot in self.slots:
            slot.draw(target_screen, center_x, center_y)

    def coin_reback(self):
        global coins
        self.payout = False

        base_payout_total = 0

        for symbol, payouts_by_count in self.payout_combis.items():
            sym_amount = self.last_result.count(symbol)

            if sym_amount in payouts_by_count:
                base_payout = payouts_by_count[sym_amount]
                base_payout_total += base_payout

        payout = round(base_payout_total * self.bet_amount / 100)

        coins += payout

def get_active_slot_system():
    return slot3 if slot_size == 3 else slot5

# update_check()

indicator = saving(True, False)

# -------------------- Skins, Crates ----------------------

all_skins = {}

shop_layout = {}

crates_rect = []

scrool = 0

# ----------------------- slot system ---------------------

test = 0

slot3_info = {
    "symbols": ["Cherrie", "Dollar", "Grapes", "Strawberry", "7"],
    "type": ["img", "img", "img", "img", "text"],
    "weight": [40, 5, 20, 25, 10],
    "size": [(64, 64), (48, 48), (64, 64), (64, 64), None],
}

slot5_info = {
    "symbols": [
        "Cherrie",
        "Dollar",
        "Grapes",
        "Strawberry",
        "7",
        ("X", "-", "M", "A", "S"),
    ],
    "type": ["img", "img", "img", "img", "text", "text-combi"],
    "weight": [40, 5, 20, 25, 5, 5],
    "size": [(64, 64), (48, 48), (64, 64), (64, 64), None, None],
}

slot3_combis = {
    "Cherrie": {3: 100},
    "Dollar": {1: 100, 2: 300, 3: 1_000},
    "Grapes": {3: 300},
    "Strawberry": {3: 200},
    "7": {3: 10_000},
}

slot5_combis = {
    "Cherrie": {4: 200, 5: 500},
    "Dollar": {
        1: 100,
        2: 200,
        3: 500,
        4: 1_000,
        5: 10_000,
    },
    "Grapes": {3: 300, 4: 1_200, 5: 4_000},
    "Strawberry": {3: 200, 4: 500, 5: 1_00},
    "7": {3: 1_000, 4: 4_000, 5: 15_000},
    "X-MAS": {3: 800, 4: 5_000, 5: 25_000},
}

slot3 = Slot_system("slot3", 3, slot3_info, slot3_combis)

slot5 = Slot_system("slot5", 5, slot5_info, slot5_combis)

# ------------------ Eingaben und Status ------------------

username_input = "username"

password_input = "password"

visibility = False

typing_password = False

typing_user = False

acc_not_found = False

default_password = True

default_user = True

error = False

menu_state = "sign in"

tooltip = False

# ------------------ Rechtecke und Positionen ------------------

username_box_rect = pygame.rect.Rect(window_x / 2 - 100, window_y / 2, 200, 35)

password_box_rect = pygame.rect.Rect(window_x / 2 - 100, window_y / 2 + 40, 200, 35)

save_font_rect = pygame.rect.Rect(window_x - 80, window_y - 20, 80, 20)

settings_rect = pygame.rect.Rect(window_x - 30, 10, 20, 15)

exit_button_rect = pygame.rect.Rect(10, 10, 30, 30)

lever_x = window_x / 2 + 170

lever_top = window_y / 2 - 70

lever_bottom = window_y / 2 + 100

knob_y = lever_top

knob = pygame.Rect(0, 0, 20, 20)

switch_button = pygame.Rect(window_x / 2 - 25, 10, 50, 20)
shop_symbol = pygame.Rect(window_x - 42, 0, 42, 35)

# ------------------ Schriftarten und Fehlermeldung ------------------

title = pygame.font.Font(None, 50)

inputt = pygame.font.Font(None, 30)

error_font = pygame.font.Font(None, 20)

error_message_surface = error_font.render(
    "password or username is wrong. Please try again", True, (255, 0, 0)
)

hdhjs = pygame.font.Font(None, 35)

creator = pygame.font.Font(None, 20)

switch_font = pygame.font.Font(None, 43)

skin_menu_fontt = pygame.font.Font(None, 25)

skin_menu_font = pygame.font.Font(None, 20)

# Zeitsteuerung
INTERVALL = 60_000  # Millisekunden
naechste_ausfuehrung = pygame.time.get_ticks() + INTERVALL

# ------------------ Slot-Spiel ------------------

zahlen = [1, 2, 3, 4, 5, 6, 7, 8, 9]

slot_running = False

slot_timer = 0

slot_duration = 1.5

# 3 oder 5 Slots

slot_size = 3

current_numbers_3 = [7, 7, 7]

current_numbers_5 = [7, 7, 7, 7, 7]

dragging = False

returning = False


def load_skins(user):

    global current_skin

    user_skins = user["user"]["assets"]["skins"]

    current_skin = user["user"]["current_skin"]

    for skin in user_skins:
        Skin(skin)

def load_shop(shop):

    for shop_id, crate_ids in shop["shop"].items():
        for crate_id in crate_ids:
            Shop(shop_id, crate_id)

    Shop.create_layout(shop_layout)

def coins_on_file():

    indicator.notsaving()

    get_response = requests.get(
        f"{url}/{username_input}.json",
        headers=headers,
        params={"ref": branch},
        timeout=15,
    )

    get_response.raise_for_status()

    data = get_response.json()

    account["user"]["assets"]["coins"] = coins

    account["user"]["current_skin"] = current_skin

    content = base64.b64encode(
        json.dumps(account, ensure_ascii=False, indent=2).encode("utf-8")
    ).decode("utf-8")

    put_response = requests.put(
        f"{url}/{username_input}.json",
        headers=headers,
        json={
            "message": f"Coins für {username_input} aktualisieren",
            "content": content,
            "sha": data["sha"],
            "branch": branch,
        },
        timeout=15,
    )

    put_response.raise_for_status()

    if put_response.status_code == 200:
        indicator.save()

def password_visibility(password, visibility):

    global eye_rect

    eye_rect = pygame.Rect(window_x / 2 + 73, window_y / 2 + 48, 24, 20)

    pygame.draw.ellipse(
        screen, (255, 255, 255), (window_x / 2 + 75, window_y / 2 + 51.25, 20, 12.5)
    )

    pygame.draw.circle(screen, (0, 0, 0), (window_x / 2 + 85, window_y / 2 + 57.5), 6)

    if not visibility and not default_password:
        pygame.draw.line(
            screen,
            (255, 255, 255),
            (window_x / 2 + 75, window_y / 2 + 51.25),
            (window_x / 2 + 95, window_y / 2 + 63.75),
            2,
        )

        password = "*" * len(password)

    elif not visibility:
        pygame.draw.line(
            screen,
            (255, 255, 255),
            (window_x / 2 + 75, window_y / 2 + 51.25),
            (window_x / 2 + 95, window_y / 2 + 63.75),
            2,
        )

    return password

def check_accounts(user, password):

    global error, coins, account, account_sha

    response = requests.get(
        f"{url}/{user}.json",
        headers=headers,
        params={"ref": branch},
        timeout=15,
    )

    if response.status_code == 404:
        error = True

        return

    response.raise_for_status()

    data = response.json()

    account_sha = data["sha"]

    file_bytes = base64.b64decode(data["content"])

    account = json.loads(file_bytes.decode("utf-8"))

    if response.status_code == 200:
        if error:
            error = not error

        if password == account["user"]["password"]:
            coins = account["user"]["assets"]["coins"]

            load_skins(account)

            return True

        else:
            error = not error

def handle(slots):

    global knob

    pygame.draw.rect(
        screen,
        background_color,
        (
            window_x / 2 + 160 + slots,
            100,
            window_x - (window_x / 2 + 145) + slots,
            window_y - 200,
        ),
    )

    pygame.draw.rect(
        screen, inner_box_color, (window_x / 2 + 155 + slots, window_y / 2 - 25, 30, 50)
    )

    pygame.draw.line(
        screen,
        outer_box_color,
        (lever_x + slots, knob_y),
        (lever_x + slots, window_y / 2),
        7,
    )

    knob = pygame.draw.circle(screen, slots_color, (lever_x + slots, knob_y), 10)

def build_slot(size):
    """Zeichnet das gemeinsame Gehäuse und die Walzen der gewählten Anordnung."""
    global slots

    if size == 3:
        slots = 0
        case_rect = pygame.Rect(
            window_x / 2 - 155,
            window_y / 2 - 85,
            310,
            155,
        )
        inner_rect = pygame.Rect(
            window_x / 2 - 130,
            window_y / 2 - 60,
            260,
            130,
        )
    else:
        slots = 80
        case_rect = pygame.Rect(
            window_x / 2 - 235,
            window_y / 2 - 85,
            470,
            155,
        )
        inner_rect = pygame.Rect(
            window_x / 2 - 210,
            window_y / 2 - 60,
            420,
            130,
        )

    pygame.draw.rect(screen, outer_box_color, case_rect)
    pygame.draw.rect(screen, inner_box_color, inner_rect)
    get_active_slot_system().draw(screen, window_x / 2, window_y / 2)

def switch():

    if slot_size == 5:
        left = (255, 255, 255)

        right = (0, 0, 0)

        block = (window_x / 2 + 4, 14, 22, 25)

    elif slot_size == 3:
        left = (0, 0, 0)

        right = (255, 255, 255)

        block = (window_x / 2 - 26, 14, 22, 25)

    screen.fill(background_color, (window_x / 2 - 30, 0, 60, 115))

    pygame.draw.rect(
        screen, outer_box_color, (window_x / 2 - 35, window_y / 2 - 85, 70, 25)
    )

    pygame.draw.rect(
        screen, inner_box_color, (window_x / 2 - 35, window_y / 2 - 60, 70, 15)
    )

    pygame.draw.rect(screen, (255, 255, 255), (window_x / 2 - 30, 10, 60, 33), 1)

    pygame.draw.rect(
        screen,
        (255, 255, 255),
        block,
    )

    die_drei = switch_font.render("3", True, left)

    drei_x = die_drei.get_width()

    die_fünf = switch_font.render("5", True, right)

    fünf_x = die_fünf.get_width()

    screen.blit(die_drei, (int(window_x / 2 - 15 - drei_x / 2), 13))

    screen.blit(die_fünf, (int(window_x / 2 + 15 - fünf_x / 2), 13))

def alle_60_sekunden():

    jetzt = pygame.time.get_ticks()

    if jetzt - alle_60_sekunden.letzte_ausfuehrung >= 60_000:
        # Hier deine Aktion einfügen

        coins_on_file(coins)

        alle_60_sekunden.letzte_ausfuehrung = jetzt

def save_indicator(status):

    global save_font, save_font_widht

    save_font = creator.render(indicator.status(), True, (255, 255, 255))

    save_font_widht = save_font.get_width()

def hex(r, g, b):

    return f"#{r:02X}{g:02X}{b:02X}"

alle_60_sekunden.letzte_ausfuehrung = pygame.time.get_ticks()

load_shop(shop_json)

settings_btn = pygame.Rect(0, 0, 0, 0)
skins_btn = pygame.Rect(0, 0, 0, 0)
inventory_skin = []

running = True
dt = 1 / 60

while running:
    alle_60_sekunden()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            if dragging:
                get_active_slot_system().stop()
            running = False

        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if menu_state == "slot machine":
                if knob.collidepoint(event.pos) and not slot_running:
                    dragging = True
                    returning = False
                elif switch_button.collidepoint(event.pos) and not slot_running:
                    slot_size = 5 if slot_size == 3 else 3
                elif save_font_rect.collidepoint(event.pos):
                    indicator.force_save()
                elif shop_symbol.collidepoint(event.pos):
                    menu_state = "shop"

            elif menu_state == "sign in":
                if eye_rect.collidepoint(event.pos):
                    visibility = not visibility
                elif password_box_rect.collidepoint(event.pos):
                    if default_password:
                        password_input = ""
                        default_password = False
                    typing_user = False
                    typing_password = True
                elif username_box_rect.collidepoint(event.pos):
                    if default_user:
                        username_input = ""
                        default_user = False
                    typing_password = False
                    typing_user = True
                else:
                    typing_password = False
                    typing_user = False

            elif menu_state == "settings":
                if exit_button_rect.collidepoint(event.pos):
                    menu_state = "esc menu"

            elif menu_state == "esc menu":
                if settings_btn.collidepoint(event.pos):
                    menu_state = "settings"
                elif skins_btn.collidepoint(event.pos):
                    menu_state = "skins"

            elif menu_state == "skins":
                for rect, skin in inventory_skin:
                    if rect.collidepoint(event.pos):
                        skin.apply()
                        indicator.notsaving()
                        break

            elif menu_state == "shop" and exit_button_rect.collidepoint(event.pos):
                menu_state = "slot machine"
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 3:
            for crate in crates_rect:
                if crate.rect.collidepoint(event.pos[0], event.pos[1] - scrool):
                    mouse_pos = event.pos
                    tooltip = True
                    tooltip_crate = crate
                    break

        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            if dragging:
                # Beim Loslassen zieht sich der Hebel zurück und die Walzen starten.
                get_active_slot_system().start()
                slot_running = True
                dragging = False
                returning = True

        elif event.type == pygame.KEYDOWN and menu_state == "sign in":
            if typing_user:
                if default_user:
                    username_input = ""
                    default_user = False
                if event.key == pygame.K_BACKSPACE:
                    username_input = username_input[:-1]
                elif event.key == pygame.K_RETURN:
                    typing_user = False
                    typing_password = True
                elif event.unicode and event.key != pygame.K_ESCAPE:
                    username_input += event.unicode

            elif typing_password:
                if default_password:
                    password_input = ""
                    default_password = False
                if event.key == pygame.K_BACKSPACE:
                    password_input = password_input[:-1]
                elif event.key == pygame.K_RETURN:
                    if password_input and username_input:
                        if check_accounts(username_input, password_input):
                            menu_state = "slot machine"
                        else:
                            menu_state = "sign in"
                elif event.unicode and event.key != pygame.K_ESCAPE:
                    password_input += event.unicode

        elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            if menu_state == "slot machine":
                menu_state = "esc menu"
            elif menu_state in ("settings", "skins", "shop"):
                menu_state = "esc menu"
            elif menu_state == "esc menu":
                menu_state = "slot machine"

        elif event.type == pygame.MOUSEWHEEL and menu_state == "shop":
            max_scroll = max(0, shop_max_y - screen.get_height())
            scrool += event.y * 20
            scrool = max(-max_scroll, min(0, scrool))

    screen.fill("black")

    if menu_state == "slot machine":
        active_slot_system = get_active_slot_system()
        active_slot_system.update(dt)
        if slot_running and not active_slot_system.is_spinning:
            # Alle Walzen sind jetzt auf ihren vorher gewählten Ergebnissen.
            slot_running = False

        all_skins[current_skin].apply()

        screen.fill(background_color)

        if dragging:
            mouse_y = pygame.mouse.get_pos()[1]

            knob_y = mouse_y

            if knob_y > lever_bottom:
                knob_y = lever_bottom

            if knob_y < lever_top:
                knob_y = lever_top

        if returning and not dragging:
            speed = 225

            knob_y -= speed * dt

            if knob_y <= lever_top:
                knob_y = lever_top

                returning = False

        # Hier stellst du 3 oder 5 Slots ein

        build_slot(slot_size)

        save_indicator(None)

        creator_schrift = creator.render(
            "- created by not.nick -", True, (150, 150, 150)
        )

        creator_x = creator_schrift.get_width()

        creator_x = creator_schrift.get_width()

        screen.blit(save_font, (window_x - save_font_widht - 10, window_y - 20))

        screen.blit(creator_schrift, (window_x / 2 - creator_x / 2, window_y - 20))

        coin_count = hdhjs.render(f"coins: {coins}", True, (255, 255, 255))

        screen.blit(coin_count, (10, 10))

        switch()

        pygame.draw.rect(screen, background_color, shop_symbol)

        pygame.draw.polygon(
            screen,
            (255, 255, 255),
            [
                (window_x - 35, 35),
                (window_x - 15, 35),
                (window_x - 10, 20),
                (window_x - 40, 20),
            ],
            1,
        )

        pygame.draw.rect(screen, (255, 255, 255), (window_x - 42, 17, 34, 4), 1, 5)

        pygame.draw.line(
            screen, (255, 255, 255), (window_x - 30, 23), (window_x - 25, 10), 2
        )

        pygame.draw.line(
            screen, (255, 255, 255), (window_x - 20, 23), (window_x - 25, 10), 2
        )

        handle(slots)

    elif menu_state == "sign in":
        if not username_input and not typing_user:
            default_user = True
            username_input = "username"

        if not password_input and not typing_password:
            default_password = True
            password_input = "password"

        title_surface = title.render("Sign In", True, (255, 255, 255))
        username_surface = inputt.render(username_input, True, (255, 255, 255))
        password_surface = inputt.render(
            password_visibility(password_input, visibility),
            True,
            (255, 255, 255),
        )
        title_rect = title_surface.get_rect(center=(window_x // 2, window_y // 2 - 50))

        pygame.draw.rect(screen, (255, 255, 255), username_box_rect, 1)
        pygame.draw.rect(screen, (255, 255, 255), password_box_rect, 1)
        screen.blit(title_surface, title_rect)
        screen.blit(
            username_surface,
            (username_box_rect[0] + 5, username_box_rect[1] + 6),
        )
        screen.blit(
            password_surface,
            (password_box_rect[0] + 5, password_box_rect[1] + 6),
        )

        if error:
            error_width = error_message_surface.get_width()
            screen.blit(
                error_message_surface,
                (window_x / 2 - error_width / 2, window_y / 2 - 20),
            )

    elif menu_state == "esc menu":
        settings_btn = pygame.draw.rect(
            screen,
            (255, 255, 255),
            (window_x / 2 - 75, window_y / 2 - 25, 150, 50),
            1,
        )
        skins_btn = pygame.draw.rect(
            screen,
            (255, 255, 255),
            (window_x / 2 - 75, window_y / 2 + 30, 150, 50),
            1,
        )
        settings_surface = title.render("Settings", True, (255, 255, 255))
        skins_surface = title.render("Skins", True, (255, 255, 255))
        screen.blit(
            settings_surface,
            (window_x / 2 - settings_surface.get_width() / 2, window_y / 2 - 20),
        )
        screen.blit(
            skins_surface,
            (window_x / 2 - skins_surface.get_width() / 2, window_y / 2 + 35),
        )

    elif menu_state == "settings":
        settings_title = title.render("Settings", True, (255, 255, 255))

        settings_title_widht = settings_title.get_width()

        # exit btn

        pygame.draw.rect(screen, (255, 0, 0), exit_button_rect)

        pygame.draw.line(screen, (255, 255, 255), (15, 15), (35, 35), 3)

        pygame.draw.line(screen, (255, 255, 255), (35, 15), (15, 35), 3)

        # autosave intervall

        screen.blit(settings_title, (window_x / 2 - settings_title_widht / 2, 10))

    elif menu_state == "skins":
        all_skins[current_skin].apply()

        skins_title = title.render("Skins", True, (255, 255, 255))

        pygame.draw.rect(
            screen,
            outer_box_color,
            (window_x / 2 - 100, 50, window_x / 2 + 90, window_y - 60),
            0,
            15,
        )

        # ----- current color display -----

        pygame.draw.rect(
            screen, (255, 255, 255), (50, window_y / 2 - 120, 100, 100), 1, 15
        )

        pygame.draw.rect(
            screen, background_color, (70, window_y / 2 - 110, 60, 60), 0, 15
        )

        pygame.draw.rect(
            screen, (255, 255, 255), (70, window_y / 2 - 110, 60, 60), 1, 15
        )

        current_skin_surface = skin_menu_fontt.render(
            current_skin, False, (255, 255, 255)
        )

        background_surface = skin_menu_font.render(
            "background:", False, (255, 255, 255)
        )

        background_hex_surface = skin_menu_font.render(
            hex(*background_color), False, (255, 255, 255)
        )

        pygame.draw.rect(
            screen,
            background_color,
            (
                115,
                window_y / 2 - 5,
                background_hex_surface.get_width() + 10,
                background_hex_surface.get_height() + 5,
            ),
            0,
            5,
        )

        outer_box_surface = skin_menu_font.render("outer box:", False, (255, 255, 255))

        outer_box_hex_surface = skin_menu_font.render(
            hex(*outer_box_color), False, (255, 255, 255)
        )

        pygame.draw.rect(
            screen,
            outer_box_color,
            (
                115,
                window_y / 2 + 25,
                outer_box_hex_surface.get_width() + 10,
                outer_box_hex_surface.get_height() + 5,
            ),
            0,
            5,
        )

        inner_box_surface = skin_menu_font.render("inner box:", False, (255, 255, 255))

        inner_box_hex_surface = skin_menu_font.render(
            hex(*inner_box_color), False, (255, 255, 255)
        )

        pygame.draw.rect(
            screen,
            inner_box_color,
            (
                115,
                window_y / 2 + 55,
                inner_box_hex_surface.get_width() + 10,
                inner_box_hex_surface.get_height() + 5,
            ),
            0,
            5,
        )

        slots_surface = skin_menu_font.render("slots:", False, (255, 255, 255))

        slots_hex_surface = skin_menu_font.render(
            hex(*slots_color), False, (255, 255, 255)
        )

        pygame.draw.rect(
            screen,
            slots_color,
            (
                115,
                window_y / 2 + 85,
                slots_hex_surface.get_width() + 10,
                slots_hex_surface.get_height() + 5,
            ),
            0,
            5,
        )

        # ---------------------------------

        # --------- skins display ---------

        skin_num_x = 0

        skin_num_y = 0

        inventory_skin = []

        for name, skin in all_skins.items():
            if skin_num_x == 5:
                skin_num_x = 0

                skin_num_y += 1

            rect = pygame.draw.rect(
                screen,
                skin.background,
                (
                    window_x / 2 + (75 * skin_num_x) - 90,
                    window_y / 2 - 190 + (75 * skin_num_y),
                    70,
                    70,
                ),
                0,
                15,
            )

            pygame.draw.rect(
                screen,
                (255, 255, 255),
                (
                    window_x / 2 + (75 * skin_num_x) - 90,
                    window_y / 2 - 190 + (75 * skin_num_y),
                    70,
                    70,
                ),
                1,
                15,
            )

            pygame.draw.rect(
                screen,
                skin.background,
                (
                    window_x / 2 + (75 * skin_num_x) - 76,
                    window_y / 2 - 185 + (75 * skin_num_y),
                    42,
                    10.5,
                ),
                0,
                -1,
                10,
                10,
            )

            pygame.draw.rect(
                screen,
                skin.outer_box,
                (
                    window_x / 2 + (75 * skin_num_x) - 76,
                    window_y / 2 - 174.5 + (75 * skin_num_y),
                    42,
                    10.5,
                ),
            )

            pygame.draw.rect(
                screen,
                skin.inner_box,
                (
                    window_x / 2 + (75 * skin_num_x) - 76,
                    window_y / 2 - 164 + (75 * skin_num_y),
                    42,
                    10.5,
                ),
            )

            pygame.draw.rect(
                screen,
                skin.slots,
                (
                    window_x / 2 + (75 * skin_num_x) - 76,
                    window_y / 2 - 153.5 + (75 * skin_num_y),
                    42,
                    10.5,
                ),
                0,
                -1,
                -1,
                -1,
                10,
                10,
            )

            pygame.draw.rect(
                screen,
                (255, 255, 255),
                (
                    window_x / 2 + (75 * skin_num_x) - 76,
                    window_y / 2 - 185 + (75 * skin_num_y),
                    42,
                    42,
                ),
                2,
                10,
            )

            surface = skin_menu_font.render(name, False, (255, 255, 255))

            screen.blit(
                surface,
                (
                    window_x / 2 + (75 * skin_num_x) - 55 - ((surface.get_width()) / 2),
                    window_y / 2 - 137.5 + (75 * skin_num_y),
                ),
            )

            inventory_skin.append((rect, skin))

            skin_num_x += 1

        # ---------------------------------

        screen.blit(background_surface, (15, window_y / 2))

        screen.blit(background_hex_surface, (120, window_y / 2))

        screen.blit(outer_box_surface, (15, window_y / 2 + 30))

        screen.blit(outer_box_hex_surface, (120, window_y / 2 + 30))

        screen.blit(inner_box_surface, (15, window_y / 2 + 60))

        screen.blit(inner_box_hex_surface, (120, window_y / 2 + 60))

        screen.blit(slots_surface, (15, window_y / 2 + 90))

        screen.blit(slots_hex_surface, (120, window_y / 2 + 90))

        screen.blit(
            current_skin_surface,
            (100 - (current_skin_surface.get_width()) / 2, window_y / 2 - 42),
        )

        screen.blit(skins_title, (window_x / 2 - (skins_title.get_width()) / 2, 10))

    elif menu_state == "shop":
        shop_surface = title.render("Shop", False, (255, 255, 255))

        Shop.draw(crates_rect)

        pygame.draw.rect(screen, (0, 0, 0), (0, 0, window_x, 50))

        # exit btn

        pygame.draw.rect(screen, (255, 0, 0), exit_button_rect)

        pygame.draw.line(screen, (255, 255, 255), (15, 15), (35, 35), 3)

        pygame.draw.line(screen, (255, 255, 255), (35, 15), (15, 35), 3)

        screen.blit(shop_surface, (window_x / 2 - shop_surface.get_width() / 2, 10))

        if tooltip:
            Shop.tooltip(tooltip_crate)

    pygame.display.update()

    dt = clock.tick(60) / 1000

coins_on_file()
pygame.quit()