# NotepadCP JSON Tools

An original MIT-licensed declarative command plugin for [NotepadCP](https://github.com/cpnotepad/notepadcp). It does not contain Notepad++ code and is not an official port of JSTool.

## Compatibility

**Version 1.0.0 of the plugin requires the marketplace-enabled NotepadCP 0.3.5 development/test build that implements `json_pretty`, `json_compact`, and `json_sort_keys`, or a later release with those capabilities. The stock published editor v0.3.5 does not support this plugin.** The minimum numeric version in the catalog is 0.3.5 to allow that specific test build; a numeric version alone is not proof of these capabilities. No OS-specific code, DLLs or Wasm is needed. The manifest uses SDK 1 host actions and the host validates all command types before installing.

Open **Plugins → Plugin Manager → Available → JSON Tools → Install**, review and confirm the manifest. Select the JSON text (press Ctrl+A to select the whole document), then use the corresponding command in the Plugins menu. These are selection commands; without a selection they do not change the document. These commands transform the text in one undoable edit.

- Format JSON with two-space indentation.
- Minify JSON by removing whitespace outside strings.
- Recursively sort object keys using decoded keys, preserving duplicate keys in stable order, numbers and escape spellings.
- Invalid JSON, depth or host size-limit failures leave the original document unchanged.

## Build and verify

The tracked manifest is the plugin's source: all transformations are provided by the host's built-in bounded JSON commands, not executable code shipped with this package.

```sh
python3 build.py
cd dist && sha256sum -c SHA256SUMS
```

This creates the exact JSON release asset and compatibility sidecar, with checksums. The catalog mirrors its exact reviewed bytes. Release v1.0.0 is independent of the editor's own versioning.

## 中文

JSON Tools 是 NotepadCP 自研的声明式 JSON 工具插件，支持格式化、压缩、递归键排序，保留重复键、数字及转义原样。无原生 DLL、无 Wasm，调用编辑器内置纯文本命令。

**仅支持包含插件市场及上述三个 JSON 命令的 0.3.5 测试版，及以后支持这些命令的版本；原先公开发布的 0.3.5 正式版不兼容。** 安装前编辑器校验实际命令类型，执行前需要用户主动调用。请在新版测试安装包里选择「插件 → 插件管理 → 可安装 → JSON Tools」。使用时先选中 JSON 文本，或按 Ctrl+A 全选，再从插件菜单调用对应命令。

本项目使用 [MIT](LICENSE) 许可证；不是原 JSTool 项目的移植版或官方发行。
