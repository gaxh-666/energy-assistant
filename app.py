import streamlit as st

# ================== 数据库 ==================

# 1. 照明
factory_lighting_db = {
    "LED工矿灯_100W": {"before_w": 250, "after_w_low": 90, "after_w_high": 110, "desc": "替换250W金卤灯"},
    "LED工矿灯_150W": {"before_w": 400, "after_w_low": 135, "after_w_high": 165, "desc": "替换400W金卤灯"},
    "LED工矿灯_200W": {"before_w": 600, "after_w_low": 180, "after_w_high": 220, "desc": "替换600W金卤灯"},
    "LED日光灯_T8_18W": {"before_w": 40, "after_w_low": 16, "after_w_high": 20, "desc": "替换传统T8荧光灯(36W+镇流器)"},
    "LED平板灯_30W": {"before_w": 72, "after_w_low": 27, "after_w_high": 33, "desc": "替换2x36W格栅灯"},
    "LED防爆灯_30W": {"before_w": 80, "after_w_low": 27, "after_w_high": 33, "desc": "替换80W防爆灯"},
    "LED投光灯_50W": {"before_w": 150, "after_w_low": 45, "after_w_high": 55, "desc": "替换150W卤素灯"},
    "LED高天井灯_150W": {"before_w": 400, "after_w_low": 135, "after_w_high": 165, "desc": "替换400W金卤灯"},
    "LED路灯_60W": {"before_w": 150, "after_w_low": 54, "after_w_high": 66, "desc": "替换150W高压钠灯"},
    "LED太阳能路灯_30W": {"before_w": 0, "after_w_low": 0, "after_w_high": 0, "desc": "离网型，节省100%电费"},# 新增照明灯具（工厂常用）
    "LED工矿灯_30W": {"before_w": 80, "after_w_low": 27, "after_w_high": 33, "desc": "替换80W金卤灯"},
    "LED工矿灯_50W": {"before_w": 150, "after_w_low": 45, "after_w_high": 55, "desc": "替换150W金卤灯"},
    "LED工矿灯_300W": {"before_w": 1000, "after_w_low": 270, "after_w_high": 330, "desc": "替换1000W金卤灯"},
    "LED防爆灯_20W": {"before_w": 60, "after_w_low": 18, "after_w_high": 22, "desc": "替换60W防爆灯"},
    "LED防爆灯_40W": {"before_w": 120, "after_w_low": 36, "after_w_high": 44, "desc": "替换120W防爆灯"},
    "LED防爆灯_60W": {"before_w": 180, "after_w_low": 54, "after_w_high": 66, "desc": "替换180W防爆灯"},
    "LED路灯_90W": {"before_w": 250, "after_w_low": 81, "after_w_high": 99, "desc": "替换250W高压钠灯"},
    "LED路灯_120W": {"before_w": 400, "after_w_low": 108, "after_w_high": 132, "desc": "替换400W高压钠灯"},
    "LED投光灯_150W": {"before_w": 400, "after_w_low": 135, "after_w_high": 165, "desc": "替换400W金卤灯"},
    "LED投光灯_200W": {"before_w": 600, "after_w_low": 180, "after_w_high": 220, "desc": "替换600W金卤灯"},
    "LED日光灯_T8_10W": {"before_w": 28, "after_w_low": 9, "after_w_high": 11, "desc": "替换28W荧光灯"},
    "LED日光灯_T8_14W": {"before_w": 36, "after_w_low": 12, "after_w_high": 15, "desc": "替换36W荧光灯"},
    "LED高天井灯_100W": {"before_w": 250, "after_w_low": 90, "after_w_high": 110, "desc": "替换250W金卤灯"},
    "LED高天井灯_200W": {"before_w": 600, "after_w_low": 180, "after_w_high": 220, "desc": "替换600W金卤灯"},
    "LED高天井灯_400W": {"before_w": 1000, "after_w_low": 360, "after_w_high": 440, "desc": "替换1000W金卤灯"},
    "LED冷库灯_10W": {"before_w": 30, "after_w_low": 9, "after_w_high": 11, "desc": "替换30W冷库灯"},
    "LED冷库灯_30W": {"before_w": 90, "after_w_low": 27, "after_w_high": 33, "desc": "替换90W冷库灯"},
    "LED球场灯_200W": {"before_w": 600, "after_w_low": 180, "after_w_high": 220, "desc": "替换600W金卤灯"},
    "LED球场灯_400W": {"before_w": 1200, "after_w_low": 360, "after_w_high": 440, "desc": "替换1200W金卤灯"},
    "LED太阳能路灯_40W": {"before_w": 0, "after_w_low": 0, "after_w_high": 0, "desc": "离网型,节省100%电费"},
}

