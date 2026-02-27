"""
Amazon Affiliate Telegram Bot
纯 requests 版本 - 手动轮询，兼容性最强
"""

import re
import os
import time
import requests

# ============================================================
# 配置
# ============================================================
TOKEN = os.environ.get("BOT_TOKEN", "")
AFFILIATE_TAG = os.environ.get("AFFILIATE_TAG", "")
AMAZON_DOMAIN = os.environ.get("AMAZON_DOMAIN", "amazon.com")
DEV_CHAT_ID = os.environ.get("DEV_CHAT_ID", "")

if not TOKEN:
    raise ValueError("未设置 BOT_TOKEN！")
if not AFFILIATE_TAG:
    raise ValueError("未设置 AFFILIATE_TAG！")

# 清理域名格式
AMAZON_DOMAIN = AMAZON_DOMAIN.strip("/")
if AMAZON_DOMAIN.startswith("http"):
    AMAZON_DOMAIN = AMAZON_DOMAIN.split("//")[-1]
if AMAZON_DOMAIN.startswith("www."):
    AMAZON_DOMAIN = AMAZON_DOMAIN[4:]

BASE_URL = f"https://www.{AMAZON_DOMAIN}/"
API_URL = f"https://api.telegram.org/bot{TOKEN}"

# Amazon ASIN 正则
ASIN_PATTERN = re.compile(r"(?:dp|gp/product|gp/aw/d)/([\w]{10})")
SHORT_URL_DOMAINS = ["amzn.to", "amzn.eu", "amzn.asia", "a.co"]


# ============================================================
# Telegram API 简单封装
# ============================================================

def tg_get(method, params=None):
    """调用 Telegram Bot API"""
    try:
        r = requests.get(f"{API_URL}/{method}", params=params, timeout=35)
        return r.json()
    except Exception as e:
        print(f"[API错误] {method}: {e}")
        return None


def tg_send(chat_id, text, reply_to=None):
    """发送消息"""
    params = {
        "chat_id": chat_id,
        "text": text,
        "disable_web_page_preview": True,
    }
    if reply_to:
        params["reply_to_message_id"] = reply_to
    return tg_get("sendMessage", params)


def get_updates(offset=None):
    """获取新消息"""
    params = {"timeout": 30}
    if offset:
        params["offset"] = offset
    return tg_get("getUpdates", params)


# ============================================================
# 核心功能
# ============================================================

def expand_short_url(url):
    """展开短链接"""
    try:
        if not url.startswith("http"):
            url = "https://" + url
        r = requests.head(url, allow_redirects=True, timeout=10)
        return r.url
    except Exception as e:
        print(f"[错误] 展开短链接失败: {url} | {e}")
        return ""


def extract_asin(url):
    """从 URL 中提取 ASIN"""
    match = ASIN_PATTERN.search(url)
    return match.group(1) if match else ""


def build_affiliate_url(asin):
    """生成联盟链接"""
    return f"{BASE_URL}dp/{asin}?tag={AFFILIATE_TAG}"


def process_message(text):
    """
    处理消息文本，返回要回复的内容。
    返回 None 表示不需要回复。
    """
    if not text:
        return None

    # 检查是否包含 Amazon 相关内容
    has_amazon = (
        AMAZON_DOMAIN in text
        or "amazon" in text.lower()
        or any(d in text for d in SHORT_URL_DOMAINS)
    )

    if not has_amazon:
        return "⚠️ 未检测到 Amazon 链接。请发送包含 Amazon 商品链接的消息。"

    # 处理短链接
    for domain in SHORT_URL_DOMAINS:
        if domain in text:
            print(f"  [短链接] 正在展开...")
            expanded = expand_short_url(text.strip())
            if expanded:
                text = expanded
                print(f"  [展开] {text}")
            else:
                return "⚠️ 短链接展开失败，请发送完整的 Amazon 链接。"
            break

    # 如果已包含联盟标签
    if AFFILIATE_TAG in text:
        return f"✅ 链接已包含联盟标签:\n{text}"

    # 提取 ASIN
    asin = extract_asin(text)
    if asin:
        url = build_affiliate_url(asin)
        print(f"  [成功] ASIN={asin}")
        return f"🔗 你的联盟链接:\n{url}"
    else:
        return "⚠️ 无法识别商品编码，请确认链接格式正确。\n\n支持的格式:\n• amazon.com/dp/ASIN\n• amazon.com/gp/product/ASIN\n• amzn.to/短链接"


# ============================================================
# 主循环
# ============================================================

def main():
    print(f"\n{'='*50}")
    print(f"  Amazon Affiliate Telegram Bot")
    print(f"  联盟标签: {AFFILIATE_TAG}")
    print(f"  Amazon 域名: {AMAZON_DOMAIN}")
    print(f"{'='*50}")

    # 先测试连接
    me = tg_get("getMe")
    if me and me.get("ok"):
        bot_name = me["result"]["username"]
        print(f"\n✅ 机器人连接成功! @{bot_name}")
        print(f"🤖 正在等待消息... 按 Ctrl+C 停止\n")
    else:
        print("\n❌ 无法连接到 Telegram！请检查 Token 和网络。")
        return

    offset = None

    while True:
        try:
            result = get_updates(offset)

            if not result or not result.get("ok"):
                print("[警告] 获取消息失败，5秒后重试...")
                time.sleep(5)
                continue

            updates = result.get("result", [])

            for update in updates:
                offset = update["update_id"] + 1

                # 提取消息
                msg = update.get("message")
                if not msg:
                    continue

                chat_id = msg["chat"]["id"]
                msg_id = msg.get("message_id")
                text = msg.get("text", "")
                user = msg.get("from", {}).get("first_name", "未知")

                print(f"[收到] 来自 {user}: {text}")

                # 处理命令
                if text == "/start":
                    tg_send(chat_id, 
                        "👋 你好！我是 Amazon 联盟链接机器人。\n\n"
                        "📌 使用方法：\n"
                        "直接发送 Amazon 商品链接给我，我会回复联盟推广链接。\n\n"
                        "✅ 支持完整链接和短链接\n"
                        "发送 /help 查看更多信息。",
                        msg_id)
                    print(f"[已回复] /start")

                elif text == "/help":
                    tg_send(chat_id,
                        f"📖 使用帮助\n\n"
                        f"支持的链接格式:\n"
                        f"• amazon.com/dp/ASIN\n"
                        f"• amazon.com/gp/product/ASIN\n"
                        f"• amzn.to/短链接\n"
                        f"• a.co/短链接\n\n"
                        f"当前域名: {AMAZON_DOMAIN}\n"
                        f"联盟标签: {AFFILIATE_TAG}",
                        msg_id)
                    print(f"[已回复] /help")

                elif text:
                    # 处理普通消息
                    reply = process_message(text)
                    if reply:
                        tg_send(chat_id, reply, msg_id)
                        print(f"[已回复] {reply[:50]}...")

        except KeyboardInterrupt:
            print("\n\n👋 机器人已停止！")
            break
        except Exception as e:
            print(f"[错误] {e}")
            time.sleep(5)


if __name__ == "__main__":
    main()
