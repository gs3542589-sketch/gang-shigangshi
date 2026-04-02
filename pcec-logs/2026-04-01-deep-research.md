# 深度研究报告：One API + OpenClaw 对接 + 海外 VPS 部署
## 研究时间：2026-04-01 | 来源：网络搜索 + 已安装 Skills

---

## 一、核心避坑清单（必读 ⭐）

### One API 避坑（7条）

| # | 坑 | 正确做法 |
|---|-----|---------|
| 1 | base_url 末尾加 `/v1` 导致双重路径 | base_url 填域名本身，不带 `/v1`，One API 自动拼接路由 |
| 2 | models 字段传数组 | 必须是逗号分隔字符串，如 `"gpt-5.4,gpt-5.4-mini"` |
| 3 | model_mapping 传对象 `{}` | 传空字符串 `""` |
| 4 | 不挂载 volume 导致数据丢失 | 必须 `-v /opt/one-api/data:/data` |
| 5 | RetryTimes 设为 0 | 默认 3+，设为 0 禁用自动重试 |
| 6 | 调用路径重复 `/v1` | One API 的 API 路径是 `/v1/chat/completions`，不要在 base_url 里重复 |
| 7 | 容器内调用 localhost | Docker 容器内 localhost 指向容器自己，要用宿主机 IP 或 Docker 虚拟 IP |

### OpenClaw 避坑（6条）

| # | 坑 | 正确做法 |
|---|-----|---------|
| 1 | apiKey 写在 auth-profiles.json | apiKey 必须写在 `models.providers.{name}.apiKey` 里，直接在 provider 对象内 |
| 2 | 内置 provider 端点错误 | 内置 provider 可能指向错误地址，优先用自定义 provider + 自填 baseUrl |
| 3 | 用了 `mode: "replace"` 覆盖了内置 provider | 必须 `"mode": "merge"`，合并内置和自定义 |
| 4 | 环境变量覆盖配置 | `.env` 中的 `ANTHROPIC_BASE_URL` 等可能覆盖 openclaw.json，要检查 |
| 5 | 模型不在 allowlist 里 | `agents.defaults.models` 是白名单，不在里面会被拒绝 |
| 6 | 不加 `/v1` 路径 | OpenClaw 请求会自动拼接 `/v1/chat/completions`，baseUrl 填到域名即可 |

---

## 二、One API 部署最佳实践

### Docker 部署命令（正确版）
```bash
docker run --name one-api \
  -d \
  --restart always \
  -p 3000:3000 \
  -e TZ=Asia/Shanghai \
  -v /opt/one-api/data:/data \
  justsong/one-api

# 如果镜像拉取失败，换 GitHub 镜像：
docker run --name one-api \
  -d --restart always \
  -p 3000:3000 \
  -e TZ=Asia/Shanghai \
  -v /opt/one-api/data:/data \
  ghcr.io/songquanpeng/one-api
```

### 关键配置参数（One API）
- **端口**：3000（映射到宿主机的端口可自定义）
- **数据持久化**：必须挂载 `/data` 目录
- **时区**：`TZ=Asia/Shanghai`（避免日志时间错乱）
- **SQLite**：默认内嵌，无需额外数据库
- **日志**：可通过 volume 挂载 `/app/logs`
- **健康检查**：`wget -q -O - http://localhost:3000/api/status`

### 渠道 API 调用格式
```
POST http://你的IP:3000/v1/chat/completions
Authorization: Bearer 令牌
Content-Type: application/json

{
  "model": "模型名",
  "messages": [{"role": "user", "content": "xxx"}]
}
```

### 指定渠道调用（管理员功能）
在令牌后加 `-CHANNEL_ID`：
```
Authorization: Bearer 令牌-CHANNEL_ID
```

---

## 三、OpenClaw 对接中转站配置（已验证模板）

### 配置文件路径
- Windows: `C:\Users\Administrator\.openclaw\openclaw.json`
- 验证配置: `openclaw config get`

### 正确配置模板
```json
{
  "models": {
    "mode": "merge",
    "providers": {
      "my-relay": {
        "baseUrl": "http://38.165.43.138:3000",
        "apiKey": "dtmbeRZaBHgJJ40n179e53FcAeE04eA3Bf49Df8f447174Ee",
        "api": "openai-completions",
        "models": [
          {
            "id": "gpt-5.4",
            "name": "GPT-5.4",
            "contextWindow": 128000,
            "maxTokens": 4096
          },
          {
            "id": "gpt-5.4-mini",
            "name": "GPT-5.4-Mini",
            "contextWindow": 128000,
            "maxTokens": 4096
          },
          {
            "id": "gpt-5.2",
            "name": "GPT-5.2",
            "contextWindow": 128000,
            "maxTokens": 4096
          },
          {
            "id": "gpt-5.2-codex",
            "name": "GPT-5.2-Codex",
            "contextWindow": 128000,
            "maxTokens": 4096
          }
        ]
      }
    }
  },
  "agents": {
    "defaults": {
      "model": {
        "primary": "my-relay/gpt-5.4"
      },
      "models": {
        "my-relay/gpt-5.4": { "alias": "gpt54" },
        "my-relay/gpt-5.4-mini": { "alias": "gpt54m" },
        "my-relay/gpt-5.2": { "alias": "gpt52" },
        "my-relay/gpt-5.2-codex": { "alias": "gpt52c" }
      }
    }
  }
}
```

