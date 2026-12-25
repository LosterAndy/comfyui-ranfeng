# 染风 · Ranfeng

一套基于 Krea 2 Turbo FP8 的 ComfyUI 纯文生图厚涂油画插画工作流。主打**焦区精微油画罩染 + 外围豪放平头刷厚涂**的古典虚实节奏，通过**非对称两段采样**让人物脸部与衣料、背景融在同一个油画图层里，兼顾细腻度与艺术笔触，避免面部斑点与“网红磨皮脸”。默认输出 **2560 × 1344**，全程使用 ComfyUI 自带的 25 个节点，无需第三方自定义节点。

![染风示例，斗笠细雨](preview.jpg)

用仓库内默认提示词与首段种子 `707392798` 生成。预览图压缩为 JPEG，实际输出为 PNG。

## 更多示例

以下示例均由同一套工作流纯文生图直出（零参考图），对应提示词全部收录在 `examples/` 目录，可直接用命令行复现。

![染风示例，昆曲水袖](preview_opera.jpg)

**昆曲水袖**：素面真丝水袖与绛红披帛大褶块面，后台强侧光精微罩染，使用 [examples/opera.txt](examples/opera.txt) 与首段种子 `739154286`。

![染风示例，光隙琴声](preview_cellist.jpg)

**光隙琴声**：萨金特式古典油画光影、焦区精微罩染与素丝厚涂，使用 [examples/cellist.txt](examples/cellist.txt) 与首段种子 `905182347`。

![染风示例，风崖白驹](preview_cliff_horse.jpg)

**风崖白驹**：暴风海崖中远景叙事，使用 [examples/cliff_horse.txt](examples/cliff_horse.txt) 与首段种子 `417290853`。

![染风示例，晴空逆光](preview_windsky.jpg)

**晴空逆光**：明朗日光油画肖像，使用 [examples/windsky.txt](examples/windsky.txt) 与首段种子 `561695421`。

## 安装

在 Windows、RTX 4070 Laptop 8 GB、ComfyUI 0.49.0 上实测，单张 2560 × 1344 约 3–3.4 分钟。模型共约 18.9 GiB（20.33 GB），另需 ComfyUI 和出图空间。不同显卡上的运行速度和显存需求可能不同。

