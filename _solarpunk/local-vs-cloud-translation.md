---
title: "本地 vs 云端翻译实践与对比"
category: "翻译实践"
pillar: "分层智能"
status: "可复现指南 · 待本机实测"
order: 1
benchmark_tab: "llm"
summary: "对比本地模型与云端 API 在术语一致性、隐私和重复任务成本上的真实边界。提供可复现命令与核对流程，个人实测数据留待补充。"
highlights:
  - "按隐私、术语和成本选择运行档位"
  - "同一输入集同时检查忠实度、格式与人工修订成本"
  - "模型、量化、版本和原始响应均可复核"
---
先决定哪些内容可以出本机，再按任务选择翻译路线，而不是把本地或云端设成唯一正确答案。本指南比较本地与云端翻译，给出日常文本、技术文档和字幕的可复现流程，个人实测数据全部待补；最终路线要在自己的输入集上验证。

## 本地与云端如何分工

本地的主要确定性是数据边界和可固定环境，云端的主要确定性是托管能力与运维外包。两者都不能省掉抽审，也都可能发生漏译、误译和术语漂移。

| 场景 | 更适合本地的情况 | 更适合云端的情况 | 共同验收重点 |
| --- | --- | --- | --- |
| 日常文本 | 日记、私信、未公开稿件不宜上传；需要离线或高频批处理 | 内容非敏感、调用偶发；希望开箱即用，不维护模型 | 人名、数字与语气；漏译和术语一致性 |
| 技术文档 | 私有代码与内部文档；需要固定模型、提示词和离线流水线 | 已获上传授权；需要托管术语表、格式保留或弹性能力 | 代码、标签、路径、版本号和链接不被改写 |
| 字幕 | 原始音视频不宜上传；希望分别控制 ASR、翻译与时间轴 | 音视频可上传；希望减少 ASR 运维 | 分开统计听写与翻译错误；序号和时间轴不变 |
{: tabindex="0" aria-label="本地与云端翻译的场景分工，窄屏可横向滚动"}

敏感内容应留在本地。采用“本地 ASR → 脱敏文本 → 云端 MT”的混合路线时，音频本身仍不离开设备；如果音频敏感，就不能把云端 ASR 称为隐私方案。法律、医疗和安全操作等高风险文本始终需要人工复核。

