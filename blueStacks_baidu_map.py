import uiautomator2 as u2
import xml.etree.ElementTree as ET
import subprocess

# 1. 确认 BlueStacks 已开启 ADB 并连接
# 默认端口一般是 5555，如果不同请修改
subprocess.run(["adb", "connect", "127.0.0.1:5555"])

# 2. 连接 BlueStacks
d = u2.connect("127.0.0.1:5555")

# 启动百度地图
d.app_start("com.baidu.BaiduMap", "com.baidu.baidumaps.MapsActivity")

# 等待搜索框出现
if d(resourceId="com.baidu.BaiduMap:id/middle_container").wait(timeout=10):
    d(resourceId="com.baidu.BaiduMap:id/middle_container").click()
elif d(className="android.widget.EditText").wait(timeout=10):
    d(className="android.widget.EditText").click()
else:
    raise Exception("未找到搜索框，请用 weditor 确认属性")

# 输入搜索内容
d.send_keys("天安门", clear=True)
d.press("enter")

print("已在百度地图搜索框输入 '天安门'")

