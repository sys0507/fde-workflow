---
name: paddleocr-doc-parsing
description: 用 PaddleOCR 在线接口从 PDF 和文档图片中提取结构化的 Markdown/JSON：单元格级的表格、LaTeX 公式、插图、印章、图表、页眉页脚、多栏版式和正确的阅读顺序。会把文件上传到在线服务。触发词：文档解析、版面分析、版面还原、表格提取、公式识别、多栏排版、扫描件结构化、发票、财报、复杂 PDF、PDF 转 Markdown、图表、阅读顺序、PP-StructureV3、PaddleOCR-VL。
license: Apache-2.0
metadata:
  openclaw:
    requires:
      env:
        - PADDLEOCR_ACCESS_TOKEN
      bins:
        - paddleocr
    primaryEnv: PADDLEOCR_ACCESS_TOKEN
    emoji: "📄"
    install:
      - kind: uv
        package: paddleocr
        bins: [paddleocr]
---

<!-- 译自上游 PaddlePaddle/PaddleOCR（Apache-2.0，见 UPSTREAM-LICENSE），正文已改为中文。命令和参数保持原样。 -->

# PaddleOCR 文档解析

## 什么时候用

**以下情况使用本 skill**：

- 含表格的文档（发票、财报、电子表格）
- 含数学公式的文档（论文、科技文档）
- 含图表和示意图的文档
- 多栏版式（报纸、杂志、宣传册）
- 需要版面分析的复杂文档结构

## 用法

### 基本解析

从 URL：

```bash
paddleocr api \
  --model_type doc_parsing \
  --file_url "https://example.com/report.pdf"
```

从本地文件：

```bash
paddleocr api \
  --model_type doc_parsing \
  --file_path "./document.pdf"
```

### 常用选项

```bash
# With specific model
paddleocr api \
  --model_type doc_parsing \
  --model PP-StructureV3 \
  --file_path "./report.pdf"

# Disable preprocessing (faster, for flat/well-oriented images)
paddleocr api \
  --model_type doc_parsing \
  --file_path "./document.pdf" \
  --use_doc_unwarping False \
  --use_doc_orientation_classify False

# With page ranges
paddleocr api \
  --model_type doc_parsing \
  --file_path "./large.pdf" \
  --page_ranges "1-5,10,15-20"

# Save result and resources
paddleocr api \
  --model_type doc_parsing \
  --file_url "https://..." \
  --output result.json \
  --save_resources ./resources

# Prettify markdown output
paddleocr api \
  --model_type doc_parsing \
  --file_path "./document.pdf" \
  --prettify_markdown True
```

### 输出格式

```json
{
  "jobId": "job-xxx",
  "pages": [
    {
      "markdownText": "# Title\n\nContent...",
      "markdownImages": {
        "img1": "https://...",
        "img2": "https://..."
      },
      "outputImages": {
        "layout1": "https://..."
      }
    }
  ]
}
```

## 重要说明

**预处理选项**：平整、方向正确的图像（截图、规范扫描的文档）可以关闭预处理，速度更快：

```bash
paddleocr api --model_type doc_parsing --file_path "./document.pdf" --use_doc_unwarping False --use_doc_orientation_classify False
```

以下情况保持预处理开启：
- 输入是弯曲或折叠文档的照片
- 文档有明显的透视变形
- 方向不确定（旋转了 90/180/270 度）

**展示完整结果**：始终向用户展示提取的全部内容。除非超过 10,000 个字符，否则不要用“...”截断。处理多页时可以按需概括，但用户明确要求时要给出完整结果。

**妥善处理错误**：命令行返回错误时，把具体问题告诉用户，不要悄悄失败。常见错误：
- 认证：`PADDLEOCR_ACCESS_TOKEN` 无效或缺失
- 额度：超出 API 速率限制
- 没有识别到内容：文档可能是空白的，或没有可提取的文字

## 命令行参考

全部选项见 `paddleocr api --help`。

完整文档见 [PaddleOCR 官方文档](https://www.paddleocr.ai/latest/en/version3.x/inference_deployment/serving/paddleocr_official_api/cli.html)