# 2. 空压机（工频+变频合并）
compressor_db = {
    # 阿特拉斯 工频
    "Atlas GA15+": {"power_kw": 15, "sp_before": 6.0, "sp_after_low": 4.7, "sp_after_high": 5.2, "desc": "工频螺杆 15kW"},
    "Atlas GA22+": {"power_kw": 22, "sp_before": 5.9, "sp_after_low": 4.6, "sp_after_high": 5.1, "desc": "工频螺杆 22kW"},
    "Atlas GA30+": {"power_kw": 30, "sp_before": 5.77, "sp_after_low": 4.5, "sp_after_high": 5.0, "desc": "工频螺杆 30kW"},
    "Atlas GA37+": {"power_kw": 37, "sp_before": 5.69, "sp_after_low": 4.4, "sp_after_high": 4.9, "desc": "工频螺杆 37kW"},
    "Atlas GA45+": {"power_kw": 45, "sp_before": 5.60, "sp_after_low": 4.3, "sp_after_high": 4.8, "desc": "工频螺杆 45kW"},
    "Atlas GA55+": {"power_kw": 55, "sp_before": 5.55, "sp_after_low": 4.2, "sp_after_high": 4.7, "desc": "工频螺杆 55kW"},
    "Atlas GA75+": {"power_kw": 75, "sp_before": 5.50, "sp_after_low": 4.1, "sp_after_high": 4.6, "desc": "工频螺杆 75kW"},
    # 阿特拉斯 变频
    "Atlas GA15VSD": {"power_kw": 15, "sp_before": 6.0, "sp_after_low": 4.2, "sp_after_high": 4.7, "desc": "变频螺杆 15kW"},
    "Atlas GA22VSD": {"power_kw": 22, "sp_before": 5.9, "sp_after_low": 4.1, "sp_after_high": 4.6, "desc": "变频螺杆 22kW"},
    "Atlas GA30VSD": {"power_kw": 30, "sp_before": 5.77, "sp_after_low": 4.0, "sp_after_high": 4.5, "desc": "变频螺杆 30kW"},
    "Atlas GA37VSD": {"power_kw": 37, "sp_before": 5.69, "sp_after_low": 3.9, "sp_after_high": 4.4, "desc": "变频螺杆 37kW"},
    "Atlas GA45VSD": {"power_kw": 45, "sp_before": 5.60, "sp_after_low": 3.8, "sp_after_high": 4.3, "desc": "变频螺杆 45kW"},
    # 英格索兰 工频
    "Ingersoll R15i": {"power_kw": 15, "sp_before": 6.1, "sp_after_low": 4.8, "sp_after_high": 5.3, "desc": "工频螺杆 15kW"},
    "Ingersoll R22i": {"power_kw": 22, "sp_before": 5.95, "sp_after_low": 4.6, "sp_after_high": 5.1, "desc": "工频螺杆 22kW"},
    "Ingersoll R37i": {"power_kw": 37, "sp_before": 5.70, "sp_after_low": 4.4, "sp_after_high": 4.9, "desc": "工频螺杆 37kW"},
    "Ingersoll R55i": {"power_kw": 55, "sp_before": 5.60, "sp_after_low": 4.2, "sp_after_high": 4.7, "desc": "工频螺杆 55kW"},
    # 英格索兰 变频
    "Ingersoll R15VSD": {"power_kw": 15, "sp_before": 6.1, "sp_after_low": 4.3, "sp_after_high": 4.8, "desc": "变频螺杆 15kW"},
    "Ingersoll R37VSD": {"power_kw": 37, "sp_before": 5.70, "sp_after_low": 4.0, "sp_after_high": 4.5, "desc": "变频螺杆 37kW"},
    # 复盛 工频
    "复盛 SA22": {"power_kw": 22, "sp_before": 5.95, "sp_after_low": 4.6, "sp_after_high": 5.1, "desc": "工频螺杆 22kW"},
    "复盛 SA30": {"power_kw": 30, "sp_before": 5.80, "sp_after_low": 4.6, "sp_after_high": 5.1, "desc": "工频螺杆 30kW"},
    "复盛 SA37": {"power_kw": 37, "sp_before": 5.70, "sp_after_low": 4.5, "sp_after_high": 5.0, "desc": "工频螺杆 37kW"},
    "复盛 SA45": {"power_kw": 45, "sp_before": 5.60, "sp_after_low": 4.4, "sp_after_high": 4.9, "desc": "工频螺杆 45kW"},
    # 复盛 变频
    "复盛 SA37VSD": {"power_kw": 37, "sp_before": 5.70, "sp_after_low": 4.0, "sp_after_high": 4.5, "desc": "变频螺杆 37kW"},
    "复盛 SA45VSD": {"power_kw": 45, "sp_before": 5.60, "sp_after_low": 3.9, "sp_after_high": 4.4, "desc": "变频螺杆 45kW"},
}

