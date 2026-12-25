# NotepadCP JSON Tools

An original MIT-licensed declarative plugin for [NotepadCP](https://github.com/cpnotepad/notepadcp). Its name describes its functionality: it is not a port or official release of JSTool or JsonToolsNppPlugin. The package has no native DLL or Wasm. Its 26 registered commands invoke bounded host implementations.

## Compatibility and release status

**v1.1.0 is prepared for NotepadCP 0.3.6 or later with the matching host capabilities.** The exact package must match the host's reviewed first-party manifest; another manifest with the same name or ID does not acquire host authority. This source preparation is not a public release, and registry availability is a separate approval process. The previous v1.0.0 release remains unchanged and contains only three selection-based JSON commands. Stock NotepadCP 0.3.5 is incompatible; the old package was intended for the marketplace-enabled 0.3.5 development/test build.

On a compatible editor, open **Plugins → Plugin Manager → Install JSON manifest…**, select the built manifest and review the exact replacement before confirming. Installing over an older package requires explicit review. The plugin can be disabled or removed using the manager. Once installed, invoke JSON Tools commands in the Plugins menu; automatic syntax checks are separately opt-in.

## Features

- Format or minify selected JSON or the current document; recursively sort object keys, preserving numerical token spelling, escape spellings and duplicate occurrences where supported. Invalid or oversized input leaves source untouched.
- Docked JSON tree navigation, syntax checks and error history, JSON fragments, cursor paths, explicit edits of strict source nodes; bounded source selectors, computed expressions, grouping and previews of multi-node replacement. Batch replacement requires a separate Apply and creates one undo step.
- Strict JSON by default; optional bounded JSONC and JSON5 read modes keep original source positions. Formatting and source replacements stay strict, and non-strict/comment-bearing subtrees are not silently rewritten.
- Array sorting and JSON Lines conversions; escaped/raw string dumps to new tabs; YAML and subtree CSV exports preserving source tokens or explicitly rejecting ambiguity; INI tree and regex results.
- Local schema validation, inference and bounded sample generation; imports from explicitly selected files and user-invoked public HTTPS endpoints. No arbitrary scripts, implicit file/network access, external schema retrieval or credentials. This is not a complete RemesPath interpreter.

See the host's [first-party tools documentation](https://github.com/cpnotepad/notepadcp/tree/main/official-plugins) for implementation limits and source references.

## Build and verify

The tracked manifest and metadata are the exact reviewed release assets. The build validates their pinned digests and copies bytes without alteration or network access:

```sh
python3 build.py
cd dist && sha256sum -c SHA256SUMS
```

Output: `cpnotepad-json-tools.json`, `cpnotepad-json-tools.marketplace.json` and `SHA256SUMS`. The manifest is pinned to the SHA-256 reviewed by the matching NotepadCP host. See [v1.1.0 release notes](RELEASE-v1.1.0.md).

## 中文

NotepadCP 自研 MIT 声明式 JSON Tools 插件，拥有 26 项注册命令，不包含原生 DLL、Wasm 或第三方插件代码，并非 JSTool 或 JsonToolsNppPlugin 的官方移植。

**1.1.0 面向支持对应宿主能力的 NotepadCP 0.3.6 及以后版本。** 此处仅准备正式源码和构建产物，不代表已经公开发布或上架插件市场。原 1.0.0 版本与发布资产保留不变，仅提供三个选区转换命令；之前公开的原版 0.3.5 编辑器不兼容，旧插件所针对的是支持市场的新测试版本。

在兼容编辑器的「插件 → 插件管理 → 安装 JSON 清单」选择构建后的清单，核验后确认；已有版本须明确审核替换。安装后通过插件菜单主动调用命令。

- JSON 格式化、压缩、键排序，支持选区或全文；保留数值和转义拼写，相关操作不静默合并重复键。
- 停靠树视图、语法诊断、错误历史、片段选择、节点定位；有限路径查询、只读计算表达式、排序聚合；明确预览后应用批量替换，一次撤销。
- 默认严格 JSON，另有受限 JSONC/JSON5 读取模式；不静默删除注释、转换非标准子树或向原文写入计算结果。
- 数组排序、JSON Lines 互转、字符串转储到新标签、YAML/子树 CSV、INI 树、正则结果、Schema、本地文件及主动公开 HTTPS 导入。
- 无任意脚本或隐式网络访问，不下载远程 Schema，不提供完整 RemesPath 解释器。资源、格式与平台边界以宿主文档为准。

运行上述构建及校验命令即可获得逐字节一致的 JSON 包、兼容性元数据和校验清单。许可证：[MIT](LICENSE)。
