# 节能估算助手 V2.2 - 完整工业设备版
# 支持：照明、空压机、冷水机组、多联机、水泵、变压器、电机
# 所有数据均为行业典型值，可根据实际校准

import sys

# ================== 1. 工厂照明数据库 ==================
factory_lighting_db = {
    "LED工矿灯_100W": {"before_w": 250, "after_w_low": 90, "after_w_high": 110, "desc": "替换250W金卤灯"},
    "LED工矿灯_150W": {"before_w": 400, "after_w_low": 135, "after_w_high": 165, "desc": "替换400W金卤灯"},
    "LED工矿灯_200W": {"before_w": 600, "after_w_low": 180, "after_w_high": 220, "desc": "替换600W金卤灯"},
    "LED工矿灯_240W": {"before_w": 1000, "after_w_low": 216, "after_w_high": 264, "desc": "替换1000W金卤灯"},
    "LED日光灯_T8_18W": {"before_w": 40, "after_w_low": 16, "after_w_high": 20, "desc": "替换传统T8荧光灯(36W+镇流器)"},
    "LED日光灯_T8_9W": {"before_w": 20, "after_w_low": 8, "after_w_high": 10, "desc": "替换传统T8荧光灯(18W+镇流器)"},
    "LED日光灯_T5_14W": {"before_w": 28, "after_w_low": 12, "after_w_high": 16, "desc": "替换T5荧光灯(28W)"},
    "LED平板灯_30W": {"before_w": 72, "after_w_low": 27, "after_w_high": 33, "desc": "替换2x36W格栅灯"},
    "LED平板灯_40W": {"before_w": 96, "after_w_low": 36, "after_w_high": 44, "desc": "替换3x36W格栅灯"},
    "LED防爆灯_30W": {"before_w": 80, "after_w_low": 27, "after_w_high": 33, "desc": "替换80W防爆灯"},
    "LED防爆灯_50W": {"before_w": 120, "after_w_low": 45, "after_w_high": 55, "desc": "替换120W防爆灯"},
    "LED投光灯_50W": {"before_w": 150, "after_w_low": 45, "after_w_high": 55, "desc": "替换150W卤素灯"},
    "LED投光灯_100W": {"before_w": 300, "after_w_low": 90, "after_w_high": 110, "desc": "替换300W卤素灯"},
    "LED高天井灯_150W": {"before_w": 400, "after_w_low": 135, "after_w_high": 165, "desc": "替换400W金卤灯"},
    "LED高天井灯_240W": {"before_w": 600, "after_w_low": 216, "after_w_high": 264, "desc": "替换600W金卤灯"},
    "LED路灯_60W": {"before_w": 150, "after_w_low": 54, "after_w_high": 66, "desc": "替换150W高压钠灯"},
    "LED路灯_100W": {"before_w": 250, "after_w_low": 90, "after_w_high": 110, "desc": "替换250W高压钠灯"},
    "LED路灯_150W": {"before_w": 400, "after_w_low": 135, "after_w_high": 165, "desc": "替换400W高压钠灯"},
    "LED太阳能路灯_30W": {"before_w": 0, "after_w_low": 0, "after_w_high": 0, "desc": "离网型，节省100%电费"},
    "LED冷库灯_20W": {"before_w": 60, "after_w_low": 18, "after_w_high": 22, "desc": "替换60W冷库专用灯"},
}

