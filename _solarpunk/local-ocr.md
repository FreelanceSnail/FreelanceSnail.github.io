---
title: "本地 OCR 模型部署与使用"
pillar: "数字自决权"
category: "本地 OCR"
status: "可复现指南 · 待本机实测"
order: 3
benchmark_tab: "ocr"
summary: "比较传统 OCR 与视觉模型在扫描 PDF、公式和表格上的分工，提供本地部署命令。保留逐页核对与数据退出路径，个人实测数据留待补充。"
highlights:
  - "传统 OCR 与视觉模型按页面结构分工"
  - "扫描件、公式与表格分别验收"
  - "原始 PDF、结构化结果与中间文件均可迁移"
---
OCR 的目标不是把一张图片变成一段看似通顺的文字，而是让正文、阅读顺序、公式和表格在离开原始扫描件后仍然可核对。本地处理让敏感票据、论文和档案不必出本机，但首次下载模型、依赖安装和结果校正仍需要明确管理。

## 传统 OCR 与视觉模型的分工

清晰的单栏文本优先使用轻量传统 OCR；复杂版式再引入布局分析或视觉模型。端到端不等于必然更准确，模型越大也不等于阅读顺序自然正确。

| 方案 | 适合的工作 | 需要守住的边界 |
| --- | --- | --- |
| PaddleOCR 通用 OCR | 清晰图片文字、检测框与置信度 | 通用 OCR 不直接等于公式或表格结构化 |
| PP-StructureV3 | 扫描 PDF、布局、表格与公式 | 模块越多，资源消耗和处理链路越长 |
| MinerU | 整本 PDF 的正文、阅读顺序、公式、表格与中间 JSON | 按设备选择档位，不把高阶 GPU 要求套到基础路径 |
| dots.mocr | 端到端文档解析、Markdown、公式 LaTeX 与表格 HTML | 官方仍提示复杂表格和公式可能失败，必须复核 |
| GOT-OCR2.0、Qwen3-VL | 专项或通用视觉对照 | 依赖、输入方式与跨页结构各不相同，不承诺同等稳定性 |
{: tabindex="0" aria-label="OCR 方案分工与边界，窄屏可横向滚动"}

### 硬件与依赖

