import cv2
import time
import numpy as np
from screenshot import *

# 定义全局变量状态
status = "ok"  # 初始状态为ok

# warning: 后两个动态匹配算法已经和前面两个算法绑定 不要轻易修改！！！
# warning: 后两个动态匹配算法只测试了正确情况，未测试异常情况

#'用于计算目标中心坐标'
def calculate_center(position):
    """
    这是一个计算目标中心坐标的函数
    """
    center_x = (position[0][0] + position[1][0]) // 2
    center_y = (position[0][1] + position[1][1]) // 2
    return center_x, center_y

def generated_templates(*templates_name, template_folder='source/templates'):
    _templates = []
    for template_name in templates_name:
        img_path = os.path.join(template_folder, template_name)
        img = cv2.imread(img_path)
        if img is not None:
            _templates.append(img)
        else:
            if not os.path.exists(img_path):
                print(f"Warning: {img_path} not found. 请检查文件路径是否正确或文件是否存在。")
            else:
                print(f"Warning: {img_path} cannot be read. 检查文件完整性或格式。")
    return _templates

def match_template_single(img, template_name, template_folder="source/templates", threshold=0.8, display=False):
    template = f"{template_folder}/{template_name}"
    template = cv2.imread(template)
    if template is not None:
        result = cv2.matchTemplate(img, template, cv2.TM_CCOEFF_NORMED)
        minvalue, maxvalue, minloc, maxloc = cv2.minMaxLoc(result)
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
    else:
        print(f"Warning: 找不到 {template_name} 模板.")

def match_template_multi(img, _templates, threshold=0.8, display=False):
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
            return i, [point1, point2]
    print("找不到匹配的模板")
    return None

def match_template_single_dynamic(template_name, interval_time=0.2, run_time=30, threshold=0.8):
    global status  # 使用全局变量
    if status == "error":  # 检查状态
        print("跳过匹配，因为状态为error")
        return None
    start_time = time.time()
    while True:
        if time.time() - start_time > run_time:
            print("匹配超时")
            status = "error"  # 设置状态为error
            return None
        img = np.array(capture_screen())
        result = match_template_single(img, template_name, threshold=threshold)
        if result is not None:
            print(f"匹配成功，位置：{result}")
            return calculate_center(result)
        time.sleep(interval_time)

def match_template_multi_dynamic(_templates, interval_time=0.2, run_time=30, threshold=0.8):
    global status  # 使用全局变量
    if status == "error":  # 检查状态
        print("跳过匹配，因为状态为error")
        return None
    start_time = time.time()
    while True:
        if time.time() - start_time > run_time:
            print("匹配超时")
            status = "error"  # 设置状态为error
            return None
        img = np.array(capture_screen())
        result = match_template_multi(img, _templates, threshold=threshold)
        if result is not None:
            print(f"匹配成功，模板索引：{result[0]}，位置：{result[1]}")
            return result[0], calculate_center(result[1])
        time.sleep(interval_time)

if __name__ == '__main__':
    pass
    # 进行测试的代码可以放在这里