# ================== 2. 空压机数据库 ==================
compressor_db = {
    "Atlas_GA30+": {"power_kw": 30, "sp_before": 5.77, "sp_after_low": 4.5, "sp_after_high": 5.0, "desc": "工频螺杆"},
    "Atlas_GA37+": {"power_kw": 37, "sp_before": 5.69, "sp_after_low": 4.4, "sp_after_high": 4.9, "desc": "工频螺杆"},
    "Atlas_GA45+": {"power_kw": 45, "sp_before": 5.60, "sp_after_low": 4.3, "sp_after_high": 4.8, "desc": "工频螺杆"},
    "Ingersoll_R37i": {"power_kw": 37, "sp_before": 5.70, "sp_after_low": 4.4, "sp_after_high": 4.9, "desc": "工频螺杆"},
    "Ingersoll_R45i": {"power_kw": 45, "sp_before": 5.65, "sp_after_low": 4.3, "sp_after_high": 4.8, "desc": "工频螺杆"},
    "Ingersoll_R55i": {"power_kw": 55, "sp_before": 5.60, "sp_after_low": 4.2, "sp_after_high": 4.7, "desc": "工频螺杆"},
    "Sullair_LS20-40": {"power_kw": 40, "sp_before": 5.80, "sp_after_low": 4.5, "sp_after_high": 5.0, "desc": "工频螺杆"},
    "Sullair_LS20-50": {"power_kw": 50, "sp_before": 5.70, "sp_after_low": 4.4, "sp_after_high": 4.9, "desc": "工频螺杆"},
    "Sullair_LS20-60": {"power_kw": 60, "sp_before": 5.60, "sp_after_low": 4.3, "sp_after_high": 4.8, "desc": "工频螺杆"},
    "复盛_SA30": {"power_kw": 30, "sp_before": 5.80, "sp_after_low": 4.6, "sp_after_high": 5.1, "desc": "工频螺杆"},
    "复盛_SA37": {"power_kw": 37, "sp_before": 5.70, "sp_after_low": 4.5, "sp_after_high": 5.0, "desc": "工频螺杆"},
    "复盛_SA45": {"power_kw": 45, "sp_before": 5.60, "sp_after_low": 4.4, "sp_after_high": 4.9, "desc": "工频螺杆"},
    "寿力_TS20-30": {"power_kw": 30, "sp_before": 5.85, "sp_after_low": 4.6, "sp_after_high": 5.1, "desc": "工频螺杆"},
    "寿力_TS20-37": {"power_kw": 37, "sp_before": 5.75, "sp_after_low": 4.5, "sp_after_high": 5.0, "desc": "工频螺杆"},
    "寿力_TS20-45": {"power_kw": 45, "sp_before": 5.65, "sp_after_low": 4.4, "sp_after_high": 4.9, "desc": "工频螺杆"},
    "日立_OSP-37": {"power_kw": 37, "sp_before": 5.72, "sp_after_low": 4.5, "sp_after_high": 5.0, "desc": "工频螺杆"},
    "日立_OSP-45": {"power_kw": 45, "sp_before": 5.62, "sp_after_low": 4.4, "sp_after_high": 4.9, "desc": "工频螺杆"},
    "日立_OSP-55": {"power_kw": 55, "sp_before": 5.52, "sp_after_low": 4.3, "sp_after_high": 4.8, "desc": "工频螺杆"},
    "凯撒_CSD30": {"power_kw": 30, "sp_before": 5.75, "sp_after_low": 4.5, "sp_after_high": 5.0, "desc": "工频螺杆"},
    "凯撒_CSD37": {"power_kw": 37, "sp_before": 5.65, "sp_after_low": 4.4, "sp_after_high": 4.9, "desc": "工频螺杆"},
}

# 变频空压机（额外10个）
compressor_vfd_db = {
    "Atlas_GA_VFD_30": {"power_kw": 30, "sp_before": 5.77, "sp_after_low": 4.0, "sp_after_high": 4.5, "desc": "变频螺杆"},
    "Atlas_GA_VFD_45": {"power_kw": 45, "sp_before": 5.60, "sp_after_low": 3.9, "sp_after_high": 4.4, "desc": "变频螺杆"},
    "Ingersoll_R_VFD_37": {"power_kw": 37, "sp_before": 5.70, "sp_after_low": 4.0, "sp_after_high": 4.5, "desc": "变频螺杆"},
    "Ingersoll_R_VFD_55": {"power_kw": 55, "sp_before": 5.60, "sp_after_low": 3.9, "sp_after_high": 4.4, "desc": "变频螺杆"},
    "复盛_SA_VFD_37": {"power_kw": 37, "sp_before": 5.70, "sp_after_low": 4.0, "sp_after_high": 4.5, "desc": "变频螺杆"},
    "复盛_SA_VFD_45": {"power_kw": 45, "sp_before": 5.60, "sp_after_low": 3.9, "sp_after_high": 4.4, "desc": "变频螺杆"},
    "寿力_TS_VFD_30": {"power_kw": 30, "sp_before": 5.85, "sp_after_low": 4.1, "sp_after_high": 4.6, "desc": "变频螺杆"},
    "日立_OSP_VFD_45": {"power_kw": 45, "sp_before": 5.62, "sp_after_low": 3.9, "sp_after_high": 4.4, "desc": "变频螺杆"},
    "凯撒_CSD_VFD_37": {"power_kw": 37, "sp_before": 5.65, "sp_after_low": 3.9, "sp_after_high": 4.4, "desc": "变频螺杆"},
    "神钢_VS_30": {"power_kw": 30, "sp_before": 5.80, "sp_after_low": 4.0, "sp_after_high": 4.5, "desc": "变频螺杆"},
}

