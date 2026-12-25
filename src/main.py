import flet as ft

from character import new_player, status_text, score
from shop import SWORD_PRICE, POTION_PRICE, BRIBE_PRICE
from shop import buy_item, buy_potion, buy_sword
from combat import combat
import story
from show import show_scene


def main(page: ft.Page):
    page.title = "Äventyret"

    player = {}
    name = ft.TextField(label="Ditt namn", bgcolor="white", color="black")

    def show(image, title, text, buttons):
        status=""
        if player:
            status= status_text(player)

        show_scene(page, image, title, text, buttons, status)




    def show_start(message):
        show("start.jpg", "Äventyret", message, 
            [name, 
            ft.Button("Starta", on_click=start_game)]
            )

    def start_game(e):
        if name.value.strip()== "":
            show_start(story.START + "\n\n Du måste skriva ditt namn först.")
            return
        player.update(new_player(name.value.strip()))
        village()




    def village(e=None):
        show("village.jpg", "Byn", story.village_text(player["name"]), 
            [
                ft.Button("Affären", on_click=shop),
                ft.Button("Bron", on_click=bridge)
            ])




    def shop(e=None, message=story.SHOP):
        show("shop.jpg", "Affären", message, 
            [
                ft.Button(f"Köp svärd för ({SWORD_PRICE} guld)", on_click=sword),
                ft.Button("Tillbaka till byn", on_click=village)
            ])

    def sword(e):
        shop(message=buy_sword(player))




    def bridge(e=None, message= story.BRIDGE):
        show("bridge.jpg", "Bron", message, 
            [
                ft.Button("Slåss", on_click= fight),
                ft.Button(f"Muta med ({BRIBE_PRICE} guld)", on_click= bribe),
                ft.Button("Tillbaka till byn", on_click= village)
            ])

    def fight(e):
        won= combat(player)

        if player["health"] <= 0:
            ending(message="Du förlorade kampen mot draken.")
        elif won:
            forest("Du vann över draken och har räddat kungariket.")
        else:
            bridge(message="Du är för svag utan ett svärd. \n Köp ett svärd för att försvara dig.")

    def bribe(e):
        player["gold"], success = buy_item(player["gold"], BRIBE_PRICE)

        if success:
            forest("Draken tog emot guldet och du lyckades ta dig förbi.")
        else:
            bridge(message= "Du har för lite guld")




    def forest(message):
        show("forest.jpg", "Skogen", message + "\n\n" + story.FOREST,
            [
               ft.Button("Hjälp vandraren", on_click= help_person),
               ft.Button("Gå vidare utan att hjälpa", on_click= merchant) 
            ])

    def help_person(e):
        message = story.help_wanderer(player)
        merchant(message= message+ "\n\n" + story.MERCHANT)
        



    def merchant(e=None, message= story.MERCHANT):
        show("merchant.jpg", "Handelsmannen", message, 
            [
                ft.Button(f"Köp hälsodryck ({POTION_PRICE} guld)", on_click= potion),
                ft.Button("Tillbaka till byn", on_click= village),
                ft.Button("Avsluta", on_click= ending)
            ])

    def potion(e):
        merchant(message=buy_potion(player))




    def ending(e=None, message=""):
        text = message + "\n" + story.get_ending(player)
        text += "\n Poäng: " + str(score(player))

        show("end.jpg", "Äventyrets slut.", text,
            [
                ft.Button("Spela igen", on_click= restart)
            ])

    def restart(e):
        player.clear()
        name.value = ""
        show_start(story.START)

    name.on_submit = start_game
    show_start(story.START)




if  __name__ == "__main__":
    ft.run(main)