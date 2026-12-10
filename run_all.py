import pytest
import os
import sys

if __name__ == "__main__":
    print("=" * 50)
    print("🚗 开始执行全车自动化回归测试...")
    print("=" * 50)

    # 使用 pytest 框架自动扫描 testcases 文件夹并执行
    # -s 参数表示允许打印 print 输出到控制台
    # -v 参数表示显示详细的测试用例名称和结果
    pytest.main(["-sv", "testcases/"])