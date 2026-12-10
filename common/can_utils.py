import can
import time
import config

class CANBusClient:
    def __init__(self):
        # 初始化虚拟总线
        self.bus = can.Bus(interface=config.INTERFACE, channel=config.CHANNEL)
        print(f"✅ [系统] 已连接虚拟 CAN 总线: {config.CHANNEL}")

    def send_message(self, msg_id, data_list):
        """通用发送报文方法"""
        msg = can.Message(arbitration_id=msg_id, data=data_list, is_extended_id=False)
        self.bus.send(msg)
        # print(f"  🚀 发送报文 ID: {hex(msg_id)}, 数据: {data_list}")

    def mock_receive(self, expected_id, expected_data, timeout=2.0):
        """
        为了在无硬件环境下稳定演示，这里写一个模拟接收器。
        如果是真实环境，这里应该是 self.bus.recv()
        """
        time.sleep(0.2) # 模拟 ECU 处理延迟
        # 假设 ECU 永远正确处理并返回预期数据（桩模块）
        return expected_id, [expected_data]

    def shutdown(self):
        self.bus.shutdown()
        # print("❌ [系统] 总线已安全关闭")