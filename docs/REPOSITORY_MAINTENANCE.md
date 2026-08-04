# Repository Maintenance

## English

The English template is canonical. Changes to `template/` must be reflected semantically in `template-cn/`.

Keep repository-level documentation, validation, CI configuration, and other maintenance material outside the two template folders. Files inside `template/` and `template-cn/` are copied into users' working environments and should contain only the workspace structure and instructions they need.

Run validation before committing:

```text
python scripts/validate_templates.py
```

The same validation runs in GitHub Actions.

When updating application compatibility, record an exact release, tag, commit, or dated documentation snapshot in the current README table. Before replacing that table, copy it unchanged into `docs/COMPATIBILITY_HISTORY.md` under a dated heading.

## 简体中文

英文模板是权威版本。修改 `template/` 后，必须对 `template-cn/` 做语义一致的中文更新。

仓库级文档、校验工具、持续集成配置和其他维护资料应放在两个模板目录之外。`template/` 和 `template-cn/` 中的文件会被复制到用户的工作环境，因此只应包含用户需要的工作区结构和说明。

提交前运行校验：

```text
python scripts/validate_templates.py
```

GitHub Actions 会运行相同的检查。

更新应用兼容性时，应在 README 的当前表格中记录确切版本、标签、提交，或注明日期的官方文档快照。替换表格前，先把原表格完整复制到 `docs/COMPATIBILITY_HISTORY.md`，并放在带日期的标题下。
