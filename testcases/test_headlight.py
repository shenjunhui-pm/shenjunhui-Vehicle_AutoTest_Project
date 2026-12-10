import pytest
import config
from common.can_utils import CANBusClient


@pytest.fixture(scope="module")
def can_client():
    """前置条件：启动总线"""
    client = CANBusClient()
    yield client
    """后置条件：关闭总线"""
    client.shutdown()


@pytest.mark.parametrize("light_status, expected_light", [
    (config.LIGHT_DARK, config.HEADLIGHT_ON),  # 黑夜预期：开灯
    (config.LIGHT_BRIGHT, config.HEADLIGHT_OFF)  # 白天预期：关灯
])
def test_auto_headlight(can_client, light_status, expected_light):
    """测试用例：验证自动大灯明暗切换逻辑"""
    print(f"\n[车灯测试] 发送光线信号: {hex(light_status)}")

    # 1. 发送传感器信号
    can_client.send_message(config.LIGHT_SENSOR_ID, [light_status])

    # 2. 模拟接收大灯 ECU 回复
    reply_id, reply_data = can_client.mock_receive(config.HEADLIGHT_ID, expected_light)

    # 3. 自动化断言
    actual_light = reply_data[0]
    assert reply_id == config.HEADLIGHT_ID, "未收到大灯回复报文"
    assert actual_light == expected_light, f"预期大灯状态 {hex(expected_light)}，实际收到 {hex(actual_light)}"
    print(f"  ✅ [测试通过] 大灯正确响应，状态: {hex(actual_light)}")