# JSON Tools v1.1.0 — prepared release

Status: source and deterministic release assets prepared; not a claim of publication or registry approval. Host minimum: NotepadCP 0.3.6 with the matching reviewed manifest and feature support (SDK 1, all supported editor platforms). Historical v1.0.0 is retained unchanged.

## Highlights

- 26 declarative commands with an actual native JSON workbench, including docked source tree, bounded selectors, computed expressions and explicit preview-confirmed batch replacement.
- Strict lexical formatting, JSON Lines/array transforms, syntax diagnostics and optional JSONC/JSON5 read mode. Original duplicate members and large numeric tokens are preserved where representable; unsupported conversions fail without source mutation.
- Local schema tools, bounded explicit imports from files and public HTTPS, regex/INI tools, new-tab escaping/unescaping and YAML/CSV source exports.

All implementations are delivered by the NotepadCP host, not a native plugin or executable script. There is no unrestricted RemesPath interpreter or implicit file/network access. Review before replacing an installed package. This is an independently written MIT implementation.

## Asset identity

| Asset | SHA-256 |
| --- | --- |
| `cpnotepad-json-tools.json` | `95125f7e0e213f8d8f848ad30e90041d58c94453ede9e3bbc049c6829d87a7f9` |
| `cpnotepad-json-tools.marketplace.json` | `821ba9f70c96be854ef96463e0aba1863862698b37be7aa3fbeccc18bdd4dfef` |

Built from the exact tracked first-party package and metadata in NotepadCP source commit `0ded7f4`. The build is offline and deterministic; run `python3 build.py` and verify `dist/SHA256SUMS`.

## 中文

本次为 **1.1.0 正式版本准备**，需宿主 NotepadCP 0.3.6 及其匹配的审核清单与功能支持；不代表已公开发布或上架。1.0.0 历史版本维持不变。

提供 26 项声明式命令及原生 JSON 工作台，覆盖树视图、有限路径和计算查询、预览确认批量替换、语法诊断、严格 JSON 格式化和可选 JSONC/JSON5 读取、数组及 JSONL 互转、字符串、新标签 YAML/CSV、INI/正则、Schema、本地文件及公开 HTTPS 主动导入。所有能力由宿主提供，无原生 DLL、Wasm 或任意脚本；不含完整 RemesPath 解释器。遇不支持的格式或超限应拒绝，不静默改写原文。

清单及兼容性元数据与上述宿主源码逐字节一致，离线构建后使用 SHA256SUMS 校验。
