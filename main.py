"""
这个是一个项目注释!
"""
import pyautogui as pg
from matche_template import*
from launcher import*
from init import*
from loguru import logger

pg.PAUSE = 1

def test1():
    logger.add("log.txt", rotation="10 MB", level="INFO")
    game_path = r"D:\Wuthering Waves\launcher.exe"
    logger.info("Start the game")
    launched_games(game_path)
    logger.info("Game launched")
    pg.click(match_template_single_dynamic("into_the_game.png"))
    logger.info("Clicked into the game")
    time.sleep(1)

    result = match_template_multi_dynamic(generated_templates( 'account-icon.png','login-button.png'), run_time=300)
    if result[0] == 1:
        pass
    else:
        pg.click(match_template_single_dynamic("account-icon.png"))
        logger.info("Clicked account icon")
        time.sleep(1)
        pg.click(match_template_single_dynamic("confirm_logout.png"))
        logger.info("Clicked confirm logout")
        time.sleep(1)
        pg.click(match_template_single_dynamic("login-icon.png"))
        logger.info("Clicked confirm")
        time.sleep(1)

    pg.click(match_template_single_dynamic("launched.png",run_time=300))
    logger.info("Clicked launched")
    time.sleep(1)
    pg.click(match_template_single_dynamic("193----8127.png",threshold=0.92))
    logger.info("Clicked 193----8127")
    time.sleep(1)
    pg.click(958,613)
    logger.info("Clicked login")
    time.sleep(1)
    pg.click(match_template_single_dynamic("click_connect.png"))
    logger.info("Clicked connect")
    time.sleep(1)
    match_template_multi_dynamic(generated_templates( 'receive_monthly_card.png','multiplayer_games.png'), run_time=300)
    time.sleep(20)
    result = match_template_multi_dynamic(generated_templates( 'receive_monthly_card.png','multiplayer_games.png'), run_time=30)
    if result[0] == 0:
        pg.click(match_template_single_dynamic("receive_monthly_card.png"))
        logger.info("Clicked receive monthly card")
        time.sleep(1)
        pg.click(match_template_single_dynamic("click_on_the_blank_area_to_close.png"))
        logger.info("Clicked on the blank area to close")
        time.sleep(1)
    time.sleep(2)
    pg.press("Escape")
    logger.info("Escape")
    time.sleep(1)
    pg.click(match_template_single_dynamic("pioneer_podcast.png"))
    logger.info("Clicked pioneer podcast")
    time.sleep(1)
    pg.click(match_template_single_dynamic("radio_mission.png"))
    logger.info("Clicked radio mission")
    time.sleep(1)
    pg.click(match_template_single_dynamic("receive.png",run_time=3))
    logger.info("Clicked receive")
    time.sleep(1)
    pg.click(match_template_single_dynamic("cancel.png",run_time=3)) #如果超出每周经验上限就取消领取
    time.sleep(1)
    pg.click(match_template_single_dynamic("pioneer_podcast(2.png"))
    logger.info("Clicked pioneer podcast(2)")
    time.sleep(1)
    pg.click(match_template_single_dynamic("receive.png",run_time=3))
    logger.info("Clicked receive")
    time.sleep(1)
    pg.click(match_template_single_dynamic("close.png"))
    logger.info("Clicked close")
    time.sleep(1)
    pg.click(match_template_single_dynamic("power.png"))
    logger.info("Clicked power")
    time.sleep(1)
    pg.click(match_template_single_dynamic("confirm.png"))
    logger.info("Clicked confirm")
    time.sleep(1)
    pg.click(match_template_single_dynamic("launched.png"))
    logger.info("Clicked launched")
    time.sleep(1)
    pg.click(match_template_single_dynamic("147----6260.png", threshold=0.92))
    logger.info("Clicked 147----6260")
    time.sleep(1)
    pg.click(958,613)
    logger.info("Clicked login")
    time.sleep(1)
    pg.click(match_template_single_dynamic("click_connect.png"))
    logger.info("Clicked connect")
    time.sleep(1)
    match_template_multi_dynamic(generated_templates( 'receive_monthly_card.png','multiplayer_games.png'), run_time=300)
    time.sleep(20)
    result = match_template_multi_dynamic(generated_templates( 'receive_monthly_card.png','multiplayer_games.png'), run_time=300)
    if result[0] == 0:
        pg.click(match_template_single_dynamic("receive_monthly_card.png"))
        logger.info("Clicked receive monthly card")
        time.sleep(1)
        pg.click(match_template_single_dynamic("click_on_the_blank_area_to_close.png"))
        logger.info("Clicked on the blank area to close")
        time.sleep(1)
    time.sleep(2)
    pg.press("Escape")
    logger.info("Escape")
    time.sleep(1)
    pg.click(match_template_single_dynamic("pioneer_podcast.png"))
    logger.info("Clicked pioneer podcast")
    time.sleep(1)
    pg.click(match_template_single_dynamic("radio_mission.png"))
    logger.info("Clicked radio mission")
    time.sleep(1)
    pg.click(match_template_single_dynamic("receive.png",run_time=3))
    logger.info("Clicked receive")
    time.sleep(1)
    pg.click(match_template_single_dynamic("cancel.png",run_time=3)) #如果超出每周经验上限就取消领取
    time.sleep(1)
    pg.click(match_template_single_dynamic("pioneer_podcast(2.png"))
    logger.info("Clicked pioneer podcast(2)")
    time.sleep(1)
    pg.click(match_template_single_dynamic("receive.png",run_time=3))
    logger.info("Clicked receive")
    time.sleep(1)
    pg.click(match_template_single_dynamic("close.png"))
    logger.info("Clicked close")
    time.sleep(1)
    pg.click(match_template_single_dynamic("power.png"))
    logger.info("Clicked power")
    time.sleep(1)
    pg.click(match_template_single_dynamic("confirm.png"))
    logger.info("Clicked confirm")
    time.sleep(10)
    pg.hotkey("alt","f4")
    logger.info("Alt+F4")
    print("Press Enter to exit...")
    time.sleep(10)

