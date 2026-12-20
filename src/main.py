import flet as ft

from character import new_player, status_text, score
from shop import SWORD_PRICE, POTION_PRICE, BRIBE_PRICE
from shop import buy_item, buy_potion, buy_sword
from combat import combat
import story


def main(page: ft.Page):
    page.title = "Äventyret"

    player = {}
    name = ft.TextField(label="Ditt namn", bgcolor="white", color="black")


    if __name__ == "__main__":
        ft.run(main)