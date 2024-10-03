import cv2

#'最基本的模板匹配算法'
def match_template(img, template,threshold = 0.97 , display=False):
    """
    这是一个模板匹配算法的实现，可以用来查找图像中的特定区域。
    :param img: 图像
    :param template: 模板
    :param threshold: 阈值，默认为0.97
    :param display: 是否显示匹配图像
    :return: 模板在图像中的位置（列表形式）
    """
    result = cv2.matchTemplate(img,template,cv2.TM_CCOEFF_NORMED)
    minvalue,maxvalue,minloc,maxloc = cv2.minMaxLoc(result)
    # print("result:", result)
    # print("minValue:", minvalue)
    # print("maxValue:", maxvalue)
    # print("minLoc:", minloc)
    # print("maxLoc:", maxloc)
    # print("threshold:", threshold)
    # print(maxvalue > threshold)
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
        print("No match found")
        return None


if __name__ == '__main__':
    screenshot = cv2.imread('test/screenshot.png')
    templ = cv2.imread('test/into_the_game.png')
    print(match_template(screenshot, templ))