# 合并空压机数据库
all_compressor_db = {**compressor_db, **compressor_vfd_db}

# ================== 3. 空调冷水机组（磁悬浮离心机） ==================
chiller_magnetic_db = {
    "海尔_磁悬浮_300RT": {"cooling_capacity_kw": 1055, "cop_before": 4.5, "cop_after_low": 6.0, "cop_after_high": 6.5, "desc": "磁悬浮离心机，300冷吨"},
    "海尔_磁悬浮_500RT": {"cooling_capacity_kw": 1758, "cop_before": 4.5, "cop_after_low": 6.0, "cop_after_high": 6.5, "desc": "磁悬浮离心机，500冷吨"},
    "格力_磁悬浮_300RT": {"cooling_capacity_kw": 1055, "cop_before": 4.5, "cop_after_low": 6.0, "cop_after_high": 6.5, "desc": "磁悬浮离心机"},
    "格力_磁悬浮_500RT": {"cooling_capacity_kw": 1758, "cop_before": 4.5, "cop_after_low": 6.0, "cop_after_high": 6.5, "desc": "磁悬浮离心机"},
    "美的_磁悬浮_300RT": {"cooling_capacity_kw": 1055, "cop_before": 4.5, "cop_after_low": 6.0, "cop_after_high": 6.5, "desc": "磁悬浮离心机"},
    "麦克维尔_磁悬浮_400RT": {"cooling_capacity_kw": 1406, "cop_before": 4.5, "cop_after_low": 6.0, "cop_after_high": 6.5, "desc": "磁悬浮离心机"},
    "顿汉布什_磁悬浮_500RT": {"cooling_capacity_kw": 1758, "cop_before": 4.5, "cop_after_low": 6.0, "cop_after_high": 6.5, "desc": "磁悬浮离心机"},
    "约克_磁悬浮_300RT": {"cooling_capacity_kw": 1055, "cop_before": 4.5, "cop_after_low": 6.0, "cop_after_high": 6.5, "desc": "磁悬浮离心机"},
    "开利_磁悬浮_500RT": {"cooling_capacity_kw": 1758, "cop_before": 4.5, "cop_after_low": 6.0, "cop_after_high": 6.5, "desc": "磁悬浮离心机"},
    "特灵_磁悬浮_300RT": {"cooling_capacity_kw": 1055, "cop_before": 4.5, "cop_after_low": 6.0, "cop_after_high": 6.5, "desc": "磁悬浮离心机"},
}

# ================== 4. 变频多联机 VRF ==================
vrf_db = {
    "大金_VRV_8HP": {"cooling_kw": 22.4, "eer_before": 3.2, "eer_after_low": 4.0, "eer_after_high": 4.5, "desc": "变频多联机，8匹"},
    "大金_VRV_10HP": {"cooling_kw": 28.0, "eer_before": 3.2, "eer_after_low": 4.0, "eer_after_high": 4.5, "desc": "变频多联机，10匹"},
    "美的_MDV_8HP": {"cooling_kw": 22.4, "eer_before": 3.2, "eer_after_low": 4.0, "eer_after_high": 4.5, "desc": "变频多联机"},
    "美的_MDV_10HP": {"cooling_kw": 28.0, "eer_before": 3.2, "eer_after_low": 4.0, "eer_after_high": 4.5, "desc": "变频多联机"},
    "格力_GMV_8HP": {"cooling_kw": 22.4, "eer_before": 3.2, "eer_after_low": 4.0, "eer_after_high": 4.5, "desc": "变频多联机"},
    "格力_GMV_10HP": {"cooling_kw": 28.0, "eer_before": 3.2, "eer_after_low": 4.0, "eer_after_high": 4.5, "desc": "变频多联机"},
    "海尔_MRV_8HP": {"cooling_kw": 22.4, "eer_before": 3.2, "eer_after_low": 4.0, "eer_after_high": 4.5, "desc": "变频多联机"},
    "海信_Hi-VRF_10HP": {"cooling_kw": 28.0, "eer_before": 3.2, "eer_after_low": 4.0, "eer_after_high": 4.5, "desc": "变频多联机"},
    "三菱电机_CityMulti_8HP": {"cooling_kw": 22.4, "eer_before": 3.2, "eer_after_low": 4.0, "eer_after_high": 4.5, "desc": "变频多联机"},
    "日立_SetFree_10HP": {"cooling_kw": 28.0, "eer_before": 3.2, "eer_after_low": 4.0, "eer_after_high": 4.5, "desc": "变频多联机"},
}

