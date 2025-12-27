# -*- encoding=utf8 -*-
__author__ = "eport"

from airtest.core.api import *

auto_setup(__file__)

# #下滑

# poco("android.view.View").swipe([0.1, 0.9])

# #上滑

# poco("android.view.View").swipe([-0.1, -0.9])

# #左滑

# poco("android.view.View").swipe([-0.9, -0.1])

# #右滑

# poco("android.view.View").swipe([0.9,0.1])

APP_NAME = "钉钉"

def checkConfig():
    if poco(text=APP_NAME).exists():
        print("======找到true")
        return True
    else:
        print("======找到false")
        return False
    
def swipeToCheck():
    while checkConfig() == False:
#         poco("android.view.ViewGroup").swipe([0.8696, -0.03])
#         poco("android.view.ViewGroup").swipe([0.721, -0.0035])
#         keyevent("KEYCODE_HOME")
        poco("android.view.ViewGroup").swipe([0.471, -0.0053])
    poco(text=APP_NAME).click()
    
def swipeCheckStep():
    isCheckedHome = False
    while checkConfig() == False:
        if isCheckedHome == True:
            poco("android.view.ViewGroup").swipe([0.471, -0.0053])
        else:
            keyevent("KEYCODE_HOME")
            isCheckedHome = True
    poco(text=APP_NAME).click()        

def dingdingClick():
   sleep(1)
#    touch([550,2132])
   poco("android.widget.FrameLayout").child("android.widget.LinearLayout").offspring("com.alibaba.android.rimet:id/tab_app_container").offspring("com.alibaba.android.rimet:id/tab_container").child("com.alibaba.android.rimet:id/home_app_item")[2].click([0.5,0.5])
   sleep(1)
   touch([407,947])
   sleep(5)
   touch([556,1344])
   


from poco.drivers.android.uiautomation import AndroidUiautomationPoco
poco = AndroidUiautomationPoco(use_airtest_input=True, screenshot_each_action=False)
sleep(1)

keyevent("KEYCODE_POWER")
sleep(1)
keyevent("KEYCODE_MENU")
sleep(1)
poco("com.android.systemui:id/key5").click([0.5, 0.5])
poco("com.android.systemui:id/key5").click([0.5, 0.5])
poco("com.android.systemui:id/key5").click([0.5, 0.5])
poco("com.android.systemui:id/key5").click([0.5, 0.5])
poco("com.android.systemui:id/key5").click([0.5, 0.5])
poco("com.android.systemui:id/key5").click([0.5, 0.5])
sleep(1)

# swipeCheckStep()
start_app("com.alibaba.android.rimet")

sleep(1)

dingdingClick()

sleep(5)

print(f"关闭{APP_NAME}")

stop_app("com.alibaba.android.rimet")
sleep(1)
keyevent("KEYCODE_POWER")


