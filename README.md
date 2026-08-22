# CAD Datasets Index

> 开源 CAD 数据集索引与下载指南  
> GitHub 仓库：https://github.com/kaider22/CAD-Datasets-Index  
> 最后更新：2026-08-22

---

## 一、Computer-Use GUI Agent 专用（最核心）

### 1. Markov CAD 1000 Hours ⭐ 强烈推荐
- **HuggingFace：** https://huggingface.co/datasets/markov-ai/cad-1000-hours
- **X/Twitter：** @DevvMandal
- **规模：** 1,021.64 小时 / 597 个工作流 / 256.6 GiB
- **软件覆盖：**
  | 软件 | 工作流数 | 时长(h) |
  |------|---------|---------|
  | AutoCAD | 238 | 501.99 |
  | SOLIDWORKS | 149 | 209.04 |
  | SketchUp | 49 | 142.93 |
  | CATIA | 45 | 53.60 |
  | Revit Architecture | 15 | 51.78 |
  | Siemens NX | 88 | 42.63 |
  | Revit Structure | 3 | 9.11 |
  | STAAD.Pro | 6 | 6.54 |
  | V-Ray | 3 | 3.04 |
  | D5 Render | 1 | 0.98 |
- **每个工作流包含：** 屏幕录制(30fps)、键鼠事件、逐帧时间戳、旁白、任务描述、评分标准、输入/输出文件
- **用途：** CAD GUI Agent 训练、Computer-Use 评测基准
- **注意：** 数据量最大，建议先不下，确认需求后再下载

### 2. Markov Computer-Use Large
- **HuggingFace：** https://huggingface.co/datasets/markov-ai/computer-use-large
- **规模：** 48,478 个视频 / ~12,300 小时 / 152 GiB
- **软件覆盖：** Blender / Salesforce / AutoCAD / Photoshop / Excel / VS Code
- **许可：** CC-BY-4.0
- **用途：** Computer-Use Agent 通用训练数据

### 3. AutoCAD Bench (Markov)
- **配套基准：** 50 个 AutoCAD 任务，在隔离会话中评估 Agent
- **评估方式：** 生成 DWG 文件后自动评分

---

## 二、参数化 CAD 建模数据集

### 4. WHUCAD（武汉大学 · 何发智教授团队）⭐ 国内团队
- **2D 草图（HPSketch）：** https://github.com/fazhihe/HPSketch
  - 151,984 图元 / 377,623 轮廓 / 29 类草图特征操作
- **3D 实体建模（WHUCAD）：** https://github.com/fazhihe/WHUCAD
  - 146,066 高级 CAD 模型向量数据
  - 特征操作类型是现有代表性参数的 4 倍
- **论文：** 2025 CAD 期刊 / ICAE 期刊
- **AI 基座工具：** 免费提供，支持对接主流 CAD 工业软件
- **用途：** 参数化 CAD 生成、国产工业软件 AI 替代研究

### 5. cad-gen-freecad（gNucleus AI）
- **HuggingFace：** https://huggingface.co/datasets/gnucleus-ai/cad-gen-freecad
- **格式：** FreeCAD 原生 .FCStd（保留完整特征历史：Pad/Pocket/Loft/Sweep/Pattern）
- **特点：** 参数化而非死几何，适合 RL 训练和自动评估
- **用途：** CAD Agent 训练、参数化建模生成

### 6. CADFS（CVPR 2026）
- **官网：** https://voyleg.github.io/cadfs/
- **规模：** 450,000 个真实 CAD 模型
- **表示：** FeatureScript 格式
- **操作类型：** 15 种建模操作
- **用途：** VLM 微调、文本条件 CAD 生成

---

## 三、多模态 / 跨模态 CAD 数据集

### 7. MM-CAD（IIT Madras · SGP 2026）
- **GitHub：** https://github.com/exanos/MMCAD
- **MM-CAD:A：** 33,816 个模型
  - 等轴测渲染（3视角）/ 点云 / 手绘草图 / 文本描述
  - 80:10:10 训练/验证/测试分割