# 3. 电机
motor_db = {
    # IE1 旧标准（替换前）
    "IE1_1.1kW": {"power_kw": 1.1, "eff_before": 0.81, "eff_after_low": 0.86, "eff_after_high": 0.87, "desc": "IE1 旧电机 1.1kW"},
    "IE1_2.2kW": {"power_kw": 2.2, "eff_before": 0.83, "eff_after_low": 0.88, "eff_after_high": 0.89, "desc": "IE1 旧电机 2.2kW"},
    "IE1_4kW": {"power_kw": 4, "eff_before": 0.85, "eff_after_low": 0.89, "eff_after_high": 0.90, "desc": "IE1 旧电机 4kW"},
    "IE1_7.5kW": {"power_kw": 7.5, "eff_before": 0.87, "eff_after_low": 0.90, "eff_after_high": 0.91, "desc": "IE1 旧电机 7.5kW"},
    "IE1_11kW": {"power_kw": 11, "eff_before": 0.88, "eff_after_low": 0.91, "eff_after_high": 0.92, "desc": "IE1 旧电机 11kW"},
    "IE1_15kW": {"power_kw": 15, "eff_before": 0.89, "eff_after_low": 0.92, "eff_after_high": 0.93, "desc": "IE1 旧电机 15kW"},
    "IE1_18.5kW": {"power_kw": 18.5, "eff_before": 0.90, "eff_after_low": 0.92, "eff_after_high": 0.93, "desc": "IE1 旧电机 18.5kW"},
    "IE1_22kW": {"power_kw": 22, "eff_before": 0.90, "eff_after_low": 0.93, "eff_after_high": 0.94, "desc": "IE1 旧电机 22kW"},
    "IE1_30kW": {"power_kw": 30, "eff_before": 0.91, "eff_after_low": 0.93, "eff_after_high": 0.94, "desc": "IE1 旧电机 30kW"},
    "IE1_37kW": {"power_kw": 37, "eff_before": 0.91, "eff_after_low": 0.94, "eff_after_high": 0.95, "desc": "IE1 旧电机 37kW"},
    "IE1_45kW": {"power_kw": 45, "eff_before": 0.92, "eff_after_low": 0.94, "eff_after_high": 0.95, "desc": "IE1 旧电机 45kW"},
    "IE1_55kW": {"power_kw": 55, "eff_before": 0.92, "eff_after_low": 0.95, "eff_after_high": 0.96, "desc": "IE1 旧电机 55kW"},
    "IE1_75kW": {"power_kw": 75, "eff_before": 0.93, "eff_after_low": 0.95, "eff_after_high": 0.96, "desc": "IE1 旧电机 75kW"},
    "IE1_90kW": {"power_kw": 90, "eff_before": 0.93, "eff_after_low": 0.95, "eff_after_high": 0.96, "desc": "IE1 旧电机 90kW"},
    "IE1_110kW": {"power_kw": 110, "eff_before": 0.94, "eff_after_low": 0.96, "eff_after_high": 0.97, "desc": "IE1 旧电机 110kW"},
    # IE3 高效电机（替换目标）
    "IE3_1.1kW": {"power_kw": 1.1, "eff_before": 0.81, "eff_after_low": 0.86, "eff_after_high": 0.87, "desc": "IE3 高效电机 1.1kW"},
    "IE3_2.2kW": {"power_kw": 2.2, "eff_before": 0.83, "eff_after_low": 0.88, "eff_after_high": 0.89, "desc": "IE3 高效电机 2.2kW"},
    "IE3_4kW": {"power_kw": 4, "eff_before": 0.85, "eff_after_low": 0.90, "eff_after_high": 0.91, "desc": "IE3 高效电机 4kW"},
    "IE3_7.5kW": {"power_kw": 7.5, "eff_before": 0.87, "eff_after_low": 0.92, "eff_after_high": 0.93, "desc": "IE3 高效电机 7.5kW"},
    "IE3_11kW": {"power_kw": 11, "eff_before": 0.88, "eff_after_low": 0.93, "eff_after_high": 0.94, "desc": "IE3 高效电机 11kW"},
    "IE3_15kW": {"power_kw": 15, "eff_before": 0.89, "eff_after_low": 0.94, "eff_after_high": 0.95, "desc": "IE3 高效电机 15kW"},
    "IE3_18.5kW": {"power_kw": 18.5, "eff_before": 0.90, "eff_after_low": 0.94, "eff_after_high": 0.95, "desc": "IE3 高效电机 18.5kW"},
    "IE3_22kW": {"power_kw": 22, "eff_before": 0.90, "eff_after_low": 0.95, "eff_after_high": 0.96, "desc": "IE3 高效电机 22kW"},
    "IE3_30kW": {"power_kw": 30, "eff_before": 0.91, "eff_after_low": 0.95, "eff_after_high": 0.96, "desc": "IE3 高效电机 30kW"},
    "IE3_37kW": {"power_kw": 37, "eff_before": 0.91, "eff_after_low": 0.95, "eff_after_high": 0.96, "desc": "IE3 高效电机 37kW"},
    "IE3_45kW": {"power_kw": 45, "eff_before": 0.92, "eff_after_low": 0.96, "eff_after_high": 0.97, "desc": "IE3 高效电机 45kW"},
    "IE3_55kW": {"power_kw": 55, "eff_before": 0.92, "eff_after_low": 0.96, "eff_after_high": 0.97, "desc": "IE3 高效电机 55kW"},
    "IE3_75kW": {"power_kw": 75, "eff_before": 0.93, "eff_after_low": 0.96, "eff_after_high": 0.97, "desc": "IE3 高效电机 75kW"},
    "IE3_90kW": {"power_kw": 90, "eff_before": 0.93, "eff_after_low": 0.96, "eff_after_high": 0.97, "desc": "IE3 高效电机 90kW"},
    "IE3_110kW": {"power_kw": 110, "eff_before": 0.94, "eff_after_low": 0.97, "eff_after_high": 0.98, "desc": "IE3 高效电机 110kW"},
}

# 4. 变压器
transformer_db = {
    # 老旧高损耗型号（改造前常见）
    "S9_200kVA": {"loss_before_w": 600, "loss_after_w_low": 360, "loss_after_w_high": 420, "desc": "S9油变 200kVA（老旧）"},
    "S9_315kVA": {"loss_before_w": 900, "loss_after_w_low": 540, "loss_after_w_high": 630, "desc": "S9油变 315kVA（老旧）"},
    "S9_500kVA": {"loss_before_w": 1200, "loss_after_w_low": 720, "loss_after_w_high": 840, "desc": "S9油变 500kVA（老旧）"},
    "S9_630kVA": {"loss_before_w": 1500, "loss_after_w_low": 900, "loss_after_w_high": 1050, "desc": "S9油变 630kVA（老旧）"},
    "S9_800kVA": {"loss_before_w": 1800, "loss_after_w_low": 1080, "loss_after_w_high": 1260, "desc": "S9油变 800kVA（老旧）"},
    "S9_1000kVA": {"loss_before_w": 2200, "loss_after_w_low": 1320, "loss_after_w_high": 1540, "desc": "S9油变 1000kVA（老旧）"},
    "S9_1250kVA": {"loss_before_w": 2600, "loss_after_w_low": 1560, "loss_after_w_high": 1820, "desc": "S9油变 1250kVA（老旧）"},
    "S11_500kVA": {"loss_before_w": 1000, "loss_after_w_low": 600, "loss_after_w_high": 700, "desc": "S11油变 500kVA（一般）"},
    "S11_800kVA": {"loss_before_w": 1400, "loss_after_w_low": 840, "loss_after_w_high": 980, "desc": "S11油变 800kVA（一般）"},
    # 高效节能型号（改造后常用）
    "非晶合金_SBH15_200kVA": {"loss_before_w": 600, "loss_after_w_low": 120, "loss_after_w_high": 150, "desc": "非晶合金干变 200kVA"},
    "非晶合金_SBH15_315kVA": {"loss_before_w": 900, "loss_after_w_low": 180, "loss_after_w_high": 220, "desc": "非晶合金干变 315kVA"},
    "非晶合金_SBH15_500kVA": {"loss_before_w": 1200, "loss_after_w_low": 240, "loss_after_w_high": 300, "desc": "非晶合金干变 500kVA"},
    "非晶合金_SBH15_800kVA": {"loss_before_w": 1800, "loss_after_w_low": 360, "loss_after_w_high": 450, "desc": "非晶合金干变 800kVA"},
    "非晶合金_SBH15_1000kVA": {"loss_before_w": 2200, "loss_after_w_low": 440, "loss_after_w_high": 550, "desc": "非晶合金干变 1000kVA"},
    "SCB13_500kVA": {"loss_before_w": 1200, "loss_after_w_low": 600, "loss_after_w_high": 720, "desc": "SCB13干变 500kVA（一级能效）"},
    "SCB13_800kVA": {"loss_before_w": 1800, "loss_after_w_low": 900, "loss_after_w_high": 1080, "desc": "SCB13干变 800kVA"},
    "SCB13_1000kVA": {"loss_before_w": 2200, "loss_after_w_low": 1100, "loss_after_w_high": 1320, "desc": "SCB13干变 1000kVA"},
    "SCB14_500kVA": {"loss_before_w": 1200, "loss_after_w_low": 540, "loss_after_w_high": 660, "desc": "SCB14干变 500kVA（超一级）"},
    "SCB14_800kVA": {"loss_before_w": 1800, "loss_after_w_low": 810, "loss_after_w_high": 990, "desc": "SCB14干变 800kVA"},
    "SCB14_1000kVA": {"loss_before_w": 2200, "loss_after_w_low": 990, "loss_after_w_high": 1210, "desc": "SCB14干变 1000kVA"},
}

