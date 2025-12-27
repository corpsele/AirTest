# -*- encoding=utf8 -*-
__author__ = "eport"

from airtest.core.api import *

auto_setup(__file__)

from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from airtest_selenium.proxy import WebChrome
driver = WebChrome()
driver.implicitly_wait(20)

driver.get("https://www.baidu.com")