- **MM-CAD:B：** 192,626 个模型（来自 ABC 语料库）
  - 构建序列文本描述 / 多视角图像 / 分层应用分类
- **用途：** text/sketch/image → B-Rep 多模态检索
- **许可：** CC BY-NC 4.0

### 8. Seek-CAD（ICLR 2026）
- **GitHub：** https://github.com/Sunny-Hack/Seek-CAD
- **规模：** ~40,000 个 CAD 模型（JSON 格式）
- **操作类型：** 草图、拉伸、旋转、圆角、倒角、抽壳
- **高级操作占比：** ~70%
- **附带：** 23,313 对 Text-SSR 文本描述
- **下载：** https://drive.google.com/file/d/1kO2wNm_JDBZfhgvsVqKSOWU_h2EbACGV/view

---

## 四、GUI 交互视频数据集

### 9. VIDEOCAD（NeurIPS 2026）
- **arxiv：** https://arxiv.org/abs/2505.24838
- **规模：** 41,005 个标注视频
- **来源：** Onshape（浏览器端 CAD）界面操作录制
- **标注：** 低层 UI 操作 + 高层建模操作双重时间戳
- **配套：** VIDEOCADFORMER 模型

---

## 五、GUI Agent 通用数据集

### 10. AgentNet / OpenCUA（NeurIPS 2025 Spotlight）
- **HuggingFace：** https://huggingface.co/datasets/xlangai/AgentNet
- **GitHub：** https://github.com/xlang-ai/OpenCUA
- **规模：** 22,625 条轨迹 / 平均 18.6 步 / 140+ 应用 / 190+ 网站
- **特点：** 每步含反思性长链式思考（CoT）
- **平台：** Windows ~12K / macOS ~5K / Ubuntu ~5K

### 11. OSWorld（NeurIPS 2024）
- **GitHub：** https://github.com/xlang-ai/OSWorld
- **规模：** 369 个计算机任务
- **特点：** 执行级评估（非人工标注），人类完成率 72.36% vs 模型 12.24%
- **衍生版：** OSWorld-Verified（2025年7月）

---

## 快速下载脚本

```bash
# 安装依赖
pip install huggingface_hub

# 下载 Markov CAD 1000h（约 256GB，耗时较长）
huggingface-cli download markov-ai/cad-1000-hours \
  --repo-type dataset --local-dir ~/Datasets/CAD/markov-cad-1000h

# 下载 computer-use-large（约 152GB）
huggingface-cli download markov-ai/computer-use-large \
  --repo-type dataset --local-dir ~/Datasets/GUI/computer-use-large

# 下载 AgentNet
huggingface-cli download xlangai/AgentNet \
  --repo-type dataset --local-dir ~/Datasets/GUI/agentnet

# 下载 WHUCAD
git clone https://github.com/fazhihe/HPSketch ~/Datasets/CAD/whucad-hpsketch
git clone https://github.com/fazhihe/WHUCAD ~/Datasets/CAD/whucad-3d
```

---

## 存储空间估算

| 数据集 | 大小 | 优先级 |
|--------|------|--------|
| Markov CAD 1000h | 256 GB | ⭐⭐⭐ 最高 |
| computer-use-large | 152 GB | ⭐⭐ 高 |
| MM-CAD | ~50 GB | ⭐⭐ 中 |
| CADFS | ~100 GB | ⭐ 中 |
| Seek-CAD | ~5 GB | ⭐ 低 |
| cad-gen-freecad | ~2 GB | ⭐ 低 |
| AgentNet | ~10 GB | ⭐⭐ 中 |
| VIDEOCAD | ~20 GB | ⭐ 低 |

---

## 更新日志

- **2026-08-22** 初始版本，收录 11 个主流开源 CAD 数据集  
- **2026-08-22** 上传至 GitHub，建立索引仓库，方便随时调用
