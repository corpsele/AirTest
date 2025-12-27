from airtest.core.api import *
from poco.drivers.ios import iosPoco
from poco.drivers.unity3d import UnityPoco
import time


# -*- encoding=utf8 -*-
__author__ = "eport"

from airtest.core.api import *

auto_setup(__file__)

# connect_device("ios://197.1.1.101:8100")

a = 1
while a < 5 :

    # 初始化iOS原生poco
    poco = iosPoco()
    # poco = UnityPoco()
    level = 1

    try:
        
#         first_feed_btn = poco("我要反馈")
#         print(f"first_feed_btn {first_feed_btn.exists()} {first_feed_btn.get_position()}")
#         first_feed_btn.wait_for_appearance(timeout=50)
#         first_feed_btn.click()
        poco("我要反馈").click()

        
#         poco.focus([0.5, 0.9488916256157636]).click()
        poco("TextField").click()
    except Exception as e:
        finish_ok_button = poco("确定")
        if finish_ok_button.exists():
#         finish_ok_button.wait_for_appearance(timeout=50)
            finish_ok_button.click()       
            poco("我要反馈").click()
            poco("TextField").click()

#     poco("Window").child("Other").child("Other").child("Other").child("Other").child("Other").child("Other").child("Other").child("Other").child("Other").child("Other").child("WebView").child("WebView").child("WebView").child("Other").child("Other").offspring("掌上海关").child("Other")[16].swipe([-0.0083, -0.035])
#     sleep(2)
    poco("Window").child("Other").child("Other").child("Other").child("Other").child("Other").child("Other").child("Other").child("Other").child("Other").child("Other").child("WebView").child("WebView").child("WebView").child("Other").child("Other").offspring("掌上海关").child("Other")[16].swipe([-0.0083, -0.030])
    # poco("提 交").swipe([-0.0083, -0.037])
    # poco("功能使用").click()
    sleep(2)

    poco("Window").child("Other").child("Other").child("Other").child("Other").child("Other").child("Other").child("Other").child("Other").child("Other").child("Other").child("WebView").child("WebView").child("WebView").child("Other").child("Other").offspring("确认").click()

    # poco("确认").click()
    poco("Window").child("Other").child("Other").child("Other").child("Other").child("Other").child("Other").child("Other").child("Other").child("Other").child("Other").child("WebView").child("WebView").child("WebView").child("Other").child("Other").offspring("TextView").child("Other").child("请在此输入您遇到的系统操作问题或优化意见，最多不超过300个汉字，详细描述能帮助您更好、更快的解决问题！").click()
    # poco("完成").click()
    # poco(rect="{'y': 233, 'x': 26, 'width': 323, 'height': 25}").click()
    # poco("n").click()
    # poco("a").click()
    # poco("n").click()
    # poco("y").click()
    # poco("o").click()
    # poco("n").click()
    # poco("g").click()
    # sleep(2)
    # poco("选定").click()
    poco("TextView").click()
    # poco("TextView").set_text('太难用')
    text("太难用")
    sleep(2)
    poco("完成").click()
    sleep(2)

    poco("Image").click()
    sleep(2)
    poco.click([0.5, 0.8947044334975369])
    sleep(1)
    poco.click([0.5, 0.6311576354679803])
    sleep(2)

    # poco.click([0.6813333333333333, 0.5818965517241379])
    # poco.click([0.45466666666666666, 0.34544334975369456])
    # poco.click([0.6813333333333333, 0.6958128078817734])
    # arb_finish_btn = poco(name="完成", type="Button")
    # print(f"arb_finish_btn exists = {arb_finish_btn.exists()} type = {arb_finish_btn.attr('type')}")
    # arb_finish_btn.wait_for_appearance(timeout=10)
    # arb_finish_btn.click()

    # poco.click([0.5, 0.9482758620689655])
    poco("提 交").click()
    sleep(1)
    finish_ok_button = poco("确定")
    try:
        finish_ok_button.wait_for_appearance(timeout=50)
        sleep(1)
        finish_ok_button.click()
    except Exception as e:
        finish_fail_button = poco("确认")
        finish_fail_button.wait_for_appearance(timeout=50)
        sleep(1)
        finish_fail_button.click()
        sleep(1)
        poco("提 交").click()
        sleep(1)
        finish_ok_button = poco("确定")
        finish_ok_button.wait_for_appearance(timeout=50)
        sleep(1)
        finish_ok_button.click()

























# try:
#     feedType
#     feedType.click()
# except Exception as e:
#      print(f"等待元素可点击超时或失败: {e}")
# 点击Home键
# keyevent("HOME")