云端能力也要按具体服务核验，而不是假定所有 API 相同。[DeepL 文本接口](https://developers.deepl.com/api-reference/translate/request-translation)支持术语表、标签处理和上下文参数，[文档接口](https://developers.deepl.com/docs/translate/overview)支持部分办公与网页格式；[Google Cloud Translation Advanced](https://docs.cloud.google.com/translate/docs/advanced/glossary)提供术语表。上传范围、费用、数据条款和上下文是否真正跨段生效，都应在测试日记录。

模型与现有公开数据可先查[通用与端侧大模型子榜](/benchmarks/#llm)。榜单是选型起点，不替代本指南中的同输入集验收。

## 模型选型与硬件门槛

### 三种不同定位的候选

| 模型 | 已核验的边界 | 建议位置 |
| --- | --- | --- |
| [Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B) / [Ollama qwen3:8b](https://ollama.com/library/qwen3) | Apache-2.0，8.2B 参数，原生 32768 context，支持 100+ 语言；Ollama 标签是 Q4_K_M 量化包 | 本地中英互译和技术文本的默认起点；量化包不能等同原始全精度模型 |
| [NLLB-200-distilled-1.3B](https://huggingface.co/facebook/nllb-200-distilled-1.3B) | 200 语言，CC-BY-NC-4.0；官方卡面向研究和单句翻译，不发布用于生产部署或文档翻译 | 低资源语言研究对照，不作为商业生产默认项 |
| [MADLAD-400-3B-MT](https://huggingface.co/google/madlad400-3b-mt) | 400+ 语言，Apache-2.0；模型卡声明研究用途，未评估生产部署 | 广语种研究备选，不保证专业领域表现 |
{: tabindex="0" aria-label="翻译模型选型与限制，窄屏可横向滚动"}

MADLAD 的 Hugging Face 权重与卡片由第三方转换和撰写，[原始研究仓库](https://github.com/google-research/google-research/tree/master/madlad_400)才是研究来源。引用时不要把两者混为同一发布方。

### 内存是预算，不是一个下载数字

Ollama 页面上的 5.2GB 是 `qwen3:8b` 模型下载大小，不是官方最低 RAM 或显存。本文没有一套流水线的官方统一最低配置；可用以下估算开始试验：

```text
可用内存 ≈ 量化权重 + KV cache（随上下文和并发增加）
         + 运行时 + 音频模型 + 操作系统余量
```

内存紧张时先用 `qwen3:1.7b` 或 `qwen3:4b` 做 smoke test，再逐级增加，记录峰值内存和是否发生交换。字幕流程中的 ASR 与 LLM 若同时常驻，必须合并预算。[whisper.cpp 官方模型表](https://github.com/ggml-org/whisper.cpp/tree/v1.9.6)给出的内存约为 tiny 273MB、base 388MB、small 852MB、medium 2.1GB、large 3.9GB；这不是整套系统的总需求。

## 可复现的本地文本翻译

以下命令于 2026-12-10 对照 Ollama 0.40.21 及当时官方文档核验。Linux 可固定安装版本，macOS Homebrew 包会随仓库更新，因此要记录实际版本、模型 ID 和原始响应。

```bash
# Linux：固定版本安装
curl -fsSL https://ollama.com/install.sh | OLLAMA_VERSION=0.40.21 sh

# macOS：官方 Homebrew 安装方式
brew install --cask ollama-app
open -a Ollama

# 若桌面程序或 systemd 尚未启动服务，在另一终端运行
ollama serve

# 记录环境、下载模型并保存模型 ID；tag 可能更新
ollama -v
ollama pull qwen3:8b
ollama ls
ollama run qwen3:8b "/no_think 将下面英文翻成简体中文，只输出译文：The cache expires after ten minutes."
```

调用本机 [Chat API](https://docs.ollama.com/api/chat)时不需要云 API Key。下面的提示词只是固定基线，不代表对所有文体最佳：

```bash
curl -s http://127.0.0.1:11434/api/chat \
  -H 'Content-Type: application/json' \
  -d '{
    "model": "qwen3:8b",
    "stream": false,
    "think": false,
    "messages": [
      {
        "role": "system",
        "content": "你是技术翻译。将英文译为简体中文，只输出译文。保留代码、命令、路径、URL、数字和 Markdown 标记，不要解释。"
      },
      {
        "role": "user",
        "content": "The cache expires after ten minutes. Run `bundle exec jekyll build`."
      }
    ],
    "options": {
      "temperature": 0.7,
      "top_p": 0.8,
      "top_k": 20,
      "min_p": 0
    }
  }'
```

`think:false` 是 Ollama 当前 API 字段，可用 `/api/show` 检查模型能力；非思考采样值来自 Qwen 官方模型卡。保留响应中的 `total_duration`、`load_duration`、`eval_count` 和 `eval_duration`，再按 API 文档把纳秒换成报告单位。不要预先填速度结论，也不要承诺固定版本和参数能跨硬件逐字一致。

## 字幕：先听写，再只翻译正文

以下以 [whisper.cpp v1.9.6](https://github.com/ggml-org/whisper.cpp/tree/v1.9.6) 为基线，示例输入为英语、输出为中文字幕。ASR 阶段不要加 `--translate`，因为该选项只能译成英语；先生成英语 SRT，再翻译正文。

```bash
git clone https://github.com/ggml-org/whisper.cpp.git
cd whisper.cpp
git checkout v1.9.6
cmake -B build
cmake --build build -j --config Release
sh ./models/download-ggml-model.sh small

# 统一转换为 16 kHz、单声道、16-bit PCM WAV
ffmpeg -i ../input.mp4 -ar 16000 -ac 1 -c:a pcm_s16le ../input.wav

# 已知源语言时显式固定 -l en，输出 ../input.en.srt
./build/bin/whisper-cli \
  -m models/ggml-small.bin \
  -f ../input.wav \
  -l en \
  -osrt \
  -of ../input.en
```

随后把 SRT 解析为“序号／起止时间／正文”，只把正文逐条送入上面的 Ollama 请求，按原顺序重组。程序校验条数、序号和时间戳完全未变，再人工处理断句、字幕长度和跨句上下文。不要把整个 SRT 当普通段落让模型重写。

音乐、噪声和静音可能引发幻觉，[VAD 与固定语言](https://github.com/ggml-org/whisper.cpp/blob/v1.9.6/examples/cli/README.md)只能缓解，不能替代校对。stable-ts 可作为字幕对齐备选，但其[官方仓库](https://github.com/jianfch/stable-ts)已注明开发无限期暂停，不宜成为新流水线的唯一主路径。

## 用同一批输入验收

测试前固定输入集、语言对、分段、提示词或术语表、模型与量化、软件版本、硬件、输入长度、并发和云端服务日期。冷启动与热运行分开，云端总时延包含网络，字幕把 ASR 与 MT 分开记录。

| 场景与路线 | 忠实度 | 流畅度 | 术语/数字/代码/标签通过率 | 严重漏译/幻觉数 | 冷启动总时延 | 热运行 P50/P95 | 峰值内存 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 日常文本／本地 | 待本机实测补充 | 待本机实测补充 | 待本机实测补充 | 待本机实测补充 | 待本机实测补充 | 待本机实测补充 | 待本机实测补充 |
| 日常文本／云端 | 待本机实测补充 | 待本机实测补充 | 待本机实测补充 | 待本机实测补充 | 待本机实测补充 | 待本机实测补充 | 不适用／未观测 |
| 技术文档／本地 | 待本机实测补充 | 待本机实测补充 | 待本机实测补充 | 待本机实测补充 | 待本机实测补充 | 待本机实测补充 | 待本机实测补充 |
| 技术文档／云端 | 待本机实测补充 | 待本机实测补充 | 待本机实测补充 | 待本机实测补充 | 待本机实测补充 | 待本机实测补充 | 不适用／未观测 |
| 字幕／本地 ASR＋本地 MT | 待本机实测补充 | 待本机实测补充 | 待本机实测补充 | 待本机实测补充 | 待本机实测补充 | 待本机实测补充 | 待本机实测补充 |
| 字幕／云端 ASR＋云端 MT | 待本机实测补充 | 待本机实测补充 | 待本机实测补充 | 待本机实测补充 | 待本机实测补充 | 待本机实测补充 | 不适用／未观测 |
{: tabindex="0" aria-label="翻译质量与延迟待实测表，窄屏可横向滚动"}

字幕另记 `ASR WER（有参考转写时）＝待本机实测补充`、`时间轴/条数保持率＝待本机实测补充` 和 `每条字幕人工修订数＝待本机实测补充`。没有参考转写就不填 WER。忠实度和流畅度应采用预先写明的评分规则，并由不知道路线标签的人抽审，避免只挑成功示例。

## 迁移与复核清单

- ☐ 原文、译文、模型 ID、量化、软件版本、完整提示词和原始响应一并保存。
- ☐ 日常文本逐段核对漏译、人名、数字和语气；技术文档自动比较代码、标签、路径、URL 与版本号。
- ☐ 字幕分别统计 ASR 和翻译错误，程序验证序号与时间轴，人工检查长度、断句和上下文。
- ☐ 本地路线断网复测；云端路线记录上传范围、费用、服务日期与失败重试。
- ☐ 冷启动、热运行 P50/P95、峰值内存和人工修订成本均保留，不用单条示例代表整体质量。

本文命令还对照了 whisper.cpp v1.9.6、stable-ts 2.19.1 及当时官方文档。Ollama 模型 tag、安装脚本、API 字段、Whisper 模型文件和云端接口都可能变化；发布实测前应复查官方 release 和弃用公告。OpenAI 当前[文件转写指南](https://developers.openai.com/api/docs/guides/speech-to-text)与旧音频翻译端点也不能混写为任意目标语言的长期字幕方案。