def test2():
    logger.add("log.txt", rotation="10 MB", level="INFO")
    game_path = r"D:\App\usefultools\March7thAssistant_v2.4.0_full\March7thAssistant_v2.4.0_full\March7th Launcher.exe"
    logger.info("Start the March7th assistant")
    launched_games(game_path)
    logger.info("Assistant launched")
    time.sleep(3)
    pg.moveTo(1920/2,1080/2)
    logger.info("Move to center")
    time.sleep(1)
    pg.click(match_template_single_dynamic("March7th.png"))
    logger.info("Clicked March7th")
    time.sleep(600)
    pg.hotkey("alt","f4")
    logger.info("Alt+F4")
    time.sleep(1)
    pg.hotkey("alt","f4")
    logger.info("Alt+F4")
    print("Press Enter to exit...")
    time.sleep(10)

    # launched_games(game_path)
    # logger.info("Assistant launched")
    # time.sleep(3)
    # pg.moveTo(1920/2,1080/2)
    # logger.info("Move to center")
    # time.sleep(1)
    # pg.click(match_template_single_dynamic("launch_game.png"))
    # logger.info("Clicked launch game")
    # time.sleep(20)
    #
    # time.sleep(1)
    # pg.hotkey("alt","f4")

def close_program():
    os.system('%s%s' % ("taskkill /F /IM ",'"KRInstallExternal.exe"'))
    os.system('%s%s' % ("taskkill /F /IM ",'"launcher.exe"'))
    os.system('%s%s' % ("taskkill /F /IM ",'"Wuthering Waves.exe"'))
    os.system('%s%s' % ("taskkill /F /IM ",'"Client-Win64-Shipping.exe"'))
    os.system('%s%s' % ("taskkill /F /IM ",'"March7th Launcher.exe"'))
    os.system('%s%s' % ("taskkill /F /IM ",'"StarRail.exe"'))
    # os.system('%s%s' % ("taskkill /F /IM ","March7th Assistant"))



if __name__ == '__main__':
    start_as_admin()
    screen_size()
    print("程序将在10秒后开始运行......")
    time.sleep(10)
    times = 0
    while times <  10:
        test1()  # 屎山
        test2()
        if status == "error":
            close_program()
        elif status == "ok":
            break
        times += 1
        print("第{}次运行".format(times))
        time.sleep(10)
    input("Press Enter to exit...")


    