# 5. 冷水机组（磁悬浮）
chiller_magnetic_db = {
    # 原有 2 个（保留）
    "海尔_磁悬浮_300RT": {"cooling_capacity_kw": 1055, "cop_before": 4.5, "cop_after_low": 6.0, "cop_after_high": 6.5, "desc": "磁悬浮离心机 300RT"},
    "格力_磁悬浮_500RT": {"cooling_capacity_kw": 1758, "cop_before": 4.5, "cop_after_low": 6.0, "cop_after_high": 6.5, "desc": "磁悬浮离心机 500RT"},
    # 新增 12 个
    "海尔_磁悬浮_150RT": {"cooling_capacity_kw": 527, "cop_before": 4.5, "cop_after_low": 6.0, "cop_after_high": 6.5, "desc": "磁悬浮离心机 150RT"},
    "海尔_磁悬浮_400RT": {"cooling_capacity_kw": 1406, "cop_before": 4.5, "cop_after_low": 6.0, "cop_after_high": 6.5, "desc": "磁悬浮离心机 400RT"},
    "海尔_磁悬浮_600RT": {"cooling_capacity_kw": 2110, "cop_before": 4.5, "cop_after_low": 6.0, "cop_after_high": 6.5, "desc": "磁悬浮离心机 600RT"},
    "格力_磁悬浮_200RT": {"cooling_capacity_kw": 703, "cop_before": 4.5, "cop_after_low": 6.0, "cop_after_high": 6.5, "desc": "磁悬浮离心机 200RT"},
    "格力_磁悬浮_800RT": {"cooling_capacity_kw": 2813, "cop_before": 4.5, "cop_after_low": 6.0, "cop_after_high": 6.5, "desc": "磁悬浮离心机 800RT"},
    "美的_磁悬浮_200RT": {"cooling_capacity_kw": 703, "cop_before": 4.5, "cop_after_low": 6.0, "cop_after_high": 6.5, "desc": "磁悬浮离心机 200RT"},
    "美的_磁悬浮_300RT": {"cooling_capacity_kw": 1055, "cop_before": 4.5, "cop_after_low": 6.0, "cop_after_high": 6.5, "desc": "磁悬浮离心机 300RT"},
    "美的_磁悬浮_500RT": {"cooling_capacity_kw": 1758, "cop_before": 4.5, "cop_after_low": 6.0, "cop_after_high": 6.5, "desc": "磁悬浮离心机 500RT"},
    "麦克维尔_磁悬浮_300RT": {"cooling_capacity_kw": 1055, "cop_before": 4.5, "cop_after_low": 6.0, "cop_after_high": 6.5, "desc": "磁悬浮离心机 300RT"},
    "麦克维尔_磁悬浮_600RT": {"cooling_capacity_kw": 2110, "cop_before": 4.5, "cop_after_low": 6.0, "cop_after_high": 6.5, "desc": "磁悬浮离心机 600RT"},
    "顿汉布什_磁悬浮_400RT": {"cooling_capacity_kw": 1406, "cop_before": 4.5, "cop_after_low": 6.0, "cop_after_high": 6.5, "desc": "磁悬浮离心机 400RT"},
    "约克_磁悬浮_500RT": {"cooling_capacity_kw": 1758, "cop_before": 4.5, "cop_after_low": 6.0, "cop_after_high": 6.5, "desc": "磁悬浮离心机 500RT"},
    "开利_磁悬浮_700RT": {"cooling_capacity_kw": 2461, "cop_before": 4.5, "cop_after_low": 6.0, "cop_after_high": 6.5, "desc": "磁悬浮离心机 700RT"},
    "特灵_磁悬浮_300RT": {"cooling_capacity_kw": 1055, "cop_before": 4.5, "cop_after_low": 6.0, "cop_after_high": 6.5, "desc": "磁悬浮离心机 300RT"},
    "特灵_磁悬浮_1000RT": {"cooling_capacity_kw": 3516, "cop_before": 4.5, "cop_after_low": 6.0, "cop_after_high": 6.5, "desc": "磁悬浮离心机 1000RT"},
}

