import pygame, setting, savefile, math

pygame.font.init()



# Variables
game_button_colour1 = setting.table_accent_colour
game_button_colour2 = setting.table_accent_colour
game_button_colour3 = setting.table_accent_colour

game_button_values = [False, False, False, False]

game_button_colours = [game_button_colour1, game_button_colour2, game_button_colour3]

number_acronym = ("", "K", "M", "B", "T", "Qa", "Qi", "Sx", "Sp", "Oc", "No")

original_bet = ""
original_bet_modified = 0.0
simplified_bet = "___"
betting = False
outcome_bet = "___"
bet_overflow = False
revolk_bet_leeway = False
game_running = False

bet_indicating_colour = setting.dirty_white

def bet_simplificator(ob):
        if "." not in ob:
            ob += ".00"
        value, decimal = ob.split(".")
        if len(value) > 3:
            if (len(value)-1) % 3 == 0: #3n+1
                simple_value = value[:3]
                edit_value = simple_value[:1]
                decimal_value = simple_value [1:]
            elif (len(value)-2) % 3 == 0: #3n+2
                simple_value = value[:4]
                edit_value = simple_value[:2]
                decimal_value = simple_value [2:]
            elif (len(value)-3) % 3 == 0: #3n+3
                simple_value = value[:5]
                edit_value = simple_value[:3]
                decimal_value = simple_value [3:]
            
            if len(value)/3 == len(value)//3:
                edit_value = value[:((len(value)-(3*((len(value)//3)-1))))]
                return edit_value + "." + decimal_value + number_acronym[(len(value) // 3) -1]
            else:
                edit_value = value[:((len(value)-(3*(len(value)//3))))]
                return edit_value + "." + decimal_value + number_acronym[len(value) // 3]
        else:
            if len(value) == 3 or len(value) == 2 or len(value) == 1:
                return f"{float(math.floor(float(ob)*100)/100):.2f}"
        '''
        simplified_value = ob.replace(".", "")
        if len(simplified_value) >= 6:
            
        if "." in ob:
            if len(value) <= 3:
                if len(decimal_value) != 2:
                    amount_decimal_factor = len(decimal_value) - 2
                    if amount_decimal_factor > 0:
                        pass #remove
                    elif amount_decimal_factor < 0:
                        for i in range(abs(amount_decimal_factor)):
                            pass #add
                    
                    if adding_decimal_point > 0:
                        decimal_value = decimal_value[:2]
                    elif adding_decimal_point < 0:
                        for i in range(abs(adding_decimal_point)):
                            decimal_value += "0"
                    
            return 
        else:
            value = ob
            decimal_value = "00"

        '''

def bet_overflow_checker():
    global original_bet, bet_overflow, bet_indicating_colour
    if len(original_bet) >= 1:
        pass
    else:
        original_bet = "0"
    if original_bet[-1] == ".":
        temp_compare_value = original_bet + "0"
    else:
        temp_compare_value = original_bet
    compare_value = float(temp_compare_value)
    if compare_value <= savefile.GLOBAL_STATS["money"]:
        if bet_indicating_colour == setting.dirty_white: pass
        else:
            bet_overflow = False
            bet_indicating_colour = setting.dirty_white
    else:
        if bet_indicating_colour == setting.bright_red: pass
        else:
            bet_overflow = True
            bet_indicating_colour = setting.bright_red

def revolk_bet():
    global betting, simplified_bet, revolk_bet_leeway, outcome_bet, game_running
    betting = True
    revolk_bet_leeway = False
    simplified_bet = "___"
    outcome_bet = "___"
    game_running = False

    savefile.GLOBAL_STATS["money"] += float(original_bet)

def game_option_buttons_hover(gamemode):
    global game_button_colour1, game_button_colour2, game_button_colour3, game_button_colours
    mousePos_x, mousePos_y = pygame.mouse.get_pos()
    if 75 < mousePos_x < 375 and 0 < mousePos_y < 50:
        if game_button_colour1 == setting.table_hover_colour:
            pass
        else:
            game_button_colour1 = setting.table_hover_colour
            game_button_values[0] = True
    else:
        if gamemode == "uncrossable":
            game_button_colour1 = setting.table_accent_select
        else:
            game_button_colour1 = setting.table_accent_colour
        game_button_values[0] = False
            
    if 450 < mousePos_x < 750 and 0 < mousePos_y < 50:
        if game_button_colour2 == setting.table_hover_colour:
            pass
        else:
            game_button_colour2 = setting.table_hover_colour
            game_button_values[1] = True
    else:
        if gamemode == "crash":
            game_button_colour2 = setting.table_accent_select
        else:
            game_button_colour2 = setting.table_accent_colour
        game_button_values[1] = False

    if 825 < mousePos_x < 1125 and 0 < mousePos_y < 50:
        if game_button_colour3 == setting.table_hover_colour:
            pass
        else:
            game_button_colour3 = setting.table_hover_colour
            game_button_values[2] = True
    else:
        if gamemode == "tower":
            game_button_colour3 = setting.table_accent_select
        else:
            game_button_colour3 = setting.table_accent_colour
        game_button_values[2] = False

def game_option_buttons(surface):
    pygame.draw.rect(surface, game_button_colour1, (75, 0, 300, 50), 0, 0, 0, 0, 5, 5)
    pygame.draw.rect(surface, game_button_colour2, (450, 0, 300, 50), 0, 0, 0, 0, 5, 5)
    pygame.draw.rect(surface, game_button_colour3, (825, 0, 300, 50), 0, 0, 0, 0, 5, 5)

    text = setting.casino_font.render("Uncrossable", True, setting.white)
    text_rect = text.get_rect(center=(225, 25))
    surface.blit(text, text_rect)

    text = setting.casino_font.render("Crash", True, setting.white)
    text_rect = text.get_rect(center=(600, 25))
    surface.blit(text, text_rect)

    text = setting.casino_font.render("Tower", True, setting.white)
    text_rect = text.get_rect(center=(975, 25))
    surface.blit(text, text_rect)

    pygame.draw.rect(surface, setting.white, (75, -5, 300, 55), 3, 0, 0, 0, 5, 5)
    pygame.draw.rect(surface, setting.white, (450, -5, 300, 55), 3, 0, 0, 0, 5, 5)
    pygame.draw.rect(surface, setting.white, (825, -5, 300, 55), 3, 0, 0, 0, 5, 5)

def page_display_title(surface):

    rect_surface = pygame.Surface((1200, 700), pygame.SRCALPHA)
    rect_surface.set_alpha(75)
    pygame.draw.rect(rect_surface, (0, 0, 0), (10, 10, 1180, 680))
    surface.blit(rect_surface, (0, 0))

    text = setting.h1_casino_font.render("D3 - UCT", True, setting.gold_white)
    text_box = text.get_rect(center=(600, 250))
    surface.blit(text, text_box)

    text = setting.p1_casino_font.render("Uncrossable", True, setting.white)
    text_box = text.get_rect(center=(655, 305))
    surface.blit(text, text_box)

    text = setting.p1_casino_font.render("Crash", True, setting.white)
    text_box = text.get_rect(center=(768, 305))
    surface.blit(text, text_box)

    text = setting.p1_casino_font.render("Tower", True, setting.white)
    text_box = text.get_rect(center=(852, 305))
    surface.blit(text, text_box)

    text = setting.p2_casino_font.render("A  3 in 1 gambling game", True, setting.white)
    text_box = text.get_rect(center=(740, 329))
    surface.blit(text, text_box)

    text = setting.casino_font.render("By DuckyBoi_XD", True, setting.gold_white)
    text = pygame.transform.rotozoom(text, -5, 1.0)
    text_box = text.get_rect(center=(432, 330))
    surface.blit(text, text_box)

def page_display_stats(surface):
    stats_list_fix = ('money won', 'money spent', 'money profit')
    stats_list_fix_title = (savefile.UNCROSSABLE_STATS, savefile.CRASH_STATS, savefile.TOWER_STATS)

    for ia in stats_list_fix:
        for ib in stats_list_fix_title:
            ib[ia] = float(f"{ib[ia]:.2f}")


    stats_list = ('rounds', 'wins', 'loses', 'money won', 'money spent', 'money profit')
    stats_names = ("Rounds Played: ", "Rounds Won: ", "Rounds Lost: ", "Money Gained: ", "Money Spent: ", "Profit: ")

    display_text = (("Uncrossable Stats", savefile.UNCROSSABLE_STATS),
                    ("Crash Stats", savefile.CRASH_STATS),
                    ("Tower Stats", savefile.TOWER_STATS))

    display_pos = (((225, 450), (110, 480), (110, 500), (110, 520), (110, 540), (110, 560), (110, 580)),
                   ((600, 450), (530, 480), (530, 500), (530, 520), (530, 540), (530, 560), (530, 580)),
                   ((950, 450), (905, 480), (905, 500), (905, 520), (905, 540), (905, 560), (905, 580)))
                    
    for indexa, ia in enumerate(display_text):
        text = setting.casino_font.render(ia[0], True, setting.gold_white)
        text_box = text.get_rect(center=display_pos[indexa][0])
        surface.blit(text, text_box)

        for indexb, ib in enumerate(stats_list):
            if indexb >= 3:
                number = f"{(ia[1][ib]):,.2f}"
                text = setting.p1_casino_font.render(stats_names[indexb]+ " $" + number, True, setting.white)
            else:
                number = f"{ia[1][ib]}"
                text = setting.p1_casino_font.render(stats_names[indexb] + number, True, setting.white)
            text_box = text.get_rect(midleft=display_pos[indexa][indexb+1])
            surface.blit(text, text_box)   

def index_page_display(surface):
    page_display_title(surface)
    page_display_stats(surface)
    game_option_buttons(surface) 
