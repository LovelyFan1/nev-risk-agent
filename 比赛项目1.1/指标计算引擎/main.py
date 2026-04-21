import os
import json
from data_generator import generate_mock_data
from indicator_calc import IndicatorEngine

def main():
    print("=== 汽车行业风控计算引擎 Demo 启动 ===")

    # 1. 生成测试数据
    print("\n[Step 1] 生成模拟原始数据(CSV)...")
    generate_mock_data()

    # 2. 初始化计算引擎
    print("\n[Step 2] 初始化指标计算引擎...")
    csv_path = os.path.join(os.path.dirname(__file__), "mock_enterprise_data.csv")
    engine = IndicatorEngine(csv_path)

    # 3. 验证数据完整性
    print("\n[Step 3] 验证数据完整度报告:")
    val_report = engine.validate_data()
    for ent, info in val_report.items():
        print(f" - {ent}: 完整度 {info['completeness']*100}% | 是否有效: {info['is_valid']}")
        if info['missing_fields']:
            print(f"   缺失字段: {info['missing_fields'][:5]}...")

    # 4. 执行核心指标计算并批量导出
    print("\n[Step 4] 执行31个指标计算并批量导出JSON...")
    output_dir = os.path.join(os.path.dirname(__file__), "output_indicators")
    engine.batch_export(output_dir)

    # 5. 展示高风险车企的分析结果
    print("\n[Step 5] 抽样展示分析结果内容:")
    high_risk_code = "999999" # 模拟的高风险车企
    target_json = engine.export_json(high_risk_code)

    print("\n--- 高风险车企判定结果 ---")
    print(f"公司名称: {target_json['enterprise_name']}")
    print(f"风险等级: {target_json['overall']['risk_level_grade']} ({target_json['overall']['risk_level_color']})")
    print(f"核心预警: {', '.join(target_json['overall']['key_warnings'])}")
    print(f"计算备注: {target_json['overall']['calculation_notes']}")

    print("\n--- 指标快照 (部分) ---")
    print(f"【财务】现金流覆盖率: {target_json['indicators']['financial_health']['cashflow_coverage']}")
    print(f"【行业】产销偏差率: {target_json['indicators']['industry_position']['sales_deviation_rate']}")
    print(f"【法律】被执行比率: {target_json['indicators']['legal_risk']['execution_ratio']}")

    print("\n=== Demo 运行成功 ===")

if __name__ == "__main__":
    main()