# 6. 变频多联机
vrf_db = {
    # 原有 2 个（保留）
    "大金_VRV_8HP": {"cooling_kw": 22.4, "eer_before": 3.2, "eer_after_low": 4.0, "eer_after_high": 4.5, "desc": "变频多联机 8匹"},
    "美的_MDV_10HP": {"cooling_kw": 28.0, "eer_before": 3.2, "eer_after_low": 4.0, "eer_after_high": 4.5, "desc": "变频多联机 10匹"},
    # 新增 15 个
    "大金_VRV_6HP": {"cooling_kw": 15.5, "eer_before": 3.2, "eer_after_low": 4.0, "eer_after_high": 4.5, "desc": "变频多联机 6匹"},
    "大金_VRV_10HP": {"cooling_kw": 28.0, "eer_before": 3.2, "eer_after_low": 4.0, "eer_after_high": 4.5, "desc": "变频多联机 10匹"},
    "大金_VRV_12HP": {"cooling_kw": 33.5, "eer_before": 3.2, "eer_after_low": 4.0, "eer_after_high": 4.5, "desc": "变频多联机 12匹"},
    "大金_VRV_14HP": {"cooling_kw": 40.0, "eer_before": 3.2, "eer_after_low": 4.0, "eer_after_high": 4.5, "desc": "变频多联机 14匹"},
    "大金_VRV_16HP": {"cooling_kw": 45.0, "eer_before": 3.2, "eer_after_low": 4.0, "eer_after_high": 4.5, "desc": "变频多联机 16匹"},
    "美的_MDV_8HP": {"cooling_kw": 22.4, "eer_before": 3.2, "eer_after_low": 4.0, "eer_after_high": 4.5, "desc": "变频多联机 8匹"},
    "美的_MDV_12HP": {"cooling_kw": 33.5, "eer_before": 3.2, "eer_after_low": 4.0, "eer_after_high": 4.5, "desc": "变频多联机 12匹"},
    "美的_MDV_14HP": {"cooling_kw": 40.0, "eer_before": 3.2, "eer_after_low": 4.0, "eer_after_high": 4.5, "desc": "变频多联机 14匹"},
    "格力_GMV_8HP": {"cooling_kw": 22.4, "eer_before": 3.2, "eer_after_low": 4.0, "eer_after_high": 4.5, "desc": "变频多联机 8匹"},
    "格力_GMV_10HP": {"cooling_kw": 28.0, "eer_before": 3.2, "eer_after_low": 4.0, "eer_after_high": 4.5, "desc": "变频多联机 10匹"},
    "格力_GMV_12HP": {"cooling_kw": 33.5, "eer_before": 3.2, "eer_after_low": 4.0, "eer_after_high": 4.5, "desc": "变频多联机 12匹"},
    "海尔_MRV_8HP": {"cooling_kw": 22.4, "eer_before": 3.2, "eer_after_low": 4.0, "eer_after_high": 4.5, "desc": "变频多联机 8匹"},
    "海尔_MRV_10HP": {"cooling_kw": 28.0, "eer_before": 3.2, "eer_after_low": 4.0, "eer_after_high": 4.5, "desc": "变频多联机 10匹"},
    "海尔_MRV_12HP": {"cooling_kw": 33.5, "eer_before": 3.2, "eer_after_low": 4.0, "eer_after_high": 4.5, "desc": "变频多联机 12匹"},
    "海信_Hi-VRF_10HP": {"cooling_kw": 28.0, "eer_before": 3.2, "eer_after_low": 4.0, "eer_after_high": 4.5, "desc": "变频多联机 10匹"},
    "海信_Hi-VRF_12HP": {"cooling_kw": 33.5, "eer_before": 3.2, "eer_after_low": 4.0, "eer_after_high": 4.5, "desc": "变频多联机 12匹"},
    "三菱电机_CityMulti_8HP": {"cooling_kw": 22.4, "eer_before": 3.2, "eer_after_low": 4.0, "eer_after_high": 4.5, "desc": "变频多联机 8匹"},
    "三菱电机_CityMulti_10HP": {"cooling_kw": 28.0, "eer_before": 3.2, "eer_after_low": 4.0, "eer_after_high": 4.5, "desc": "变频多联机 10匹"},
    "日立_SetFree_8HP": {"cooling_kw": 22.4, "eer_before": 3.2, "eer_after_low": 4.0, "eer_after_high": 4.5, "desc": "变频多联机 8匹"},
    "日立_SetFree_10HP": {"cooling_kw": 28.0, "eer_before": 3.2, "eer_after_low": 4.0, "eer_after_high": 4.5, "desc": "变频多联机 10匹"},
    "日立_SetFree_12HP": {"cooling_kw": 33.5, "eer_before": 3.2, "eer_after_low": 4.0, "eer_after_high": 4.5, "desc": "变频多联机 12匹"},
}

# 7. 水泵
pump_db = {
    "威乐_变频_15kW": {"power_kw": 15, "eff_before": 0.75, "eff_after_low": 0.85, "eff_after_high": 0.90, "desc": "变频水泵"},
    "格兰富_变频_30kW": {"power_kw": 30, "eff_before": 0.78, "eff_after_low": 0.87, "eff_after_high": 0.92, "desc": "变频水泵"},
}

# ================== 计算函数 ==================

def calc_lighting(model_key, quantity, hours, days, price):
    data = factory_lighting_db[model_key]
    before_kwh = (data["before_w"] * quantity / 1000) * hours * days
    before_cost = before_kwh * price
    after_kwh_low = (data["after_w_low"] * quantity / 1000) * hours * days
    after_kwh_high = (data["after_w_high"] * quantity / 1000) * hours * days
    save_low = before_cost - after_kwh_high * price
    save_high = before_cost - after_kwh_low * price
    return before_cost, save_low, save_high

def calc_compressor(model_key, hours, days, price):
    data = compressor_db[model_key]
    power = data["power_kw"]
    before_cost = power * hours * days * price
    low_rate = 1 - data["sp_after_high"] / data["sp_before"]
    high_rate = 1 - data["sp_after_low"] / data["sp_before"]
    save_low = before_cost * low_rate
    save_high = before_cost * high_rate
    return before_cost, save_low, save_high

def calc_motor(model_key, hours, days, price):
    data = motor_db[model_key]
    power = data["power_kw"]
    before_cost = (power / data["eff_before"]) * hours * days * price
    after_cost_low = (power / data["eff_after_high"]) * hours * days * price
    after_cost_high = (power / data["eff_after_low"]) * hours * days * price
    save_low = before_cost - after_cost_high
    save_high = before_cost - after_cost_low
    return before_cost, save_low, save_high

