"""
使用Playwright访问抖音视频并爬取评论
"""
from playwright.sync_api import sync_playwright
import time

TARGET_URL = "https://www.douyin.com/user/MS4wLjABAAAAfs4KfWltrODoDcBSlIT6Ap-3C5XlHHLRzbJkGEoa_VM?from_tab_name=main&modal_id=7480542360305159450&relation=0&vid=7481276005575986482"

"""
下面改为你的Cookie
"""
COOKIE_STRING = """UIFID_TEMP=4be83ecefa57"""


def parse_cookies(cookie_string):
    cookies = []
    for item in cookie_string.split('; '):
        if '=' in item:
            name, value = item.split('=', 1)
            cookies.append({
                'name': name.strip(),
                'value': value.strip(),
                'domain': '.douyin.com',
                'path': '/'
            })
    return cookies


def crawl_comments():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        
        context = browser.new_context(
            user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            viewport={'width': 1536, 'height': 864}
        )
        
        # 添加stealth模式 - 隐藏自动化特征
        context.add_init_script('''
            Object.defineProperty(navigator, 'webdriver', {
                get: () => undefined,
                configurable: true
            });
            // 隐藏自动化相关属性
            window.chrome = { runtime: {} };
            // 修改plugins
            Object.defineProperty(navigator, 'plugins', {
                get: () => [1, 2, 3, 4, 5],
                configurable: true
            });
            // 修改languages
            Object.defineProperty(navigator, 'languages', {
                get: () => ['zh-CN', 'zh', 'en', 'ja'],
                configurable: true
            });
        ''')
        
        cookies = parse_cookies(COOKIE_STRING)
        print(f"正在添加 {len(cookies)} 个Cookie...")
        
        for cookie in cookies:
            try:
                context.add_cookies([cookie])
            except Exception as e:
                print(f"添加Cookie失败: {cookie['name']} - {e}")
        
        page = context.new_page()
        
        print(f"正在访问目标视频: {TARGET_URL}")
        page.goto(TARGET_URL, wait_until="domcontentloaded", timeout=60000)
        time.sleep(5)
        
        print("滚动页面...")
        page.evaluate("window.scrollBy(0, 500)")
        time.sleep(2)
        
        print("\n" + "="*50)
        print("请手动点击评论按钮...")
        print("点击后在此窗口按回车键继续...")
        print("="*50)
        input()
        
        print("\n继续执行...")
        time.sleep(3)
        
        # 评论容器基路径
        base_xpath = '/html/body/div[2]/div/div[4]/div[3]/div/div[3]/div[1]/div[1]/div/div[1]/div/div[4]/div/div/div[3]/div/div/div[3]'
        
        print("\n开始滚动加载评论...")
        
        # 滚动加载评论
        last_count = 0
        no_new_count = 0
        no_new_count = 0
        for scroll_num in range(1000):
            # 滚动评论区域 - 在右侧1/5处操作，避免切换视频
            page.evaluate('''
                () => {
                    const container = document.querySelector('#merge-all-comment-container');
                    if (container) {
                        // 分多次滚动，每次滚动一小段
                        for(let i = 0; i < 10; i++) {
                            container.scrollTop += 300;
                        }
                    }
                }
            ''')
            # 在评论区域(右侧1/5)使用鼠标滚轮
            viewport = page.viewport_size
            x = int(viewport['width'] * 0.85)  # 右侧1/5
            y = int(viewport['height'] * 0.5)
            page.mouse.move(x, y)
            page.mouse.wheel(0, 1000)
            time.sleep(2)
            
            # 获取当前评论项数量
            current_count = page.locator(f'xpath={base_xpath}/div').count()
            
            # 检查滚动位置
            scroll_info = page.evaluate('''
                () => {
                    const container = document.querySelector('#merge-all-comment-container');
                    if (container) {
                        return {
                            scrollTop: container.scrollTop,
                            scrollHeight: container.scrollHeight,
                            clientHeight: container.clientHeight
                        };
                    }
                    return null;
                }
            ''')
            if scroll_info:
                print(f"滚动 {scroll_num+1}: 当前 {current_count} 条 | scrollTop={scroll_info['scrollTop']}, height={scroll_info['scrollHeight']}, view={scroll_info['clientHeight']}")
            else:
                print(f"滚动 {scroll_num+1}: 当前 {current_count} 条 | 未找到容器")
            
            if current_count > last_count:
                no_new_count = 0
            else:
                no_new_count += 1
            
            last_count = current_count
            
            if current_count >= 10000:
                print(f"已达到500条，停止滚动")
                break
            elif no_new_count >= 5:
                print("评论已全部加载")
                break
        
        print(f"\n最终获取到 {last_count} 个评论容器")
        
        # 评论文本XPath (在每个容器内的路径)
        text_xpath_suffix = '/div/div[2]/div[1]/div[2]/span/span/span/span/span/span/span'
        
        # 提取评论文本
        print("\n=== 提取评论文本 ===")
        comments = []
        for i in range(1, last_count + 1):
            try:
                comment_xpath = f'{base_xpath}/div[{i}]{text_xpath_suffix}'
                elem = page.locator(f'xpath={comment_xpath}')
                if elem.count() > 0:
                    text = elem.first.inner_text().strip()
                    if text:
                        comments.append(text)
            except Exception as e:
                continue
        
        print(f"\n共获取到 {len(comments)} 条评论")
        
        # 保存到文件
        with open("comments.txt", "w", encoding="utf-8") as f:
            for idx, comment in enumerate(comments, 1):
                f.write(f"评论{idx}: {comment}\n")
        
        print("评论已保存到 comments.txt")
        
        input("\n按Enter键关闭浏览器...")
        browser.close()


if __name__ == "__main__":
    crawl_comments()