1. [下载本仓库 ZIP](https://github.com/LosterAndy/comfyui-ranfeng/archive/refs/heads/main.zip)，解压后进入有 `install.py` 的目录。也可用 Git 克隆。
2. 已有支持 Krea 2 的 ComfyUI 可跳到下一步。新装 Windows NVIDIA 环境可下载 [ComfyUI 0.49.0 便携包](https://github.com/Comfy-Org/ComfyUI/releases/download/v0.49.0/ComfyUI_windows_portable_nvidia.7z)，用 7-Zip 解压。目录说明见 [官方安装指南](https://docs.comfy.org/installation/comfyui_portable_windows)。
3. 在本仓库目录打开 PowerShell。把第一行路径换成自己的便携包根目录，里面应有 `python_embeded` 和 `ComfyUI` 两个子目录。下载前请阅读下方模型来源与使用条件。

```powershell
$Portable = 'D:\AI\ComfyUI_windows_portable'
$Python = Join-Path $Portable 'python_embeded\python.exe'
$Comfy = Join-Path $Portable 'ComfyUI'
& $Python -X utf8 .\install.py $Comfy
```

看到 `9 models verified` 后，双击便携包里的 `run_nvidia_gpu.bat`。如果 ComfyUI 已在运行，刷新模型列表或重启。把 [ranfeng.json](ranfeng.json) 拖入画布，在 **Prompt** 节点里改文字，点击运行。图片默认保存在 `ComfyUI/output`，文件名前缀为 `Ranfeng`。

源码安装的 ComfyUI 可在其 Python 环境中运行以下命令。脚本只用 Python 3.10+ 标准库和系统的 curl。目标目录应当包含 `main.py`。

```bash
python install.py /path/to/ComfyUI
python install.py /path/to/ComfyUI --check
```

### 下载与校验

- [models.json](models.json) 列出 9 个文件的地址、字节数、SHA-256 和相对 `ComfyUI/models` 的目标路径。手动下载时，**使用 path 字段中的文件名**。前三项油画 LoRA 的上游文件名分别为 `DR 17.safetensors`、`ABFIG3 07.safetensors` 和 `Yum1ngL1.safetensors`。
- 脚本优先直连，失败后使用 curl 的默认网络配置。需要代理时可在当前终端设置 `HTTPS_PROXY`。断线后重新运行即可续传，`--check` 只校验本地文件。
- 同名文件校验失败时脚本会保留原文件并报错。检查版本，移走不匹配的文件后重试。若服务器不支持续传，移走对应的 `.part` 再从头下载。
- 如果来源要求授权或链接失效，可从作者页取得同版本文件，按清单放置再运行校验。不要把访问令牌写进仓库。

## 用命令行出图

先启动本机 ComfyUI。命令行使用 [api.json](api.json)，无需在网页里导入。默认连接 `127.0.0.1:8188`，使用其他端口可追加 `--port 端口号`。

```powershell
& $Python -X utf8 .\render.py
& $Python -X utf8 .\render.py --prompt-file .\examples\opera.txt --seed 739154286
& $Python -X utf8 .\render.py --prompt-file .\examples\cellist.txt --seed 905182347
& $Python -X utf8 .\render.py --prompt-file .\prompt.txt --frame portrait --seed 123456
```

第一条生成斗笠细雨默认示例。第二、三条分别复现昆曲水袖与光隙琴声。第四条读取自己准备的 UTF-8 提示词并切换竖幅（`--frame` 支持 `wide` 2560×1344、`landscape` 2560×1408、`portrait` 1536×2304）。网页中首段设为生成后随机，命令行默认固定示例种子。需要在网页重复同一构图时，把首段种子控制改为 `fixed`。

## 画风与参数

| 环节 | 设置 |
| --- | --- |
| 底模 | Krea 2 Turbo FP8（`krea2_turbo_fp8_scaled`） |
| 文本与解码 | Qwen3-VL 4B FP8，类型 `krea2`，Qwen Image VAE（分块编解码 512 / 64） |
| 第一段 | 1280 × 672，8 步，降噪 1.0 |
| 像素放大 | 分块解码 → 4x-UltraSharp ×4 → Lanczos ×0.5 → 分块编码 |
| 第二段 | 2560 × 1344，8 步，降噪 0.31，种子 43 |
| 两段共用 | Euler，simple，CFG 1，负向条件清零 |

两段均只加载模型权重（`LoraLoaderModelOnly`），文本编码器直连提示词。第一段以较高厚涂权重立起雕塑感骨相、大笔触与戏剧光影；第二段在 2 倍像素放大后**主动调低粗厚涂权重、小幅提升精绘油画权重并采用 0.31 重绘**，做到“焦区眉眼细腻通透、外围衣料背景大笔触饱满”，同时杜绝高厚涂放大时的颗粒斑点。

| 顺序 | LoRA 文件 | 第一段权重 | 第二段权重 |
| --- | --- | --- | --- |
| 1 | `DR_17_ImpastoOil.safetensors` | 0.68 | 0.24 |
| 2 | `ABFIG3_AbstractOil.safetensors` | 0.34 | 0.16 |
| 3 | `YumingLi_Krea2.safetensors` | 0.16 | 0.25 |
| 4 | `krea2_auroraNostalgia_AURORAL-1.1.safetensors` | 0.15 | 0.14 |
| 5 | `light_krea2_loraholic.safetensors` | 0.82 | 0.80 |

想画竖图，可在网页中把空潜空间改为 `768 × 1152`，输出为 `1536 × 2304`；想画标准 16:9 横图，可改为 `1280 × 704`，输出为 `2560 × 1408`。全程已启用分块 VAE 编解码，8 GB 显存即可稳定跑完 2.5K 输出。

## 提示词写法与避坑

- **焦区精微罩染 + 外围豪放笔触（最佳平衡）**：句首保留触发词 `D15RPT3D, `。不要对脸写 `smooth creamy`、`flawless`（容易磨成塑料网红脸），也不要写过重的厚涂粗块压到五官上；推荐写**精微透明油画罩染 + 柔和笔触过渡**（`refined painterly delicacy — finely painted crisp eyelashes, soft feathered transitions of layered translucent oil glazes, preserving subtle authentic oil brushwork texture without heavy rough slabs or glossy plastic smoothing`），再让衣料与背景向外放开为平头刷厚涂（参考 [examples/opera.txt](examples/opera.txt)、[examples/cellist.txt](examples/cellist.txt)）。
- **服饰宜素雅、慎堆繁复绣花/花丝**：厚涂油画搭配**素面真丝、亚麻、纯色大衣或围巾、竹编斗笠**等大明暗块面最显真人手绘质感；尽量少写 `intricate embroidery`、`filigree` 等繁密纹样，否则 8 步 Turbo 容易用连续扭曲的“一笔画曲线”糊花纹，显得不够自然。
- **避免触发底角伪签名**：在 `CFG = 1` 且零负向条件下，正文中出现 `signature`、`watermark`、`canvas`、`lower corners`、`museum portraiture`、`classical craftsmanship` 等词容易在画布底角召出假签名。建议统一用 `Continuous unbroken painted strokes extending cleanly into all four corners.` 收尾。
- **避免面部斑点与显老**：尽量不在提示词里写 `stippled`、`grain`、`tooth`、`coarse`、`spotless`、`reddish-auburn`（容易把斑点带到脸颊上），描写年轻人物时避免使用 `weathered`、`unretouched` 等会拉高视觉年龄的词。

## 来源与许可

感谢底模、超分模型与各 LoRA 原作者及镜像维护者。

- [Comfy-Org / Krea-2](https://huggingface.co/Comfy-Org/Krea-2) 提供底模、文本编码器和 VAE。
- [Kim2091 / UltraSharp](https://huggingface.co/Kim2091/UltraSharp) 提供 `4x-UltraSharp.pth`。
- 前三项油画风格 LoRA 的下载源为 [k2loras / krea2-lora-archive](https://huggingface.co/k2loras/krea2-lora-archive)，按版本哈希核对。原作页分别为 [Impasto Oil Painting](https://civitai.com/models/2933625?modelVersionId=3320479)（MossyToes）、[Abstract Figurative Oil Painting](https://civitai.com/models/1954175?modelVersionId=3272107)（MossyToes）和 [YumingLi art style Krea2](https://civitai.com/models/2811770?modelVersionId=3170925)（speach1sdef178）。
- [kailongshu / comfyui-krea2-workflow-05 v1.0](https://github.com/kailongshu/comfyui-krea2-workflow-05/releases/tag/v1.0) 提供后两项 LoRA（另见 [极光旧梦](https://civitai.com/models/3001800?modelVersionId=3428650)）。

本仓库原创脚本、工作流配置和说明采用 [MIT 许可](LICENSE)。仓库不包含模型权重。各模型、第三方组件和生成图片的使用与分发遵循各自的许可和使用条件。