def calc_transformer(model_key, price):
    data = transformer_db[model_key]
    before_cost = data["loss_before_w"] * 8760 / 1000 * price
    after_cost_low = data["loss_after_w_low"] * 8760 / 1000 * price
    after_cost_high = data["loss_after_w_high"] * 8760 / 1000 * price
    save_low = before_cost - after_cost_high
    save_high = before_cost - after_cost_low
    return before_cost, save_low, save_high

def calc_chiller(model_key, hours, days, price):
    data = chiller_db[model_key]
    cap = data["cooling_capacity_kw"]
    before_kwh = (cap / data["cop_before"]) * hours * days
    before_cost = before_kwh * price
    after_kwh_low = (cap / data["cop_after_high"]) * hours * days
    after_kwh_high = (cap / data["cop_after_low"]) * hours * days
    save_low = before_cost - after_kwh_high * price
    save_high = before_cost - after_kwh_low * price
    return before_cost, save_low, save_high

def calc_vrf(model_key, hours, days, price):
    data = vrf_db[model_key]
    cap = data["cooling_kw"]
    before_kwh = (cap / data["eer_before"]) * hours * days
    before_cost = before_kwh * price
    after_kwh_low = (cap / data["eer_after_high"]) * hours * days
    after_kwh_high = (cap / data["eer_after_low"]) * hours * days
    save_low = before_cost - after_kwh_high * price
    save_high = before_cost - after_kwh_low * price
    return before_cost, save_low, save_high

def calc_pump(model_key, hours, days, price):
    data = pump_db[model_key]
    power = data["power_kw"]
    before_cost = (power / data["eff_before"]) * hours * days * price
    after_cost_low = (power / data["eff_after_high"]) * hours * days * price
    after_cost_high = (power / data["eff_after_low"]) * hours * days * price
    save_low = before_cost - after_cost_high
    save_high = before_cost - after_cost_low
    return before_cost, save_low, save_high

# ================== UI ==================

st.set_page_config(layout="wide")
st.title("⚙️ 工业节能估算助手")
st.caption("支持照明、空压机、电机、变压器、冷水机组、多联机、水泵")

# 设备类型选择
device_type = st.sidebar.selectbox(
    "设备类型",
    ["照明灯具", "空压机", "电机", "变压器", "冷水机组", "变频多联机", "水泵"]
)

# 根据设备类型显示不同的输入控件
if device_type == "照明灯具":
    st.sidebar.subheader("输入方式")
    input_mode = st.sidebar.radio("选择", ["从列表选择灯具", "手动输入参数"])
    
    if input_mode == "从列表选择灯具":
        model_key = st.sidebar.selectbox("灯具型号", list(factory_lighting_db.keys()), format_func=lambda x: factory_lighting_db[x]["desc"])
        # 获取数据库中的参数
        before_w = factory_lighting_db[model_key]["before_w"]
        after_w_low = factory_lighting_db[model_key]["after_w_low"]
        after_w_high = factory_lighting_db[model_key]["after_w_high"]
        st.sidebar.caption(f"改造前功率: {before_w} W → 改造后: {after_w_low}~{after_w_high} W")
    else:
        st.sidebar.subheader("手动输入参数")
        before_w = st.sidebar.number_input("改造前灯具功率 (W)", min_value=0.0, value=250.0, step=10.0)
        after_w_low = st.sidebar.number_input("改造后LED功率下限 (W)", min_value=0.0, value=90.0, step=5.0)
        after_w_high = st.sidebar.number_input("改造后LED功率上限 (W)", min_value=0.0, value=110.0, step=5.0)
        model_key = "自定义"
    
    quantity = st.sidebar.number_input("灯具数量 (个)", min_value=1, value=100)
    hours = st.sidebar.number_input("每天照明小时数", min_value=0.0, value=10.0)
    days = st.sidebar.number_input("年照明天数", min_value=1, value=300)
    price = st.sidebar.number_input("电价 (元/kWh)", min_value=0.0, value=0.8, format="%.2f")
    
    if st.sidebar.button("开始估算"):
        # 计算
        before_kwh = (before_w * quantity / 1000) * hours * days
        before_cost = before_kwh * price
        after_kwh_low = (after_w_low * quantity / 1000) * hours * days
        after_kwh_high = (after_w_high * quantity / 1000) * hours * days
        save_low = before_cost - after_kwh_high * price
        save_high = before_cost - after_kwh_low * price
        
        st.metric("改造前年电费", f"{before_cost:,.0f} 元")
        st.metric("预计年节省", f"{save_low:,.0f} ~ {save_high:,.0f} 元")
        if input_mode == "手动输入参数":
            st.info("提示：您使用了手动输入模式，请确保参数准确。")

elif device_type == "空压机":
    st.sidebar.subheader("输入方式")
    input_mode = st.sidebar.radio("选择", ["从列表选择型号", "手动输入参数"])
    
    if input_mode == "从列表选择型号":
        model_key = st.sidebar.selectbox("型号", list(compressor_db.keys()), format_func=lambda x: compressor_db[x]["desc"])
        # 从数据库获取参数（用于显示，但计算时仍然使用数据库值）
        power = compressor_db[model_key]["power_kw"]
        sp_before = compressor_db[model_key]["sp_before"]
        sp_after_low = compressor_db[model_key]["sp_after_low"]
        sp_after_high = compressor_db[model_key]["sp_after_high"]
        st.sidebar.caption(f"功率: {power} kW | 比功率: {sp_before} → {sp_after_low}~{sp_after_high}")
    else:
        st.sidebar.subheader("手动输入参数")
        power = st.sidebar.number_input("电机功率 (kW)", min_value=0.0, value=30.0, step=1.0)
        sp_before = st.sidebar.number_input("改造前比功率 (kW/(m³/min))", min_value=0.0, value=5.77, step=0.1)
        sp_after_low = st.sidebar.number_input("改造后比功率下限", min_value=0.0, value=4.5, step=0.1)
        sp_after_high = st.sidebar.number_input("改造后比功率上限", min_value=0.0, value=5.0, step=0.1)
        model_key = "自定义"
    
    hours = st.sidebar.number_input("每天运行小时数", min_value=0.0, value=10.0)
    days = st.sidebar.number_input("年运行天数", min_value=1, value=300)
    price = st.sidebar.number_input("电价 (元/kWh)", min_value=0.0, value=0.8, format="%.2f")
    
    if st.sidebar.button("开始估算"):
        before_cost = power * hours * days * price
        low_rate = 1 - sp_after_high / sp_before
        high_rate = 1 - sp_after_low / sp_before
        save_low = before_cost * low_rate
        save_high = before_cost * high_rate
        st.metric("改造前年电费", f"{before_cost:,.0f} 元")
        st.metric("预计年节省", f"{save_low:,.0f} ~ {save_high:,.0f} 元")
        if input_mode == "手动输入参数":
            st.info("提示：您使用了手动输入模式，请确保参数准确。")

