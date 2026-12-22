# LAAP-WRE | 世界可达性工程
World Reachability Engineering · LAAP 数字生命实验室 · Research v0.2.0 · 2026-12-22

**研究命题：智能的边界，不仅是它所知道的世界，也是它能够在授权与约束下可靠到达、改变、验证并持续学习的世界。**

WRE 是以世界状态可达性为研究对象的候选工程学科；Harness 是其执行运行时子系统。六因子 N/S/R/M/C/G 及耦合关系属于待检验假说，不是科学定律或主体意识的证明。

## 研究作品
- [原始讨论归档（静态转写）](docs/00-conversation-archive.md)
- [V0.2 创新研究纲领与实验方案](docs/01-research-extension.md)
- [六因子架构图](diagrams/wre-six-factor.svg) · [可编辑 Mermaid](diagrams/architecture.mmd)
- [参考文献](docs/references.md)
- [Word 研究作品](publications/LAAP-WRE-research-v0.2.0.docx)
- [PDF 研究作品](publications/LAAP-WRE-research-v0.2.0.pdf)

## 代码
Python 3.10+，无第三方运行依赖。
```sh
python -m unittest discover -s tests -v
python -m examples.demo
```
V0.1 确定性有限状态规划；V0.2 有限时域随机状态规划（显式分支与证据谓词）。原型假设完全可观测、结果分布已知；不连接真实硬件、不执行真实工具，不测量生产系统实际可靠性。

文档原始讨论的交互 UI 已静态转写，新增假说独立标记；未使用聊天外部私有项目代码。公开仓库，暂不授予额外开源许可。