# ================== 5. 水泵 ==================
pump_db = {
    "威乐_变频_15kW": {"power_kw": 15, "eff_before": 0.75, "eff_after_low": 0.85, "eff_after_high": 0.90, "desc": "变频水泵，15kW"},
    "威乐_变频_30kW": {"power_kw": 30, "eff_before": 0.78, "eff_after_low": 0.87, "eff_after_high": 0.92, "desc": "变频水泵，30kW"},
    "格兰富_变频_15kW": {"power_kw": 15, "eff_before": 0.75, "eff_after_low": 0.85, "eff_after_high": 0.90, "desc": "变频水泵"},
    "格兰富_变频_30kW": {"power_kw": 30, "eff_before": 0.78, "eff_after_low": 0.87, "eff_after_high": 0.92, "desc": "变频水泵"},
    "南方泵业_变频_11kW": {"power_kw": 11, "eff_before": 0.72, "eff_after_low": 0.84, "eff_after_high": 0.89, "desc": "变频水泵"},
    "南方泵业_变频_22kW": {"power_kw": 22, "eff_before": 0.76, "eff_after_low": 0.86, "eff_after_high": 0.91, "desc": "变频水泵"},
    "凯泉_变频_18.5kW": {"power_kw": 18.5, "eff_before": 0.74, "eff_after_low": 0.85, "eff_after_high": 0.90, "desc": "变频水泵"},
    "连成_变频_37kW": {"power_kw": 37, "eff_before": 0.79, "eff_after_low": 0.88, "eff_after_high": 0.93, "desc": "变频水泵"},
    "东方_变频_45kW": {"power_kw": 45, "eff_before": 0.80, "eff_after_low": 0.89, "eff_after_high": 0.94, "desc": "变频水泵"},
    "西门子_变频_55kW": {"power_kw": 55, "eff_before": 0.81, "eff_after_low": 0.90, "eff_after_high": 0.95, "desc": "变频水泵（配IE4电机）"},
}

# ================== 6. 变压器 ==================
transformer_db = {
    "非晶合金_SBH15_500kVA": {"capacity_kva": 500, "loss_before_w": 1800, "loss_after_w_low": 900, "loss_after_w_high": 1100, "desc": "非晶合金干变，空载损耗降低50%"},
    "非晶合金_SBH15_800kVA": {"capacity_kva": 800, "loss_before_w": 2400, "loss_after_w_low": 1200, "loss_after_w_high": 1450, "desc": "非晶合金干变"},
    "非晶合金_SBH15_1000kVA": {"capacity_kva": 1000, "loss_before_w": 2800, "loss_after_w_low": 1400, "loss_after_w_high": 1700, "desc": "非晶合金干变"},
    "非晶合金_SBH15_1250kVA": {"capacity_kva": 1250, "loss_before_w": 3400, "loss_after_w_low": 1700, "loss_after_w_high": 2050, "desc": "非晶合金干变"},
    "SCB13_500kVA": {"capacity_kva": 500, "loss_before_w": 1800, "loss_after_w_low": 1080, "loss_after_w_high": 1260, "desc": "SCB13干式变压器（一级能效）"},
    "SCB13_800kVA": {"capacity_kva": 800, "loss_before_w": 2400, "loss_after_w_low": 1440, "loss_after_w_high": 1680, "desc": "SCB13干式变压器"},
    "SCB13_1000kVA": {"capacity_kva": 1000, "loss_before_w": 2800, "loss_after_w_low": 1680, "loss_after_w_high": 1960, "desc": "SCB13干式变压器"},
    "SCB14_500kVA": {"capacity_kva": 500, "loss_before_w": 1800, "loss_after_w_low": 990, "loss_after_w_high": 1170, "desc": "SCB14干式变压器（超一级）"},
    "SCB14_800kVA": {"capacity_kva": 800, "loss_before_w": 2400, "loss_after_w_low": 1320, "loss_after_w_high": 1560, "desc": "SCB14干式变压器"},
    "SCB14_1000kVA": {"capacity_kva": 1000, "loss_before_w": 2800, "loss_after_w_low": 1540, "loss_after_w_high": 1820, "desc": "SCB14干式变压器"},
}

