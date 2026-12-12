# 确定性领域工具契约

工具：`scripts/private_market_engine.py`

使用计算工具时：

1. 先运行工具，再写分析。
2. 工具输出中的计算、分类和未知变量优先于模型自由计算。
3. 模型可以解释和组织工具结果，但不得改写数值、补默认值或删除已发生成本。
4. 工具无法计算时，保留变量和数据缺口，不手算替代。
5. Closed-fixture 模式禁止引用 Fixture 外事实。

领域要求：

通用工具按saas、hardware、consumer、services计算估值倍数、持股、现金跑道和适用单位经济；缺失值保持unknown，不得补行业阈值。旧硬件批次工具仅可作为closed-fixture adapter。

`case_calculator.py` 仅在交易工具、投资者权利、稀释处理和币种已冻结，且每个情景提供投资人实际投入、投资人退出所得与期限时运行。缺任一项时 `can_compute_returns=false`，不得用企业估值直接冒充投资人所得。

运行过的脚本如实说明；未运行的脚本不要声称已经执行。

工具输入输出按 [上下文预算](context-budget.md) 处理。需要可复核的结构化清单、重复计算或整理大量易混材料时，读取 [事实记录格式](facts-schema.md)。
