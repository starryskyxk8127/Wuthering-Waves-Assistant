"""
这个是一个项目注释!
"""
import pyautogui as pg
from matche_template import*
from launcher import*
from init import*
from loguru import logger

def test1():
    # logger.add("log.txt", rotation="10 MB", level="INFO")
    # game_path = r"D:\Wuthering Waves\launcher.exe"
    # logger.info("Start the game")
    # launched_games(game_path)
    # logger.info("Game launched")
    # pg.click(match_template_single_dynamic("into_the_game.png"))
    # logger.info("Clicked into the game")
    # pg.click(match_template_single_dynamic("launched.png",run_time=300))
    # logger.info("Clicked launched")
    # pg.click(match_template_single_dynamic("193----8127.png",threshold=0.92))
    # logger.info("Clicked 193----8127")
    # time.sleep(1)
    # pg.click(958,613)
    # logger.info("Clicked login")
    # pg.click(match_template_single_dynamic("click_connect.png"))
    # logger.info("Clicked connect")
    # result = match_template_multi_dynamic(generated_templates( 'receive_monthly_card.png','multiplayer_games.png'), run_time=300)
    # if result[0] == 0:
    #     pg.click(match_template_single_dynamic("receive_monthly_card.png"))
    #     logger.info("Clicked receive monthly card")
    #     pg.click(match_template_single_dynamic("click_on_the_blank_area_to_close.png"))
    #     logger.info("Clicked on the blank area to close")
    # pg.press("Escape")
    # logger.info("Escape")
    # pg.click(match_template_single_dynamic("pioneer_podcast.png"))
    # logger.info("Clicked pioneer podcast")
    # pg.click(match_template_single_dynamic("radio_mission.png"))
    # logger.info("Clicked radio mission")
    # pg.click(match_template_single_dynamic("receive.png",run_time=3))
    # logger.info("Clicked receive")
    # pg.click(match_template_single_dynamic("pioneer_podcast(2.png"))
    # logger.info("Clicked pioneer podcast(2)")
    # pg.click(match_template_single_dynamic("receive.png",run_time=3))
    # logger.info("Clicked receive")
    # pg.click(match_template_single_dynamic("close.png"))
    # logger.info("Clicked close")
    # pg.click(match_template_single_dynamic("power.png"))
    # logger.info("Clicked power")
    # pg.click(match_template_single_dynamic("confirm.png"))
    # logger.info("Clicked confirm")
    # pg.click(match_template_single_dynamic("launched.png"))
    # logger.info("Clicked launched")
    # pg.click(match_template_single_dynamic("147----6260.png", threshold=0.92))
    # logger.info("Clicked 147----6260")
    # time.sleep(1)
    # pg.click(958,613)
    # logger.info("Clicked login")
    # pg.click(match_template_single_dynamic("click_connect.png"))
    # logger.info("Clicked connect")
    # result = match_template_multi_dynamic(generated_templates( 'receive_monthly_card.png','multiplayer_games.png'), run_time=300)
    # if result[0] == 0:
    pg.click(match_template_single_dynamic("receive_monthly_card.png",threshold=0.8))
    logger.info("Clicked receive monthly card")
    pg.click(match_template_single_dynamic("click_on_the_blank_area_to_close.png"))
    logger.info("Clicked on the blank area to close")
    pg.press("Escape")
    logger.info("Escape")
    pg.click(match_template_single_dynamic("pioneer_podcast.png"))
    logger.info("Clicked pioneer podcast")
    pg.click(match_template_single_dynamic("radio_mission.png"))
    logger.info("Clicked radio mission")
    pg.click(match_template_single_dynamic("receive.png",run_time=3))
    logger.info("Clicked receive")
    pg.click(match_template_single_dynamic("pioneer_podcast(2.png"))
    logger.info("Clicked pioneer podcast(2)")
    pg.click(match_template_single_dynamic("receive.png",run_time=3))
    logger.info("Clicked receive")
    pg.click(match_template_single_dynamic("close.png"))
    logger.info("Clicked close")
    pg.click(match_template_single_dynamic("power.png"))
    logger.info("Clicked power")
    pg.click(match_template_single_dynamic("confirm.png"))
    logger.info("Clicked confirm")
    pg.hotkey("alt","f4")
    logger.info("Alt+F4")
    input("Press Enter to exit...")



if __name__ == '__main__':
    start_as_admin()
    screen_size()
    game_path = r"D:\Wuthering Waves\launcher.exe"

    test1()
    