# ================== 7. 电机 ==================
motor_db = {
    "IE3_11kW": {"power_kw": 11, "eff_before": 0.87, "eff_after_low": 0.90, "eff_after_high": 0.91, "desc": "IE3高效电机，替换普通电机"},
    "IE3_15kW": {"power_kw": 15, "eff_before": 0.88, "eff_after_low": 0.91, "eff_after_high": 0.92, "desc": "IE3高效电机"},
    "IE3_18.5kW": {"power_kw": 18.5, "eff_before": 0.88, "eff_after_low": 0.91, "eff_after_high": 0.92, "desc": "IE3高效电机"},
    "IE3_22kW": {"power_kw": 22, "eff_before": 0.89, "eff_after_low": 0.92, "eff_after_high": 0.93, "desc": "IE3高效电机"},
    "IE3_30kW": {"power_kw": 30, "eff_before": 0.90, "eff_after_low": 0.92, "eff_after_high": 0.93, "desc": "IE3高效电机"},
    "IE3_37kW": {"power_kw": 37, "eff_before": 0.90, "eff_after_low": 0.93, "eff_after_high": 0.94, "desc": "IE3高效电机"},
    "IE3_45kW": {"power_kw": 45, "eff_before": 0.91, "eff_after_low": 0.93, "eff_after_high": 0.94, "desc": "IE3高效电机"},
    "IE4_11kW": {"power_kw": 11, "eff_before": 0.87, "eff_after_low": 0.92, "eff_after_high": 0.93, "desc": "IE4超高效电机"},
    "IE4_15kW": {"power_kw": 15, "eff_before": 0.88, "eff_after_low": 0.93, "eff_after_high": 0.94, "desc": "IE4超高效电机"},
    "IE4_22kW": {"power_kw": 22, "eff_before": 0.89, "eff_after_low": 0.94, "eff_after_high": 0.95, "desc": "IE4超高效电机"},
}

# ================== 计算函数 ==================

def calc_lighting(model_key, quantity, hours, days, price):
    """照明节能计算，返回（改造前年电费，节省范围下限，节省范围上限）"""
    data = factory_lighting_db[model_key]
    before_w = data["before_w"]
    after_low = data["after_w_low"]
    after_high = data["after_w_high"]
    before_kwh = (before_w * quantity / 1000) * hours * days
    before_cost = before_kwh * price
    after_kwh_low = (after_low * quantity / 1000) * hours * days
    after_kwh_high = (after_high * quantity / 1000) * hours * days
    save_low = before_cost - after_kwh_high * price   # 高功率对应低节省
    save_high = before_cost - after_kwh_low * price
    return before_cost, save_low, save_high

def calc_compressor(model_key, hours, days, price):
    """空压机节能计算，基于比功率"""
    data = all_compressor_db[model_key]
    power = data["power_kw"]
    before_kwh = power * hours * days
    before_cost = before_kwh * price
    low_rate = 1 - data["sp_after_high"] / data["sp_before"]
    high_rate = 1 - data["sp_after_low"] / data["sp_before"]
    save_low = before_cost * low_rate
    save_high = before_cost * high_rate
    return before_cost, save_low, save_high

def calc_chiller(model_key, hours, days, price):
    """冷水机组（磁悬浮）节能计算，基于COP提升"""
    data = chiller_magnetic_db[model_key]
    cooling_cap = data["cooling_capacity_kw"]   # 制冷量 kW
    # 假设机组在额定工况下运行，年耗电量 = 制冷量 / COP * 运行小时数
    before_kwh = (cooling_cap / data["cop_before"]) * hours * days
    before_cost = before_kwh * price
    after_kwh_low = (cooling_cap / data["cop_after_high"]) * hours * days
    after_cost_low = after_kwh_low * price
    after_kwh_high = (cooling_cap / data["cop_after_low"]) * hours * days
    after_cost_high = after_kwh_high * price
    save_low = before_cost - after_cost_high
    save_high = before_cost - after_cost_low
    return before_cost, save_low, save_high

