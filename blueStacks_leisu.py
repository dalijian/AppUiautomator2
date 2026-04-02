import uiautomator2 as u2
import xml.etree.ElementTree as ET
import subprocess
import time
# 1. 确认 BlueStacks 已开启 ADB 并连接
# 默认端口一般是 5555，如果不同请修改
subprocess.run(["adb", "connect", "127.0.0.1:5555"])

# 2. 连接 BlueStacks
d = u2.connect("127.0.0.1:5555")

# 3. 启动雷速体育（包名需确认）
# 用 adb shell pm list packages | grep leisu 来确认真实包名
package_name = "com.leisu.sports"
# 其中最常见的入口是 SplashActivity（启动时的闪屏页）
main_activity = ".ui.splash.SplashActivity"  # 需根据实际情况调整

d.app_start(package_name, main_activity)

# 4. 等待界面加载
d.sleep(30)

# 5. 打印当前界面所有控件属性
xml_str = d.dump_hierarchy()
root = ET.fromstring(xml_str)



# 第一步：点击小按钮（ll_pack）
if d(resourceId="com.leisu.sports:id/ll_pack").wait(timeout=10):
    d(resourceId="com.leisu.sports:id/ll_pack").click()
    print("已点击小按钮，进入菜单")
    time.sleep(2)  # 添加睡眠限制，防止多次调用
else:
    raise Exception("未找到小按钮")

# 第二步：点击“竞彩”按钮（tv_name）
# if d(resourceId="com.leisu.sports:id/tv_name").wait(timeout=10):
#     d(resourceId="com.leisu.sports:id/tv_name").click()
#     print("已选择竞彩")
#     time.sleep(2)  # 添加睡眠限制，防止多次调用
# else:
#     raise Exception("未找到竞彩按钮")



# 等待按钮出现
btn = d(resourceId="com.leisu.sports:id/tv_name")
if btn.wait(timeout=10):
    # 获取按钮的属性
    info = btn.info
    print(info)

    # 判断颜色属性（可能是 textColor 或 backgroundColor）
    # 注意：不同版本可能字段名不同，需要先打印 info 看具体值
    text_color = info.get("textColor")  # 例如返回 #FF0000 表示红色
    bg_color = info.get("backgroundColor")

    # 判断是否选中
    if text_color == "#FF0000" or bg_color == "#FF0000":
        print("竞彩已选中（红色），不再点击")
    else:
        print("竞彩未选中（白色），执行点击")
        btn.click()
        time.sleep(2)
else:
    raise Exception("未找到竞彩按钮")

# for node in root.iter("node"):
#     print("控件属性：")
#     print(f"  resource-id: {node.attrib.get('resource-id')}")
#     print(f"  text: {node.attrib.get('text')}")
#     print(f"  class: {node.attrib.get('class')}")
#     print(f"  content-desc: {node.attrib.get('content-desc')}")
#     print("-" * 40)
#
# # 6. 示例：尝试点击搜索框（需根据打印结果修改选择器）
# if d(className="android.widget.EditText").exists:
#     d(className="android.widget.EditText").click()
#     d.send_keys("英超", clear=True)
#     d.press("enter")
#     print("已在雷速体育搜索框输入 '英超'")
# else:
#     print("未找到搜索框，请根据打印的属性修改选择器")
