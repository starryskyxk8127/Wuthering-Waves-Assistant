import cv2
import time
import numpy as np
from interaction import*

#'用于计算目标中心坐标'
def calculate_center(position):
    """
    这是一个计算目标中心坐标的函数
    """
    center_x = (position[0][0] + position[1][0]) // 2
    center_y = (position[0][1] + position[1][1]) // 2
    return center_x, center_y

def generated_templates(*templates_name, template_folder='source/templates'):
    """
    这是一个生成模板列表的函数，可以整合多个模板图片，并返回模板列表。
    """
    _templates = []
    for template_name in templates_name:
        img_path = f"{template_folder}/{template_name}"
        img = cv2.imread(img_path)
        if img is not None:
            _templates.append(img)
        else:
            print(f"Warning: {img_path} not found.")
    return _templates

#'单模板单目标匹配算法' ！！！未测试
def match_template_single(img, template_name, template_folder = "source/templates",threshold = 0.9, display=False):
    """
    这是一个模板匹配算法的实现，可以用来查找图像中的特定区域。
    :param template_folder: 模板位置
    :param img: 图像
    :param template_name: 模板名称
    :param threshold: 阈值，默认为0.97
    :param display: 是否显示匹配图像
    :return: 模板在图像中的位置（列表形式）
    """
    template = f"{template_folder}/{template_name}"
    template = cv2.imread(template)
    result = cv2.matchTemplate(img,template,cv2.TM_CCOEFF_NORMED)
    minvalue,maxvalue,minloc,maxloc = cv2.minMaxLoc(result)
    if maxvalue > threshold:
        point1 = maxloc
        point2 = (point1[0] + template.shape[1], point1[1] + template.shape[0])
        if display:
            cv2.rectangle(img, point1, point2, (0, 0, 255), 2)
            cv2.imshow('img', img)
            cv2.waitKey(0)
            cv2.destroyAllWindows()
        return [point1, point2]
    else:
        print("找不到匹配的模板")
        return None

#'多模板单目标匹配算法'
def match_template_multi(img, _templates, threshold=0.9, display=False):
    """
    这是一个多目标模板匹配算法的实现，可以用来查找图像中的其中一个模板。
    匹配顺序按templates（列表形式）中模板的顺序。
    如其中有一个模板匹配成功则返回该模板在列表的索引和该模板在图像中的位置。
    """
    for i, templ in enumerate(_templates):
        result = cv2.matchTemplate(img, templ, cv2.TM_CCOEFF_NORMED)
        minvalue, maxvalue, minloc, maxloc = cv2.minMaxLoc(result)
        if maxvalue > threshold:
            point1 = maxloc
            point2 = (point1[0] + templ.shape[1], point1[1] + templ.shape[0])
            if display:
                cv2.rectangle(img, point1, point2, (0, 0, 255), 2)
                cv2.imshow('img', img)
                cv2.waitKey(0)
                cv2.destroyAllWindows()
            return i ,[point1, point2]

    print("找不到匹配的模板")
    return None

#'动态单模板单目标匹配算法' ！！！未测试
def match_template_single_dynamic(template_name, template_folder = "source/templates", interval_time = 0.2, run_time = 30, threshold=0.9):
    """
    这是一个动态模板匹配算法
    """
    template = f"{template_folder}/{template_name}"
    template = cv2.imread(template)
    start_time = time.time()
    while True:
        if time.time() - start_time > run_time:
            print("匹配超时")
            return None
        img = np.array(capture_screen())
        result = match_template_single(img, template, threshold=threshold)
        if result is not None:
            print(f"匹配成功，位置：{result}")
            return calculate_center(result)
        time.sleep(interval_time)
        print("匹配中...")

#'动态多模板单目标匹配算法'
def match_template_multi_dynamic(_templates, interval_time = 0.2, run_time = 30, threshold=0.9):
    """
    这是一个动态模板匹配算法
    """
    start_time = time.time()
    while True:
        if time.time() - start_time > run_time:
            print("匹配超时")
            return None
        img = np.array(capture_screen())
        print(type(_templates))
        result = match_template_multi(img, _templates, threshold=threshold)
        if result is not None:
            print(f"匹配成功，模板索引：{result[0]}，位置：{result[1]}")
            return result[0], calculate_center(result[1])
        time.sleep(interval_time)
        print("匹配中...")
        print("剩余时间：{}".format(run_time - (time.time() - start_time)))


if __name__ == '__main__':
    index, position = match_template_multi_dynamic(generated_templates('into_the_game.png', 'close.png'))
