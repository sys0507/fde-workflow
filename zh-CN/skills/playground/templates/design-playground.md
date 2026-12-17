# 设计探索模板

页面用于视觉设计选择时使用本模板：组件、布局、间距、颜色、字体、动画、响应式行为。

## 布局

```
+-------------------+----------------------+
|                   |                      |
|  Controls         |  Live component/     |
|  grouped by:      |  layout preview      |
|  • Spacing        |  (renders in a       |
|  • Color          |   mock page or       |
|  • Typography     |   isolated card)     |
|  • Shadow/Border  |                      |
|  • Interaction    |                      |
|                   +----------------------+
|                   |  Prompt output       |
|                   |  [ Copy Prompt ]     |
+-------------------+----------------------+
```

## 按选择类型选控件

| 选择 | 控件 | 示例 |
|---|---|---|
| 尺寸、间距、圆角 | 滑块 | border-radius 0–24px |
| 开关类功能 | 开关 | 显示边框、悬停效果 |
| 从一组中选择 | 下拉框 | font-family、缓动曲线 |
| 颜色 | 色相 + 饱和度 + 亮度滑块 | 阴影颜色、强调色 |
| 布局结构 | 可点击的卡片 | 左侧栏 / 顶部导航 / 无导航 |
| 响应式行为 | 视口宽度滑块 | 观察网格在断点处重排 |

## 预览渲染

把状态值直接写到预览元素的内联样式：

```javascript
function renderPreview() {
  const el = document.getElementById('preview');
  el.style.borderRadius = state.radius + 'px';
  el.style.padding = state.padding + 'px';
  el.style.boxShadow = state.shadow
    ? `0 ${state.shadowY}px ${state.shadowBlur}px rgba(0,0,0,${state.shadowOpacity})`
    : 'none';
}
```

有必要时，在浅色和深色背景上都显示预览，并提供切换。

## 设计类的提示词输出

写成给开发者的指示，而不是规格表：

> “把卡片改得柔和、有浮起感：圆角 12px，水平内边距 24px，中等阴影（0 4px 12px rgba(0,0,0,0.1)）。悬停时用 translateY(-1px) 抬起，并略微加深阴影。”

用户使用 Tailwind 时，建议用 Tailwind 类；使用原生 CSS 时，用 CSS 属性。

## 主题示例

- 按钮样式（圆角、内边距、字重、悬停/按下状态）
- 卡片组件（阴影深度、圆角、内容布局、图片）
- 布局构造（侧栏宽度、内容最大宽度、页头高度、网格）
- 字体比例（基准字号、比例、从 h1 到正文和说明文字的行高）
- 配色生成（主色相，推导辅色/强调色/表面色）
- 仪表盘密度（从宽松到紧凑的滑块，按比例缩放全部元素）
- 弹窗/对话框（宽度、遮罩透明度、进入动画、圆角）
