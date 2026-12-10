---
title: "本地知识库 + 本地嵌入向量模型搭建与选型"
category: "本地知识库"
pillar: "数字自决权"
status: "可复现指南 · 待本机实测"
order: 2
benchmark_tab: "embedding"
summary: "以 Markdown 为原始资料，用本地嵌入模型建立可删除、可重建的私有检索索引。给出中文模型选型、离线路径与迁移验收，个人实测数据留待补充。"
highlights:
  - "Markdown 原始资料与向量索引分层保存"
  - "模型、代码、索引和离线依赖装进可迁移目录"
  - "查询指令、向量维度、原文哈希与检索结果可审计"
---
个人知识库不应只剩下一组无法阅读的向量，原始资料与索引分开保存。本指南从 Markdown 原件搭建本地知识库，用本地嵌入模型完成检索；向量矩阵、索引和 chunks 元数据都是可删除、可重建的派生物，个人实测数据待补。

## 先选模型，再固定数据契约

默认起点是 `BAAI/bge-small-zh-v1.5 + Sentence Transformers + NumPy 精确检索`：中文专用、512 维、权重较小，NumPy 暴力检索少一个原生依赖，也没有近似索引的召回参数。文档量增大后再加 FAISS；`IndexFlatIP` 仍是精确内积检索，不等于必须上近似索引。

