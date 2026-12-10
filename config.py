# 通信配置
INTERFACE = 'virtual'
CHANNEL = 'test_channel'

# ======== 车灯模块配置 ========
LIGHT_SENSOR_ID = 0x200  # 光线传感器报文 ID
HEADLIGHT_ID = 0x300     # 大灯控制报文 ID
LIGHT_DARK = 0x00        # 黑夜
LIGHT_BRIGHT = 0xFF      # 白天
HEADLIGHT_ON = 0x01      # 开灯
HEADLIGHT_OFF = 0x00     # 关灯

# ======== 后备箱模块配置 ========
TRUNK_CMD_ID = 0x400     # 后备箱控制指令 ID
TRUNK_STATUS_ID = 0x401  # 后备箱状态反馈 ID
TRUNK_OPEN_CMD = 0x01    # 开启指令
TRUNK_CLOSE_CMD = 0x00   # 关闭指令
TRUNK_STATUS_OPEN = 0xAA # 状态：已开启
TRUNK_STATUS_CLOSE = 0x55# 状态：已关闭