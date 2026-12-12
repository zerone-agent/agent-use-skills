# Giky Visual Planner

**Giky Visual Planner** 提供 20 个 Claude Code Skill，用于准备和审核商业图像与视频创意。

## 核心思路

- 从已准许使用的品牌资料和素材出发。
- 先核对实时模型参数和费用估算，再请操作人确认是否生成。
- 若无法核实所需参数或当前价格，保留方案，暂缓提交生成。

## 功能与流程

1. 根据项目简报、投放位置、裁切要求、创意目标和品牌规范选择工作流。
2. 交付可供审核的创意方案、候选参数和检查清单。
3. 匹配真实价格行后再给出估算，开始付费生成前取得明确批准。

例如，为一家虚构书店构思闭店后的阅读活动视频，先拟定三段分镜。
交付内容包含取景建议、所需素材与报价状态。示例保持未提交。

## 技能概览

- **品牌与网页**：原创插画、品牌模板适配、首页主视觉、活动主图视差。
- **电商**：商品详情动效、商品图动画、类目横幅、商品素材变体、季节促销、生活方式商品图、商品照片杂物清理。
- **创意制作**：B2B 讲解辅助镜头、活动动态背景、游戏商店氛围、广告创意、提案分镜、新品揭晓、
  房产概念图动效、餐饮短循环、静态社媒素材动效。

## 安装与支持

- [Claude Code](../../claudecode/giky-visual-planner/INSTALL-zh.md)
- 公开源版本未声明再分发许可。本目录提供上游引用。
- 直接调用 REST 需要操作人自备 API Key。经批准的生成消耗[预付费积分][billing]。
- 已通过 Claude Code 插件安装核对固定提交的 20 个 Skill 文件。未运行 Claude 会话或提交生成请求。

[Giky API 官网][home] · [固定提交源码][source]

[home]: https://gikyapi.com/
[billing]: https://gikyapi.com/docs/billing/
[source]: https://github.com/shisan12323/giky-api-claude-code/tree/1efedd965dc7fd7d8828892a42f85a3c856f07d9