PaddleOCR 没有统一的最低 RAM 或显存承诺；完整结构管线可能需要关闭不需要的模块。MinerU 的 base 路径支持 CPU、主流 GPU 和 Apple Silicon，full 档要求以[官方档位表](https://github.com/opendatalab/MinerU)为准；当前说明中的 16GB 总内存与 8GB 可用显存只属于 full 档约束，不能写成所有路径的门槛。dots.mocr、GOT-OCR2.0 与 Qwen3-VL-2B 没有统一最低配置承诺，本机资源数据留待实测。

## 路线一：轻量 OCR 与结构化 PDF

先阅读 [PaddleOCR 安装说明](https://www.paddleocr.ai/main/en/version3.x/installation.html)，按本机推理引擎和 CUDA 条件安装依赖。以下命令使用 CPU，避免把某张 GPU 当成默认前提；首次运行会下载模型。

```bash
python -m pip install "paddleocr[doc-parser]"

paddleocr ocr -i ./scan.png \
  --use_doc_orientation_classify False \
  --use_doc_unwarping False \
  --use_textline_orientation False \
  --save_path ./output \
  --device cpu
```

扫描 PDF 需要表格、公式和区域检测时，改用 [PP-StructureV3](https://www.paddleocr.ai/main/en/version3.x/pipeline_usage/PP-StructureV3.html)。方向分类和去畸变按样本开启，不为所有页面盲目叠加模块。

```bash
paddleocr pp_structurev3 -i ./document.pdf \
  --use_doc_orientation_classify True \
  --use_doc_unwarping True \
  --save_path ./output \
  --device cpu
```

需要布局分析与视觉模型组合的完整解析时，再核对 [PaddleOCR-VL](https://www.paddleocr.ai/main/en/version3.x/pipeline_usage/PaddleOCR-VL.html) 的当前版本说明。通用 PP-OCR、PP-StructureV3 与 PaddleOCR-VL 是不同链路，不把命令和默认模型混称。

## 路线二：整本文档与视觉解析

[MinerU](https://opendatalab.github.io/MinerU/quick_start/) 当前推荐 Python 3.12。基础安装使用 ONNX 与 llama.cpp，适合先建立一条 CPU 或 Apple Silicon 的可复现路径。

```bash
pip install uv
uv venv .mineru --python 3.12
source .mineru/bin/activate
uv pip install -U "mineru>=4.0,<5"
mineru-kit parse document.pdf -o document.md --tier standard
```

需要 Torch 或完整加速时，按[扩展模块说明](https://opendatalab.github.io/MinerU/quick_start/extension_modules/)安装对应 extra，不把旧版 `magic-pdf` 命令混入新版流程。

[dots.mocr](https://github.com/rednote-hilab/dots.mocr) 是 dots.ocr 的当前项目名。其 vLLM 路径适合已有兼容 GPU 的环境；模型目录名不能含点，页级并发也不等于 GPU batch。

```bash
git clone https://github.com/rednote-hilab/dots.mocr.git
cd dots.mocr
pip install -e .
python3 tools/download_model.py

vllm serve rednote-hilab/dots.mocr \
  --tensor-parallel-size 1 \
  --chat-template-content-format string \
  --trust-remote-code

# 另一个终端
python3 dots_mocr/parser.py ./document.pdf --num_thread 4
```

vLLM、PyTorch 与 CUDA 版本必须按官方当前矩阵核对。没有兼容环境时，不为了一篇文档盲目升级整台机器；传统 OCR 或 MinerU 基础路径更容易形成可回退的起点。

## 用同一组页面验收

固定一组清晰文本、旋转或弯曲扫描、含行内与独立公式的论文，以及有线和无线、跨页或合并单元格表格。记录页数、DPI、是否只含扫描图，并保存模型版本、依赖锁、精度、设备与命令。

| 设备与精度 | 样本页数 | 模型加载耗时 | 稳态总耗时 | 页/秒 | 峰值 RAM/VRAM | 人工复核结果 |
| --- | --- | --- | --- | --- | --- | --- |
| 待本机实测补充 | 待本机实测补充 | 待本机实测补充 | 待本机实测补充 | 待本机实测补充 | 待本机实测补充 | 待本机实测补充 |
{: tabindex="0" aria-label="OCR 本机性能待实测表，窄屏可横向滚动"}

首次下载与 warm-up 不计入稳态耗时，模型加载单独记录。正文检查文字与阅读顺序，公式检查 LaTeX 是否可编译及语义是否一致，表格检查结构、单元格和合并关系；不能只看字符错误率。

1. 原样保留 PDF 与页图，输出 Markdown、JSON 和中间结果到独立目录。
2. 逐页对照遗漏、重复、页序与阅读顺序，公式和表格至少抽样人工复核。
3. 把修正后的文本写回开放格式，不让任何专有中间文件成为唯一副本。
4. 复制原始 PDF、输出和配置到另一目录，确认不依赖原程序缓存仍可阅读与继续处理。

本地服务只监听需要的地址，模型缓存位置与遥测行为单独确认。长 PDF 要控制 DPI、并发和输出 token；官方多页支持不等于无限上下文。

## 用公开榜单缩小选型

[/benchmarks/#ocr](/benchmarks/#ocr) 汇总 OmniDocBench v1.6 与 OCRBench v2 两项公开权威基准，并标出各模型的参数量与本地保守内存估算。OmniDocBench 侧重文本编辑距离、表格 TEDS 与公式 CDM 的端到端综合文档解析，OCRBench v2 反映多模态模型的综合识别与理解能力（缺测项以 `—` 诚实留空）。榜单用于缩小候选范围，不代替本机样本与人工验收。
