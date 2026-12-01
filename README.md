# Mcblend（简体中文汉化版）

> **本仓库是 [Nusiq/mcblend](https://github.com/Nusiq/mcblend) 的简体中文汉化分支**，基于上游 `13.0.0`（Blender 5.2）版本制作，代码逻辑与上游保持一致，仅翻译界面显示文本。
>
> ### 汉化范围
> - 翻译内容：面板标题、按钮/操作符的名称与提示（tooltip）、枚举下拉框的显示名、属性描述、错误与警告提示。
> - 明确不动的内容：`bl_idname`、操作符标识符、`PropertyGroup` 属性名、枚举的 `value`（如 `'Cube'`、`'true'`）、导出 JSON 的键名、Minecraft 资源包/行为包中的任何标识符。这些值与文件格式和代码逻辑绑定，改动会破坏兼容性。
> - 新增 `mcblend/zh_names.py`：集中存放"显示用"中文文本的映射表，便于日后与上游同步或按需调整措辞。
> - 未翻译与代码逻辑无关的部分（如 `tests/`、`docs/`、`fake_bpy_modules/`）。
>
> ### 安装
> 与上游相同：下载本仓库代码（或用仓库内 `build.py` 打包成 zip），在 Blender 中 `编辑 → 偏好设置 → 插件 → 从磁盘安装`，选择 zip 即可。注意：汉化版与上游原版**不能同时启用**（两者插件标识符相同），安装前请先禁用上游原版。
>
> ### AIGC 说明
> 本仓库的简体中文翻译文本全部由 **DeepSeek Harness** 生成，暂未经过人工校对，属于 AIGC 产物。翻译若有偏差，以上游英文原文含义为准。原始代码版权归原作者 Artur（Nusiq）所有，遵循原仓库的 MIT 许可证。
>
> ### 与上游同步
> 本仓库的 `master` 分支保持与上游 `master` 完全一致，汉化改动只在 `zh-cn` 分支上进行。上游更新后同步方式：
> ```bash
> git remote add upstream https://github.com/Nusiq/mcblend.git   # 只需执行一次
> git fetch upstream
> git checkout zh-cn
> git merge upstream/master                                      # 冲突通常集中在被翻译的字符串附近
> ```

---

## 上游说明（原文）

[![Tests](https://github.com/Nusiq/mcblend/actions/workflows/tests.yml/badge.svg)](https://github.com/Nusiq/mcblend/actions/workflows/tests.yml)

Mcblend is a Blender 5.2 plugin that allows creators to design and animate Minecraft Bedrock Edition models using Blender's powerful 3D modeling and animation tools.

## 🔧 Features
- Exporting and importing models for Minecraft Bedrock Edition.
- Exporting animations for Minecraft Bedrock Edition.
- Generating UV maps and template textures.
- Access to Blender features such as physics simulation and rigging for animating Minecraft models.

### 📚 User guides
User guides and installation instructions can be found on the project site:

https://mcblend.readthedocs.io

### 💬 Contact
Feel free to reach out to me on the #mcblend channel of the [Bedrock OSS](https://discord.gg/pj76EwwYRW) Discord with any questions or comments about the project.

## 💡 Planned features
Some of the planned features for the Mcblend project can be found in the ["Issues"](https://github.com/Nusiq/mcblend/issues) tab of this repository.

## 📜 License

The license for Mcblend plugin can be found in the the "LICENSE" file.

The project uses a modified version of [fake-bpy-module](https://github.com/nutti/fake-bpy-module) for type checking (stored in the "fake_bpy_modules" directory). The license for the fake-bpy-module can be found in the "fake_bpy_modules/LICENSE" file.