elif device_type == "电机":
    st.sidebar.subheader("输入方式")
    input_mode = st.sidebar.radio("选择", ["从列表选择电机", "手动输入参数"])
    
    if input_mode == "从列表选择电机":
        model_key = st.sidebar.selectbox("电机型号", list(motor_db.keys()), format_func=lambda x: motor_db[x]["desc"])
        power = motor_db[model_key]["power_kw"]
        eff_before = motor_db[model_key]["eff_before"]
        eff_after_low = motor_db[model_key]["eff_after_low"]
        eff_after_high = motor_db[model_key]["eff_after_high"]
        st.sidebar.caption(f"功率: {power} kW | 效率: {eff_before:.2f} → {eff_after_low:.2f}~{eff_after_high:.2f}")
    else:
        st.sidebar.subheader("手动输入参数")
        power = st.sidebar.number_input("电机功率 (kW)", min_value=0.0, value=11.0, step=1.0)
        eff_before = st.sidebar.number_input("改造前效率 (小数)", min_value=0.0, max_value=1.0, value=0.87, step=0.01)
        eff_after_low = st.sidebar.number_input("改造后效率下限 (小数)", min_value=0.0, max_value=1.0, value=0.90, step=0.01)
        eff_after_high = st.sidebar.number_input("改造后效率上限 (小数)", min_value=0.0, max_value=1.0, value=0.91, step=0.01)
        model_key = "自定义"
    
    hours = st.sidebar.number_input("每天运行小时数", min_value=0.0, value=10.0)
    days = st.sidebar.number_input("年运行天数", min_value=1, value=300)
    price = st.sidebar.number_input("电价 (元/kWh)", min_value=0.0, value=0.8, format="%.2f")
    
    if st.sidebar.button("开始估算"):
        before_kwh = (power / eff_before) * hours * days
        before_cost = before_kwh * price
        after_kwh_low = (power / eff_after_high) * hours * days
        after_kwh_high = (power / eff_after_low) * hours * days
        save_low = before_cost - after_kwh_high * price
        save_high = before_cost - after_kwh_low * price
        
        st.metric("改造前年电费", f"{before_cost:,.0f} 元")
        st.metric("预计年节省", f"{save_low:,.0f} ~ {save_high:,.0f} 元")
        if input_mode == "手动输入参数":
            st.info("提示：您使用了手动输入模式，请确保参数准确。")

elif device_type == "变压器":
    st.sidebar.subheader("输入方式")
    input_mode = st.sidebar.radio("选择", ["从列表选择变压器", "手动输入参数"])
    
    if input_mode == "从列表选择变压器":
        model_key = st.sidebar.selectbox("变压器型号", list(transformer_db.keys()), format_func=lambda x: transformer_db[x]["desc"])
        loss_before = transformer_db[model_key]["loss_before_w"]
        loss_after_low = transformer_db[model_key]["loss_after_w_low"]
        loss_after_high = transformer_db[model_key]["loss_after_w_high"]
        st.sidebar.caption(f"空载损耗: {loss_before} W → {loss_after_low}~{loss_after_high} W")
    else:
        st.sidebar.subheader("手动输入参数")
        loss_before = st.sidebar.number_input("改造前空载损耗 (W)", min_value=0.0, value=1800.0, step=100.0)
        loss_after_low = st.sidebar.number_input("改造后空载损耗下限 (W)", min_value=0.0, value=900.0, step=50.0)
        loss_after_high = st.sidebar.number_input("改造后空载损耗上限 (W)", min_value=0.0, value=1100.0, step=50.0)
        model_key = "自定义"
    
    price = st.sidebar.number_input("电价 (元/kWh)", min_value=0.0, value=0.8, format="%.2f")
    
    if st.sidebar.button("开始估算"):
        before_cost = loss_before * 8760 / 1000 * price
        after_cost_low = loss_after_low * 8760 / 1000 * price
        after_cost_high = loss_after_high * 8760 / 1000 * price
        save_low = before_cost - after_cost_high
        save_high = before_cost - after_cost_low
        
        st.metric("改造前年空载损耗电费", f"{before_cost:,.0f} 元")
        st.metric("预计年节省", f"{save_low:,.0f} ~ {save_high:,.0f} 元")
        if input_mode == "手动输入参数":
            st.info("提示：您使用了手动输入模式，请确保参数准确。")

