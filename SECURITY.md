# 安全要求 / Security Policy

本仓库公开，任何人都能看到代码和完整提交历史。提交前请逐条确认。
This repository is public. Everyone can read the code and the full commit history.

## 1. 密钥不入库 / No secrets in the repository

- API Key、内部接口凭证、第三方服务凭证、数据库连接串一律放环境变量或密钥管理服务。
- 仓库里只放 `.env.example`，值写占位符。
- Keep API keys, internal service credentials, third-party credentials and database URLs in environment variables or a secret manager. Only `.env.example` with placeholder values is committed.

## 2. 密钥扫描 / Secret scanning

- CI 在每次推送和合并请求时运行 gitleaks（`.github/workflows/secret-scan.yml`）。
- 本地建议安装 pre-commit 钩子：`pip install pre-commit && pre-commit install`。
- 一旦有密钥进入提交历史：立即作废并轮换该密钥。只删除文件不算处理完。
- If a secret ever lands in history, revoke and rotate it immediately. Deleting the file is not enough.

## 3. 测试数据去品牌 / De-branded test data

测试用例、样例图片和固定数据里不得出现客户品牌名、店铺名、广告账户名或原始数据行。
Fixtures and samples must not contain customer brand names, store names, ad account names or raw data rows.

## 4. 内部地址不入库 / No internal addresses

内部接口地址、内网地址用配置注入。公开文档只写对外地址。
Inject internal service URLs through configuration. Public docs mention public endpoints only.

## 5. Key 格式 / Key format

Sage Store 签发的 Key 以 `sk-sage-` 开头，便于泄露扫描识别。
Keys issued by Sage Store start with `sk-sage-` so leak scanners can detect them.

## 报告漏洞 / Reporting a vulnerability

请通过 GitHub 的 “Report a vulnerability”（Security 标签页）私下报告，不要开公开 issue。
Please report privately through GitHub's "Report a vulnerability" in the Security tab. Do not open a public issue.