def calc_vrf(model_key, hours, days, price):
    """变频多联机节能计算，基于EER提升"""
    data = vrf_db[model_key]
    cooling_cap = data["cooling_kw"]
    before_kwh = (cooling_cap / data["eer_before"]) * hours * days
    before_cost = before_kwh * price
    after_kwh_low = (cooling_cap / data["eer_after_high"]) * hours * days
    after_cost_low = after_kwh_low * price
    after_kwh_high = (cooling_cap / data["eer_after_low"]) * hours * days
    after_cost_high = after_kwh_high * price
    save_low = before_cost - after_cost_high
    save_high = before_cost - after_cost_low
    return before_cost, save_low, save_high

def calc_pump(model_key, hours, days, price):
    """水泵节能计算，基于效率提升（电机效率）"""
    data = pump_db[model_key]
    power = data["power_kw"]
    # 假设水泵在额定功率下运行，实际输入电功率 = 轴功率 / 电机效率
    # 但这里我们直接用电机效率来算：改造前电功率 = power / eff_before
    before_kwh = (power / data["eff_before"]) * hours * days
    before_cost = before_kwh * price
    after_kwh_low = (power / data["eff_after_high"]) * hours * days
    after_cost_low = after_kwh_low * price
    after_kwh_high = (power / data["eff_after_low"]) * hours * days
    after_cost_high = after_kwh_high * price
    save_low = before_cost - after_cost_high
    save_high = before_cost - after_cost_low
    return before_cost, save_low, save_high

def calc_transformer(model_key, hours=8760, price=None):
    """变压器节能计算（空载损耗降低），变压器全年24小时运行，年小时数8760"""
    data = transformer_db[model_key]
    before_loss_kwh = data["loss_before_w"] * hours / 1000
    before_cost = before_loss_kwh * price
    after_loss_kwh_low = data["loss_after_w_low"] * hours / 1000
    after_cost_low = after_loss_kwh_low * price
    after_loss_kwh_high = data["loss_after_w_high"] * hours / 1000
    after_cost_high = after_loss_kwh_high * price
    save_low = before_cost - after_cost_high
    save_high = before_cost - after_cost_low
    return before_cost, save_low, save_high

def calc_motor(model_key, hours, days, price):
    """电机节能计算，基于效率提升"""
    data = motor_db[model_key]
    power = data["power_kw"]
    # 改造前电功率 = 输出功率 / 效率
    before_kwh = (power / data["eff_before"]) * hours * days
    before_cost = before_kwh * price
    after_kwh_low = (power / data["eff_after_high"]) * hours * days
    after_cost_low = after_kwh_low * price
    after_kwh_high = (power / data["eff_after_low"]) * hours * days
    after_cost_high = after_kwh_high * price
    save_low = before_cost - after_cost_high
    save_high = before_cost - after_cost_low
    return before_cost, save_low, save_high