| 模型 | 向量维度 / 模型卡上下文上限 | 权重文件大小（十进制 MB） | 输入规则与位置 |
| --- | ---: | ---: | --- |
| [BGE-small-zh-v1.5](https://huggingface.co/BAAI/bge-small-zh-v1.5) | 512 / 512 tokens | 95.8 | 中文短查询加检索指令，段落不加；默认起点，MIT |
| [BGE-base-zh-v1.5](https://huggingface.co/BAAI/bge-base-zh-v1.5) | 768 / 512 tokens | 409.1 | 有自有中文问题集后再比较，不凭参数多寡断言更好 |
| [BGE-large-zh-v1.5](https://huggingface.co/BAAI/bge-large-zh-v1.5) | 1024 / 512 tokens | 1302.2 | 更重的候选，必须实测内存与延迟 |
| [BGE-M3](https://huggingface.co/BAAI/bge-m3) | 1024 / 8192 tokens | 2271.1 | 多语言、长上下文候选；只取 dense 向量不会自动获得 sparse/multi-vector 能力 |
| [multilingual-e5-small](https://huggingface.co/intfloat/multilingual-e5-small) | 384 / 512 tokens | 470.6 | 所有查询加 `query: `，所有段落加 `passage: `；中英混合候选 |
{: tabindex="0" aria-label="本地嵌入模型选型与输入规则，窄屏可横向滚动"}

BGE 短查询到段落检索的查询指令是 `为这个句子生成表示以用于检索相关文章：`；它来自 [FlagEmbedding 官方说明](https://github.com/FlagOpen/FlagEmbedding/tree/master/FlagEmbedding/abc/inference)。对称句对相似度不是同一任务，应重新核对是否加指令。E5 漏掉前缀会使模型卡所述性能退化，不能只改模型名而沿用旧索引。

公开检索分数可先查[向量嵌入子榜](/benchmarks/#embedding)。榜单用于发现候选，最终选择仍由自己的中文问题集、原文和硬件决定。

### 硬件门槛只做显式估算

这些模型卡没有统一的最低内存。以下是 **CPU、FP32、小 batch（1–8）、中小规模索引** 的工程估算起点，不是官方最低要求或运行保证，并需给操作系统留余量。

| 模型 | 仅权重约值 | 建议整机物理内存试验起点（本文估算） |
| --- | ---: | ---: |
| BGE small | 95.8 MB | 4 GB 可尝试，8 GB 更从容 |
| BGE base | 409.1 MB | 8 GB |
| multilingual-e5-small | 470.6 MB | 8 GB |
| BGE large | 1302.2 MB | 16 GB；小 batch 再尝试更低配置 |
| BGE-M3 | 2271.1 MB | 16 GB 起测；长文本、大批量需更多余量 |
{: tabindex="0" aria-label="嵌入模型内存工程估算，窄屏可横向滚动"}

实际峰值还包括 Python、PyTorch、Transformers、tokenizer、batch 激活、向量矩阵和操作系统。FP32 向量矩阵可按 `N × d × 4 bytes` 估算：10,000 条、512 维约为 19.5 MiB，但这只是向量数据，不是进程总内存。内存紧张时先减小 `batch_size`。

## 建立可迁移目录

核验时使用 Python 3.12、`sentence-transformers==6.3.0` 和 `numpy==2.5.5` 作为基线。首次联网取得模型和依赖，此后从项目内路径加载，不调用云端 Embedding API。

```bash
mkdir local-kb && cd local-kb
mkdir -p docs models index
python3.12 -m venv .venv
.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install sentence-transformers==6.3.0 numpy==2.5.5
.venv/bin/python -m pip freeze > requirements-lock.txt
```

`requirements-lock.txt` 固定实际解析出的完整依赖，而不只固定顶层包。把 UTF-8 Markdown 原件放进 `docs/`。以下脚本通过 [snapshot_download](https://huggingface.co/docs/huggingface_hub/package_reference/file_download#huggingface_hub.snapshot_download) 把固定 commit 下载到项目内，而不是依赖隐藏缓存。

```python
# download_model.py
from huggingface_hub import snapshot_download

snapshot_download(
    repo_id="BAAI/bge-small-zh-v1.5",
    revision="7999e1d3359715c523056ef9478215996d62a620",
    local_dir="models/bge-small-zh-v1.5",
)
```

```bash
.venv/bin/python download_model.py
```

## 从 Markdown 重建 NumPy 索引

下面的 `build_index.py` 记录原文 SHA-256、模型 commit、查询指令、维度和归一化状态。它故意使用全文重建，让派生索引始终可以删除后重做。

```python
import hashlib
import json
import os
import re
from pathlib import Path

os.environ["HF_HUB_OFFLINE"] = "1"
os.environ["TRANSFORMERS_OFFLINE"] = "1"

import numpy as np
from sentence_transformers import SentenceTransformer

ROOT = Path(__file__).resolve().parent
DOCS = ROOT / "docs"
OUT = ROOT / "index"
MODEL_ID = "BAAI/bge-small-zh-v1.5"
REVISION = "7999e1d3359715c523056ef9478215996d62a620"
MODEL_PATH = ROOT / "models/bge-small-zh-v1.5"


def chunk_text(text, max_chars=500):
    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
    chunks, current = [], ""
    for paragraph in paragraphs:
        while len(paragraph) > max_chars:
            if current:
                chunks.append(current)
                current = ""
            chunks.append(paragraph[:max_chars])
            paragraph = paragraph[max_chars:]
        candidate = f"{current}\n\n{paragraph}" if current else paragraph
        if len(candidate) <= max_chars:
            current = candidate
        else:
            if current:
                chunks.append(current)
            current = paragraph
    if current:
        chunks.append(current)
    return chunks


model = SentenceTransformer(str(MODEL_PATH), device="cpu", local_files_only=True)
records, texts, source_hashes = [], [], {}
for path in sorted(DOCS.rglob("*.md")):
    raw = path.read_bytes()
    relative = path.relative_to(ROOT).as_posix()
    source_hashes[relative] = hashlib.sha256(raw).hexdigest()
    for number, text in enumerate(chunk_text(raw.decode("utf-8"))):
        records.append({"path": relative, "chunk": number, "text": text})
        texts.append(text)  # BGE 查询到段落检索：段落不加查询指令

if not texts:
    raise SystemExit("docs/ 中没有可索引的 Markdown 正文")

matrix = model.encode(
    texts,
    batch_size=8,
    show_progress_bar=True,
    convert_to_numpy=True,
    normalize_embeddings=True,
).astype("float32", copy=False)
OUT.mkdir(exist_ok=True)
np.save(OUT / "vectors.npy", matrix, allow_pickle=False)
with (OUT / "chunks.jsonl").open("w", encoding="utf-8") as handle:
    for record in records:
        handle.write(json.dumps(record, ensure_ascii=False) + "\n")

manifest = {
    "model_id": MODEL_ID,
    "model_revision": REVISION,
    "model_path": "models/bge-small-zh-v1.5",
    "query_instruction": "为这个句子生成表示以用于检索相关文章：",
    "dimension": int(matrix.shape[1]),
    "dtype": "float32",
    "normalized": True,
    "chunk_count": len(records),
    "source_sha256": source_hashes,
}
(OUT / "manifest.json").write_text(
    json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
)
print(f"已写入 {len(records)} 个片段，维度 {matrix.shape[1]}")
```

字符切块只是少依赖基线，不等于 500 字符永远少于 512 tokens；代码、英文和异常长段仍可能截断，应在自有语料上检查。相同模型 commit、依赖和原文有助于复现，但不要承诺跨硬件或数值后端的向量逐字节一致。

## 模型加载后，一次矩阵乘法完成查询

`search.py` 从 manifest 恢复模型路径和查询指令。两侧向量均已 L2 归一化，因此点积就是余弦相似度。

```python
import argparse
import json
import os
from pathlib import Path

os.environ["HF_HUB_OFFLINE"] = "1"
os.environ["TRANSFORMERS_OFFLINE"] = "1"

import numpy as np
from sentence_transformers import SentenceTransformer

ROOT = Path(__file__).resolve().parent
INDEX = ROOT / "index"
parser = argparse.ArgumentParser()
parser.add_argument("query")
parser.add_argument("--top-k", type=int, default=5)
args = parser.parse_args()

manifest = json.loads((INDEX / "manifest.json").read_text(encoding="utf-8"))
records = [
    json.loads(line)
    for line in (INDEX / "chunks.jsonl").read_text(encoding="utf-8").splitlines()
]
matrix = np.load(INDEX / "vectors.npy", allow_pickle=False)
if matrix.shape != (len(records), manifest["dimension"]):
    raise SystemExit("索引形状与元数据不一致，请重新运行 build_index.py")

model = SentenceTransformer(
    str(ROOT / manifest["model_path"]), device="cpu", local_files_only=True
)
query = manifest["query_instruction"] + args.query
vector = model.encode(
    [query],
    convert_to_numpy=True,
    normalize_embeddings=True,
    show_progress_bar=False,
).astype("float32", copy=False)
scores = matrix @ vector[0]
k = min(args.top_k, len(records))
for rank, i in enumerate(np.argsort(-scores, kind="stable")[:k], 1):
    record = records[int(i)]
    excerpt = record["text"].replace("\n", " ")
    print(f"{rank}. score={scores[i]:.4f} {record['path']}#chunk-{record['chunk']}")
    print(excerpt)
```

```bash
.venv/bin/python build_index.py
.venv/bin/python search.py "如何把知识库迁移到另一台电脑？" --top-k 5
```

若改用 E5 small，建索引文本必须变为 `"passage: " + text`，查询必须变为 `"query: " + args.query`，同时更换本地模型、commit 和 manifest；不能混用旧索引。

### 文档增多后再加 FAISS

可选安装 `faiss-cpu==1.16.1` 并重新冻结完整依赖。[Faiss 官方 Wiki](https://github.com/facebookresearch/faiss/wiki/Getting-started)中的 `IndexFlatIP` 与归一化 float32 向量相配，仍是精确内积检索：

```python
import faiss

index = faiss.IndexFlatIP(matrix.shape[1])
index.add(matrix)  # matrix 形状为 (N, d)，已归一化
faiss.write_index(index, "index/index.faiss")

index = faiss.read_index("index/index.faiss")
scores, ids = index.search(vector, min(args.top_k, index.ntotal))
for score, i in zip(scores[0], ids[0]):
    if i >= 0:  # 结果不足时 Faiss 可能返回 -1
        print(float(score), records[int(i)])
```

## 直接拷走目录，而不是导出私有数据库

建议最终目录如下。`docs/` 是知识事实源，`index/` 可以删除；模型、代码、完整锁文件和同平台 wheelhouse 随目录迁移。

```text
local-kb/
├── docs/                       # UTF-8 Markdown 原件
├── models/bge-small-zh-v1.5/   # 完整本地模型，不依赖 ~/.cache
├── index/                      # vectors.npy、chunks.jsonl、manifest.json
├── download_model.py
├── build_index.py
├── search.py
├── requirements-lock.txt
└── wheelhouse/                 # 为目标平台准备的 wheels
```

在联网机器准备 wheelhouse：

```bash
.venv/bin/python -m pip download --dest wheelhouse -r requirements-lock.txt
```

复制整个 `local-kb/` 后，在相同操作系统、CPU 架构及兼容 Python 3.12 的目标环境执行：

```bash
cd local-kb
python3.12 -m venv .venv
.venv/bin/python -m pip install --no-index --find-links=wheelhouse -r requirements-lock.txt
HF_HOME="$PWD/.hf-home" HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 \
  .venv/bin/python search.py "离线迁移是否成功？"
```

### 数字自决权验收

- ☐ 所有原件仍是可直接阅读和编辑的 `.md`，没有只存向量或私有数据库。
- ☐ 模型、代码、索引、manifest、完整依赖锁和同平台 wheelhouse 均在目录内。
- ☐ 模型使用项目相对路径；把 `HF_HOME` 指向新的空目录后仍能查询，证明未偷用旧缓存。
- ☐ 断网后查询成功；删除或改名项目内模型目录会明确失败，而不是联网补下载。
- ☐ 修改 Markdown 后重建索引，manifest 中的 chunk 数、维度和原文 SHA-256 随之更新。
- ☐ 在另一目录或兼容机器重建并检索，结果能回到原始文件路径和 chunk。
- ☐ wheelhouse 按目标平台分别制作；Apple Silicon、Intel、Linux 和 Windows 不混称通用。
- ☐ 不搬移 `.venv`：其中可能有绝对路径和平台二进制；迁移 wheelhouse，在目标机重建环境。
- ☐ 若要求完全干净的裸机可运行，还需交付兼容 Python 运行时；上述方案把 Python 3.12 列为前置条件。

## 检索质量与延迟都要实测

先用一小组有标准答案的真实问题比较召回，再在同一台机器上测内存和延迟。冷启动含模型加载，热查询编码、纯向量检索与端到端查询分开；同时记录 CPU、内存、线程数、batch、文档和 chunk 数、维度及 top-k。

| 模型 | 检索后端 | chunk 数 | 冷启动 p50/p95 | 热查询编码 p50/p95 | 纯向量检索 p50/p95 | 端到端热查询 p50/p95 |
| --- | --- | ---: | --- | --- | --- | --- |
| BGE small | NumPy exact | 待本机实测补充 | 待本机实测补充 | 待本机实测补充 | 待本机实测补充 | 待本机实测补充 |
| BGE small | FAISS IndexFlatIP | 待本机实测补充 | 待本机实测补充 | 待本机实测补充 | 待本机实测补充 | 待本机实测补充 |
| BGE base / M3（可选） | NumPy / FAISS | 待本机实测补充 | 待本机实测补充 | 待本机实测补充 | 待本机实测补充 | 待本机实测补充 |
{: tabindex="0" aria-label="知识库检索性能待实测表，窄屏可横向滚动"}

没有实测前，不宣称某模型更快或更准，也不把 C-MTEB 分数、模型大小或别人机器上的数字写成本机延迟。模型和向量之外，最终验收始终是：能否回到一份可读原文，能否解释这次检索，能否把全部工作带走。