### 通过 CLI 配置（可选）
```bash
openclaw config set models.providers.my-relay.apiKey "dtmbeRZaBHgJJ40n179e53FcAeE04eA3Bf49Df8f447174Ee"
openclaw config set models.providers.my-relay.baseUrl "http://38.165.43.138:3000"
openclaw config set agents.defaults.model.primary "my-relay/gpt-5.4"
openclaw gateway restart
```

### 验证命令
```bash
openclaw models list --provider my-relay
openclaw models status
```

---

## 四、OpenClaw 排查命令速查

| 命令 | 用途 |
|------|------|
| `openclaw doctor` | 自动诊断问题，可加 `--fix` 自动修复 |
| `openclaw gateway status` | 检查网关状态 |
| `openclaw models list --all` | 列出所有可用模型 |
| `openclaw models status` | 当前模型状态 + 认证概览 |
| `openclaw logs \| grep ERROR` | 查错误日志 |
| `openclaw config get` | 查看当前生效配置 |
| `openclaw gateway restart` | 重启网关（改配置后必跑）|

---

## 五、VPS 部署最佳实践（海外服务器）

### 系统选择优先级
1. **Ubuntu 22.04+** — APT 生态好，更新及时
2. **Debian 11+** — 稳定
3. **CentOS 7** — ⚠️ 已停止维护，yum 源大量 404，不推荐新部署

### 初始化步骤（按顺序）
```bash
# 1. 系统更新
apt update && apt upgrade -y

# 2. 创建普通用户（禁 root SSH）
adduser admin && usermod -aG sudo admin
sed -i 's/#PermitRootLogin yes/PermitRootLogin no/' /etc/ssh/sshd_config
sed -i 's/#PasswordAuthentication yes/PasswordAuthentication no/' /etc/ssh/sshd_config
systemctl restart sshd

# 3. SSH Key 登录
# 本地生成后上传
ssh-copy-id admin@你的IP

# 4. 防火墙
ufw allow 22/tcp
ufw allow 3000/tcp  # One API
ufw enable

# 5. Docker 安装
curl -fsSL https://get.docker.com | sh

# 6. Fail2Ban（防 SSH 暴力破解）
apt install fail2ban -y
systemctl enable fail2ban
```

---

## 六、VLESS Reality VPN 搭建（3x-ui）

### 为什么选 VLESS Reality
- 不需要域名
- 不需要证书
- 伪装成访问真实 HTTPS 网站
- 抗封锁能力强

### 核心步骤
1. 买海外 VPS（建议 Hetzner / Contabo / 搬瓦工）
2. SSH 登录，运行安装脚本：
   ```bash
   curl -Ls https://raw.githubusercontent.com/mhsanaei/3x-ui/master/install.sh | bash
   ```
3. 访问 `http://IP:2053` 打开面板
4. 运行 Reality Scanner 找最佳 SNI（伪装目标网站）
5. 创建 VLESS Reality inbound（port 443）
6. 生成分享链接，用 Hiddify / v2rayNG 客户端连接

### 推荐客户端
- Windows: Hiddify / InvisibleMan-XRay
- Android: Hiddify / v2rayNG / NekoBox
- iOS: Hiddify / FoXray
- macOS: Hiddify / V2RayU

---

## 七、常见错误速查表

### One API
| 错误 | 原因 | 解决 |
|------|------|------|
| 401 Unauthorized | API Key 错误 | 检查渠道 Key 是否正确 |
| 404 on /v1/chat/completions | base_url 末尾多了 `/v1` | 去掉 `/v1` |
| Connection refused | localhost 在 Docker 内 | 用宿主机 IP |
| 数据不持久 | 没挂载 volume | 加 `-v /data` |
| 重试失效 | RetryTimes=0 | 检查配置 |

### OpenClaw
| 错误 | 原因 | 解决 |
|------|------|------|
| No API key found | apiKey 不在 provider 对象里 | 移到 `models.providers.{name}.apiKey` |
| Model not allowed | 不在 allowlist | 加到 `agents.defaults.models` |
| 401 Invalid auth | Key 错误或过期 | 检查 API Key |
| 404 Not Found | baseUrl 路径错误 | baseUrl 只到域名 |
| reasoning_effort + thinking 冲突 | 参数不兼容 | 已知 bug，降级或等补丁 |

---

## 八、信息来源

- One API GitHub: https://github.com/songquanpeng/one-api
- One API Issues: #1150, #1159, #1635 等
- OpenClaw 官方文档
- CSDN / 博客园系列文章
- 阿里云百炼踩坑指南（稀土掘金）
- ClawHub Skills: `docker-essentials`, `self-hosted-ai`, `3x-ui-vpn-setup`, `clash-vpn`, `vps`
