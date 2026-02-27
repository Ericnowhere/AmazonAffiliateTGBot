# 🤖 Amazon Affiliate Telegram Bot

[English](#english) | [中文](#中文)

---

## English

A simple Telegram bot that automatically converts Amazon product links into affiliate links with your tracking tag.

### Features

- Automatically detects Amazon product URLs in messages
- Supports standard URLs (`/dp/`, `/gp/product/`, `/gp/aw/d/`)
- Expands short URLs (`amzn.to`, `amzn.eu`, `amzn.asia`, `a.co`)
- Works in private chats and group chats
- Supports all Amazon regional domains (`.com`, `.co.jp`, `.co.uk`, `.de`, etc.)
- Handles multiple links in a single message

### Quick Start

**1. Create a Telegram Bot**

Open Telegram, search for `@BotFather`, send `/newbot`, and follow the instructions. Save the Token it gives you.

**2. Get your Amazon Affiliate Tag**

Sign up at [Amazon Associates](https://affiliate-program.amazon.com/) and get your tracking tag (e.g., `yourtag-20`).

**3. Clone and configure**

```bash
git clone https://github.com/YOUR_USERNAME/AmazonAffiliateTGBot.git
cd AmazonAffiliateTGBot
cp .env.example .env
```

Edit `.env` and fill in your information.

**4. Install and run**

```bash
pip install -r requirements.txt
python bot.py
```

### Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `BOT_TOKEN` | ✅ | Telegram Bot API Token from @BotFather |
| `AFFILIATE_TAG` | ✅ | Your Amazon Associates tracking tag |
| `AMAZON_DOMAIN` | ✅ | Amazon domain without http/www (e.g., `amazon.com`) |
| `DEV_CHAT_ID` | ❌ | Your Telegram chat ID for error notifications |

### License

MIT License - see [LICENSE](LICENSE) for details.

---

## 中文

一个简单的 Telegram 机器人，自动将 Amazon 商品链接转换为带有你的联盟推广标签的链接。

### 功能特点

- 自动识别消息中的 Amazon 商品链接
- 支持标准链接格式（`/dp/`、`/gp/product/`、`/gp/aw/d/`）
- 支持展开短链接（`amzn.to`、`amzn.eu`、`amzn.asia`、`a.co`）
- 支持私聊和群聊
- 支持所有 Amazon 地区域名（`.com`、`.co.jp`、`.co.uk`、`.de` 等）
- 支持一条消息中包含多个链接

### 快速开始

**第一步：创建 Telegram 机器人**

打开 Telegram，搜索 `@BotFather`，发送 `/newbot`，按提示操作。把它给你的 Token 保存好。

**第二步：获取 Amazon 联盟推广标签**

到 [Amazon Associates](https://affiliate-program.amazon.com/) 注册，获取你的推广标签（格式类似 `yourtag-20`）。

**第三步：下载并配置**

```bash
git clone https://github.com/YOUR_USERNAME/AmazonAffiliateTGBot.git
cd AmazonAffiliateTGBot
cp .env.example .env
```

编辑 `.env` 文件，填入你的信息。

**第四步：安装并运行**

```bash
pip install -r requirements.txt
python bot.py
```

### 环境变量说明

| 变量名 | 必填 | 说明 |
|--------|------|------|
| `BOT_TOKEN` | ✅ | Telegram 机器人 Token，从 @BotFather 获取 |
| `AFFILIATE_TAG` | ✅ | 你的 Amazon 联盟推广标签 |
| `AMAZON_DOMAIN` | ✅ | Amazon 域名，不带 http/www（如 `amazon.com`） |
| `DEV_CHAT_ID` | ❌ | 你的 Telegram 聊天 ID，用于接收错误通知 |

### 部署到服务器（保持 24 小时运行）

如果你希望机器人全天运行，可以部署到云服务器。详见下方完整教程。

### 许可证

MIT License - 详见 [LICENSE](LICENSE) 文件。
