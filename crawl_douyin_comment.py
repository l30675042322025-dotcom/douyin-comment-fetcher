"""
使用Playwright访问抖音视频并爬取评论
"""
from playwright.sync_api import sync_playwright
import time

TARGET_URL = "https://www.douyin.com/user/MS4wLjABAAAAfs4KfWltrODoDcBSlIT6Ap-3C5XlHHLRzbJkGEoa_VM?from_tab_name=main&modal_id=7480542360305159450&relation=0&vid=7481276005575986482"

COOKIE_STRING = """UIFID_TEMP=4be83ecefa579a300714166db9e569bafd8689fc248d1e190e384db8df203b81e8a3f083074e3834a334c9888fe2d95be4cc286eb99df3f97951c55dee4ad91266922698d573fceaf86574ce54856de0; hevc_supported=true; fpk1=U2FsdGVkX19PR6CKL2CBc8IozQsi3DvMfMZxr4Smda6xLK30FfzJYyut26drVHaBBIGavMin9HOk8SRZyCtNNA==; fpk2=33d0f257a817d1ca4c4381b87f8ad83f; UIFID=4be83ecefa579a300714166db9e569bafd8689fc248d1e190e384db8df203b81e8a3f083074e3834a334c9888fe2d95be4cc286eb99df3f97951c55dee4ad91266922698d573fceaf86574ce54856de0; __ac_nonce=069cbc5a5006853dc5230; __ac_signature=_02B4Z6wo00f01DMDRpAAAIDBSeqyd4sol-AzI0IAAGUR21; enter_pc_once=1; s_v_web_id=verify_mnemlkt0_smyiDHmD_pPC4_4T1Z_93Vx_Tc2fhgpiRsiu; douyin.com; device_web_cpu_core=16; device_web_memory_size=8; architecture=amd64; dy_swidth=1536; dy_sheight=864; strategyABtestKey=%221774962091.29%22; passport_csrf_token=5e0a30e46123591f42cf32268adae5e6; passport_csrf_token_default=5e0a30e46123591f42cf32268adae5e6; is_dash_user=1; bd_ticket_guard_client_web_domain=2; passport_mfa_token=CjcEy6xZ5dC5miyIPLGbQig%2Fo2wHLELhat4Y1cIYV7A8YPJfwP5kRfgXOZR9DyXYhz6zU6e220SDGkoKPAAAAAAAAAAAAABQP7mJm%2FVLGWhGs6Y3iuoxxS%2F69YaBVIN3VE3AMwWfHw3eb0%2FKbXjkTl7SwtLv7BfI4RDmyI0OGPax0WwgAiIBA289ygo%3D; d_ticket=d9ea6850237fe75eac41715616e61950c2259; passport_assist_user=CkErgB2MKQRhgUYm-ehAOUMWKnnCK-pbezAoS7d6VStoR8G5NrDHPwKPcIwqeZw2pclQzkIHEUEazmbY0P0R1J54xxpKCjwAAAAAAAAAAAAAUD86ut-2aYHaQObmDysmzyAmuigcdBnpM1zKDYET2TYJ3aeXHstIx3uWo6cgPdv6-ccQzMmNDhiJr9ZUIAEiAQNatMl9; n_mh=48GDnZrzh9L0L71QYQe9RHV7INgvIpqOtZbHqRblemk; sid_guard=19195691da0de03cfe3232197d3f6dd1%7C1774962140%7C5184000%7CSat%2C+30-May-2026+13%3A02%3A20+GMT; uid_tt=9a017a3e6615130af2f673c1816d5d42; uid_tt_ss=9a017a3e6615130af2f673c1816d5d42; sid_tt=19195691da0de03cfe3232197d3f6dd1; sessionid=19195691da0de03cfe3232197d3f6dd1; sessionid_ss=19195691da0de03cfe3232197d3f6dd1; session_tlb_tag=sttt%7C3%7CGRlWkdoN4Dz-MjIZfT9t0f_________BwaWZXMEhHrYiGdRca-digt5-g-qzF82xD9D7ZLduBXE%3D; is_staff_user=false; has_biz_token=false; sid_ucp_v1=1.0.0-KGRjYmYzMDgxYzcxNzVjNjRjNWFhMmNkOWQyN2NjOTM4N2M1NDZkZTUKIQiXt-GtkYzHBxDci6_OBhjvMSAMMLK3xZgGOAdA9AdIBBoCbGYiIDE5MTk1NjkxZGEwZGUwM2NmZTMyMzIxOTdkM2Y2ZGQx; ssid_ucp_v1=1.0.0-KGRjYmYzMDgxYzcxNzVjNjRjNWFhMmNkOWQyN2NjOTM4N2M1NDZkZTUKIQiXt-GtkYzHBxDci6_OBhjvMSAMMLK3xZgGOAdA9AdIBBoCbGYiIDE5MTk1NjkxZGEwZGUwM2NmZTMyMzIxOTdkM2Y2ZGQx; _bd_ticket_crypt_cookie=cc6dbb6407ec9831cf717295a8ce82f4; __security_server_data_status=1; login_time=1774962141011; publish_badge_show_info=%220%2C0%2C0%2C1774962141331%22; DiscoverFeedExposedAd=%7B%7D; FOLLOW_LIVE_POINT_INFO=%22MS4wLjABAAAAe7A941fbeLSkWpI6ZovUuvEtcDyzsHhi9Ex9ztHY9PQj-ktzw0K-LK5ba7FhFidu%2F1774972800000%2F0%2C1774962143301%2C0%22; SelfTabRedDotControl=%5B%5D; ttwid=1%7C0xA-gtk2dKc28QxEjX-Irkmq8KND--WFsuZf65uiOx8%7C1774962145%7C62792bc855327c0362c846abba4e0aa46423c844281cc977f568d44106a826f0; volume_info=%7B%22isUserMute%22%3Afalse%2C%22isMute%22%3Afalse%2C%22volume%22%3A0.5%7D; __security_mc_1_s_sdk_crypt_sdk=e0e739c7-4d2f-814e; __security_mc_1_s_sdk_cert_key=21c53584-45d2-b82e; __security_mc_1_s_sdk_sign_data_key_web_protect=92bdcb43-4d82-8539; stream_recommend_feed_params=%22%7B%5C%22cookie_enabled%5C%22%3Atrue%2C%5C%22screen_width%5C%22%3A1536%2C%5C%22screen_height%5C%22%3A864%2C%5C%22browser_online%5C%22%3Atrue%2C%5C%22cpu_core_num%5C%22%3A16%2C%5C%22device_memory%5C%22%3A8%2C%5C%22downlink%5C%22%3A10%2C%5C%22effective_type%5C%22%3A%5C%224g%5C%22%2C%5C%22round_trip_time%5C%22%3A0%7D%22; bd_ticket_guard_client_data=eyJiZC10aWNrZXQtZ3VhcmQtdmVyc2lvbiI6MiwiYmQtdGlja2V0LWd1YXJkLWl0ZXJhdGlvbi12ZXJzaW9uIjoxLCJiZC10aWNrZXQtZ3VhcmQtaXRlcmF0aW9uLXZlcnNpb24iOjIsImJkLXRpY2tldC1ndWFyZC1yZWUtcHVibGljLWtleSI6IkJCb3pLeEU4ZUl1YlJQWnJOQ0JLYnJUWWo3T1hJRDRNR1dtakxyL2pRRmd6eDNBcUt3Zm03bDU2YUdBQndIbHBJYXRsSDBxLy9EaTEraXZGN1oxU1RSTT09IiwiYmQtdGlja2V0LWd1YXJkLXdlYi12ZXJzaW9uIjoyfQ%3D%3D; home_can_add_dy_2_desktop=%221%22; biz_trace_id=5a8c2977; bd_ticket_guard_client_data_v2=eyJyZWVfcHVibGljX2tleSI6IkJCb3pLeEU4ZUl1YlJQWnJOQ0JLYnJUWWo3T1hJRDRNR1dtakxyL2pRRmd6eDNBcUt3Zm03bDU2YUdBQndIbHBJYXRsSDBxLy9EaTEraXZGN1oxU1RSTT0iLCJ0c19zaWduIjoidHMuMi4wODU3NDNiMGI5ZjE3ZWE1YjI0MDY1ODZlZTM1MzdiMjQzODRmNjg2MjhhYWQ5MWM1ZjBkMjZjZWZhMDU4ZDUzYzRmYmU4N2QyMzE5Y2YwNTMxODYyNGNlZGExNDkxMWNhNDA2ZGVkYmViZWRkYjJlMzBmY2U4ZDRmYTAyNTc1ZCIsInJlcV9jb250ZW50Ijoic2VjX3RzIiwicmVxX3NpZ24iOiIvU1RTdWl3Y3RaMXU3NzZGQTlpUnFkMzdZdElCamFjcGdhSXdoQmJ3VmdzPSIsInNlY190cyI6IiNnWUMyWVNqd1F4TUpqcUpzYjJzTVJtRE9xQ2JDUGRoSWxSaTQxdzR1TDg2YktobWhoemY4OU5HbmFWWHUifQ%3D%3D; playRecommendGuideTagCount=2; totalRecommendGuideTagCount=2; odin_tt=ebadd967deb490e29c40139fa782d65b843d462ae416fa782b338e6c4fc695612c25b550ea20354b58cd5793c8d54654ff33b93ce4ef901a5561d4fc214e1b50daaf49ff522278f0a048e8670365b905; download_guide=%221%2F20260331%2F0%22; IsDouyinActive=false"""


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
