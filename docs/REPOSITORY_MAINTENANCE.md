# Repository Maintenance

## English

The English template is canonical. Changes to `template/` must be reflected semantically in `template-cn/`.

Keep repository-level documentation, validation, CI configuration, and other maintenance material outside the two template folders. Files inside `template/` and `template-cn/` are copied into users' working environments and should contain only the workspace structure and instructions they need.

Run validation before committing:

```text
python scripts/validate_templates.py
```

The same validation runs in GitHub Actions.

## 简体中文

英文模板是权威版本。修改 `template/` 后，必须对 `template-cn/` 做语义一致的中文更新。

仓库级文档、校验工具、持续集成配置和其他维护资料应放在两个模板目录之外。`template/` 和 `template-cn/` 中的文件会被复制到用户的工作环境，因此只应包含用户需要的工作区结构和说明。

提交前运行校验：

```text
python scripts/validate_templates.py
```

GitHub Actions 会运行相同的检查。
