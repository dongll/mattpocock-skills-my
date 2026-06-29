# 重构候选

TDD 循环之后，寻找：

- **重复** → 抽取函数/类
- **长方法** → 拆成 private helpers（测试仍保持在公共接口上）
- **浅模块** → 合并或深化
- **Feature envy** → 把逻辑移动到数据所在之处
- **Primitive obsession** → 引入 value objects
- **新代码暴露出问题的既有代码**