elif device_type == "冷水机组":
    st.sidebar.subheader("输入方式")
    input_mode = st.sidebar.radio("选择", ["从列表选择冷水机组", "手动输入参数"])
    
    if input_mode == "从列表选择冷水机组":
        model_key = st.sidebar.selectbox("型号", list(chiller_magnetic_db.keys()), format_func=lambda x: chiller_magnetic_db[x]["desc"])
        cooling_cap = chiller_magnetic_db[model_key]["cooling_capacity_kw"]
        cop_before = chiller_magnetic_db[model_key]["cop_before"]
        cop_after_low = chiller_magnetic_db[model_key]["cop_after_low"]
        cop_after_high = chiller_magnetic_db[model_key]["cop_after_high"]
        st.sidebar.caption(f"制冷量: {cooling_cap} kW | COP: {cop_before} → {cop_after_low}~{cop_after_high}")
    else:
        st.sidebar.subheader("手动输入参数")
        cooling_cap = st.sidebar.number_input("制冷量 (kW)", min_value=0.0, value=1055.0, step=100.0)
        cop_before = st.sidebar.number_input("改造前COP", min_value=0.0, value=4.5, step=0.1)
        cop_after_low = st.sidebar.number_input("改造后COP下限", min_value=0.0, value=6.0, step=0.1)
        cop_after_high = st.sidebar.number_input("改造后COP上限", min_value=0.0, value=6.5, step=0.1)
        model_key = "自定义"
    
    hours = st.sidebar.number_input("每天运行小时数", min_value=0.0, value=8.0)
    days = st.sidebar.number_input("年运行天数", min_value=1, value=200)
    price = st.sidebar.number_input("电价 (元/kWh)", min_value=0.0, value=0.8, format="%.2f")
    
    if st.sidebar.button("开始估算"):
        before_kwh = (cooling_cap / cop_before) * hours * days
        before_cost = before_kwh * price
        after_kwh_low = (cooling_cap / cop_after_high) * hours * days
        after_kwh_high = (cooling_cap / cop_after_low) * hours * days
        save_low = before_cost - after_kwh_high * price
        save_high = before_cost - after_kwh_low * price
        
        st.metric("改造前年电费", f"{before_cost:,.0f} 元")
        st.metric("预计年节省", f"{save_low:,.0f} ~ {save_high:,.0f} 元")
        if input_mode == "手动输入参数":
            st.info("提示：您使用了手动输入模式，请确保参数准确。")

elif device_type == "变频多联机":
    st.sidebar.subheader("输入方式")
    input_mode = st.sidebar.radio("选择", ["从列表选择多联机", "手动输入参数"])
    
    if input_mode == "从列表选择多联机":
        model_key = st.sidebar.selectbox("型号", list(vrf_db.keys()), format_func=lambda x: vrf_db[x]["desc"])
        cooling_cap = vrf_db[model_key]["cooling_kw"]
        eer_before = vrf_db[model_key]["eer_before"]
        eer_after_low = vrf_db[model_key]["eer_after_low"]
        eer_after_high = vrf_db[model_key]["eer_after_high"]
        st.sidebar.caption(f"制冷量: {cooling_cap} kW | EER: {eer_before} → {eer_after_low}~{eer_after_high}")
    else:
        st.sidebar.subheader("手动输入参数")
        cooling_cap = st.sidebar.number_input("制冷量 (kW)", min_value=0.0, value=22.4, step=1.0)
        eer_before = st.sidebar.number_input("改造前EER", min_value=0.0, value=3.2, step=0.1)
        eer_after_low = st.sidebar.number_input("改造后EER下限", min_value=0.0, value=4.0, step=0.1)
        eer_after_high = st.sidebar.number_input("改造后EER上限", min_value=0.0, value=4.5, step=0.1)
        model_key = "自定义"
    
    hours = st.sidebar.number_input("每天运行小时数", min_value=0.0, value=8.0)
    days = st.sidebar.number_input("年运行天数", min_value=1, value=200)
    price = st.sidebar.number_input("电价 (元/kWh)", min_value=0.0, value=0.8, format="%.2f")
    
    if st.sidebar.button("开始估算"):
        before_kwh = (cooling_cap / eer_before) * hours * days
        before_cost = before_kwh * price
        after_kwh_low = (cooling_cap / eer_after_high) * hours * days
        after_kwh_high = (cooling_cap / eer_after_low) * hours * days
        save_low = before_cost - after_kwh_high * price
        save_high = before_cost - after_kwh_low * price
        
        st.metric("改造前年电费", f"{before_cost:,.0f} 元")
        st.metric("预计年节省", f"{save_low:,.0f} ~ {save_high:,.0f} 元")
        if input_mode == "手动输入参数":
            st.info("提示：您使用了手动输入模式，请确保参数准确。")

elif device_type == "水泵":
    st.sidebar.subheader("输入方式")
    input_mode = st.sidebar.radio("选择", ["从列表选择水泵", "手动输入参数"])
    
    if input_mode == "从列表选择水泵":
        model_key = st.sidebar.selectbox("型号", list(pump_db.keys()), format_func=lambda x: pump_db[x]["desc"])
        power = pump_db[model_key]["power_kw"]
        eff_before = pump_db[model_key]["eff_before"]
        eff_after_low = pump_db[model_key]["eff_after_low"]
        eff_after_high = pump_db[model_key]["eff_after_high"]
        st.sidebar.caption(f"功率: {power} kW | 效率: {eff_before:.2f} → {eff_after_low:.2f}~{eff_after_high:.2f}")
    else:
        st.sidebar.subheader("手动输入参数")
        power = st.sidebar.number_input("电机功率 (kW)", min_value=0.0, value=15.0, step=1.0)
        eff_before = st.sidebar.number_input("改造前效率", min_value=0.0, max_value=1.0, value=0.75, step=0.01)
        eff_after_low = st.sidebar.number_input("改造后效率下限", min_value=0.0, max_value=1.0, value=0.85, step=0.01)
        eff_after_high = st.sidebar.number_input("改造后效率上限", min_value=0.0, max_value=1.0, value=0.90, step=0.01)
        model_key = "自定义"
    
    hours = st.sidebar.number_input("每天运行小时数", min_value=0.0, value=10.0)
    days = st.sidebar.number_input("年运行天数", min_value=1, value=300)
    price = st.sidebar.number_input("电价 (元/kWh)", min_value=0.0, value=0.8, format="%.2f")
    
    if st.sidebar.button("开始估算"):
        before_cost = (power / eff_before) * hours * days * price
        after_cost_low = (power / eff_after_high) * hours * days * price
        after_cost_high = (power / eff_after_low) * hours * days * price
        save_low = before_cost - after_cost_high
        save_high = before_cost - after_cost_low
        
        st.metric("改造前年电费", f"{before_cost:,.0f} 元")
        st.metric("预计年节省", f"{save_low:,.0f} ~ {save_high:,.0f} 元")
        if input_mode == "手动输入参数":
            st.info("提示：您使用了手动输入模式，请确保参数准确。")