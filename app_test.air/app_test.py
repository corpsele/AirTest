from airtest.core.api import *
from poco.drivers.ios import iosPoco
from poco.drivers.unity3d import UnityPoco
import time


# -*- encoding=utf8 -*-
__author__ = "eport"

from airtest.core.api import *

auto_setup(__file__)


# connect_device("ios:///127.0.0.1:8100")

# keyevent("home")


# 初始化iOS原生poco
poco = iosPoco()

try:
    print("main")
    
    window = poco("Window").child("Other")
#     window.swipe([0, -0.2])


    tabbar_home = poco("首页")
    tabbar_home.wait_for_appearance(10)
    print(f"tabbar_home exists = {tabbar_home.exists()}")
    
    tabbar_person = poco(name="个人", type="Button")
    tabbar_person.wait_for_appearance(10)
    print(f"tabbar_person exists = {tabbar_person.exists()}")
# poco("Window").child("Other").child("Other").child("Other").offspring("标签页栏").click([0.376, 0.9285714285714286])
    print(f"tabbar_person visible = {tabbar_person.attr('visible')}")
    if tabbar_person.exists:
#         tabbar_person.click('center')
        x,y = tabbar_person.get_position()
        window.focus([x, y]).click()

    
        
#     poco("政策查询").click()
        



except Exception as e:
    print(f"e = {e}")
finally:
    print("finally")