# ================== 主程序 ==================
def main():
    print("="*60)
    print("节能估算助手 V2.2 - 工业设备版")
    print("支持：照明、空压机、冷水机组、多联机、水泵、变压器、电机")
    print("="*60)
    
    # 设备类型菜单
    print("\n请选择设备类型：")
    print("1. 照明灯具")
    print("2. 空压机")
    print("3. 冷水机组（磁悬浮离心机）")
    print("4. 变频多联机（VRF）")
    print("5. 水泵")
    print("6. 变压器")
    print("7. 电机")
    choice = input("请输入编号 (1-7): ").strip()
    
    if choice == "1":
        device = "lighting"
        db = factory_lighting_db
        desc_key = "desc"
    elif choice == "2":
        device = "compressor"
        db = all_compressor_db
        desc_key = "desc"
    elif choice == "3":
        device = "chiller"
        db = chiller_magnetic_db
        desc_key = "desc"
    elif choice == "4":
        device = "vrf"
        db = vrf_db
        desc_key = "desc"
    elif choice == "5":
        device = "pump"
        db = pump_db
        desc_key = "desc"
    elif choice == "6":
        device = "transformer"
        db = transformer_db
        desc_key = "desc"
    elif choice == "7":
        device = "motor"
        db = motor_db
        desc_key = "desc"
    else:
        print("无效选择")
        return
    
    # 列出型号
    keys = list(db.keys())
    print(f"\n当前支持的{device}型号：")
    for i, key in enumerate(keys, 1):
        desc = db[key][desc_key]
        print(f"{i}. {desc}")
    idx_input = input(f"\n请选择型号编号 (1-{len(keys)}): ").strip()
    if not idx_input.isdigit():
        print("输入无效")
        return
    idx = int(idx_input) - 1
    if idx < 0 or idx >= len(keys):
        print("编号超出范围")
        return
    model_key = keys[idx]
    
    # 根据设备类型获取运行参数
    try:
        if device == "lighting":
            quantity = int(input("灯具数量(个): "))
            hours = float(input("每天照明小时数: "))
            days = int(input("年照明天数: "))
            price = float(input("电价(元/kWh): "))
            before_cost, save_low, save_high = calc_lighting(model_key, quantity, hours, days, price)
            print(f"\n--- 照明节能估算结果 ---")
            print(f"灯具类型: {db[model_key]['desc']}")
            print(f"数量: {quantity} 个")
            print(f"改造前年电费: {before_cost:.0f} 元")
            print(f"预计年节省电费: {save_low:.0f} ~ {save_high:.0f} 元")
        
        elif device == "compressor":
            hours = float(input("每天运行小时数: "))
            days = int(input("年运行天数: "))
            price = float(input("电价(元/kWh): "))
            before_cost, save_low, save_high = calc_compressor(model_key, hours, days, price)
            print(f"\n--- 空压机估算结果 ---")
            print(f"型号: {db[model_key]['desc']}")
            print(f"改造前年电费: {before_cost:.0f} 元")
            print(f"预计年节省电费: {save_low:.0f} ~ {save_high:.0f} 元")
        
        elif device == "chiller":
            hours = float(input("每天运行小时数: "))
            days = int(input("年运行天数: "))
            price = float(input("电价(元/kWh): "))
            before_cost, save_low, save_high = calc_chiller(model_key, hours, days, price)
            print(f"\n--- 冷水机组估算结果 ---")
            print(f"型号: {db[model_key]['desc']}")
            print(f"改造前年电费: {before_cost:.0f} 元")
            print(f"预计年节省电费: {save_low:.0f} ~ {save_high:.0f} 元")
        
        elif device == "vrf":
            hours = float(input("每天运行小时数: "))
            days = int(input("年运行天数: "))
            price = float(input("电价(元/kWh): "))
            before_cost, save_low, save_high = calc_vrf(model_key, hours, days, price)
            print(f"\n--- 多联机估算结果 ---")
            print(f"型号: {db[model_key]['desc']}")
            print(f"改造前年电费: {before_cost:.0f} 元")
            print(f"预计年节省电费: {save_low:.0f} ~ {save_high:.0f} 元")
        
        elif device == "pump":
            hours = float(input("每天运行小时数: "))
            days = int(input("年运行天数: "))
            price = float(input("电价(元/kWh): "))
            before_cost, save_low, save_high = calc_pump(model_key, hours, days, price)
            print(f"\n--- 水泵估算结果 ---")
            print(f"型号: {db[model_key]['desc']}")
            print(f"改造前年电费: {before_cost:.0f} 元")
            print(f"预计年节省电费: {save_low:.0f} ~ {save_high:.0f} 元")
        
        elif device == "transformer":
            price = float(input("电价(元/kWh): "))
            # 变压器年运行8760小时
            before_cost, save_low, save_high = calc_transformer(model_key, hours=8760, price=price)
            print(f"\n--- 变压器估算结果 ---")
            print(f"型号: {db[model_key]['desc']}")
            print(f"改造前年空载损耗电费: {before_cost:.0f} 元")
            print(f"预计年节省电费: {save_low:.0f} ~ {save_high:.0f} 元")
        
        elif device == "motor":
            hours = float(input("每天运行小时数: "))
            days = int(input("年运行天数: "))
            price = float(input("电价(元/kWh): "))
            before_cost, save_low, save_high = calc_motor(model_key, hours, days, price)
            print(f"\n--- 电机估算结果 ---")
            print(f"型号: {db[model_key]['desc']}")
            print(f"改造前年电费: {before_cost:.0f} 元")
            print(f"预计年节省电费: {save_low:.0f} ~ {save_high:.0f} 元")
    
    except ValueError:
        print("输入无效，请输入数字。")
        return
    
    print("\n提示：本估算基于行业典型数据，实际效果以现场检测为准。")

if __name__ == "__main__":
    main()