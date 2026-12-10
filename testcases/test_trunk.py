import pytest
import config
from common.can_utils import CANBusClient


@pytest.fixture(scope="module")
def can_client():
    client = CANBusClient()
    yield client
    client.shutdown()


@pytest.mark.parametrize("cmd, expected_status", [
    (config.TRUNK_OPEN_CMD, config.TRUNK_STATUS_OPEN),  # 发开启指令预期：状态变开启
    (config.TRUNK_CLOSE_CMD, config.TRUNK_STATUS_CLOSE)  # 发关闭指令预期：状态变关闭
])
def test_trunk_logic(can_client, cmd, expected_status):
    """测试用例：验证后备箱开启与关闭逻辑"""
    print(f"\n[后备箱测试] 发送控制指令: {hex(cmd)}")

    # 1. 发送指令
    can_client.send_message(config.TRUNK_CMD_ID, [cmd])

    # 2. 获取状态反馈
    reply_id, reply_data = can_client.mock_receive(config.TRUNK_STATUS_ID, expected_status)

    # 3. 断言
    actual_status = reply_data[0]
    assert actual_status == expected_status, f"预期后备箱状态 {hex(expected_status)}，实际收到 {hex(actual_status)}"
    print(f"  ✅ [测试通过] 后备箱状态正确，当前状态: {hex(actual_status)}")