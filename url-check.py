# 1. 导入 requests 库：用来访问网页、检测链接是否可用
import requests

# 2. 导入多线程库：让脚本可以同时检测多个链接，速度更快
from concurrent.futures import ThreadPoolExecutor

# 3. 设置请求头：模拟浏览器访问，防止被网站拦截
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}

# 4. 这里放你要检测的所有链接，每行一个，粘贴进来即可
url_list = """
https://yusen.cc.cd/invite/51e8af
https://yusen.cc.cd/invite/50cc6a
https://yusen.cc.cd/invite/1a230e
"""

# 5. 处理链接：把上面的文字按行拆分，去掉空行和多余空格，变成一个链接列表
urls = [u.strip() for u in url_list.strip().splitlines() if u.strip()]

# 6. 定义一个函数：功能是检测 单个链接 是否可用
def check_url(url):
    try:
        # 7. 访问这个链接，设置8秒超时，拿到网页内容
        res = requests.get(url, headers=headers, timeout=8)
        
        # 8. 判断：如果网页里没有“失效”“不存在”，说明链接可用
        if "链接已失效" not in res.text and "不存在" not in res.text:
            return f"✅ 可注册：{url}"
        else:
            return f"❌ 已失效：{url}"
    
    # 9. 如果访问出错（比如打不开网站），返回无法访问
    except:
        return f"⚠️ 无法访问：{url}"

# 10. 程序主入口：代码从这里开始正式运行
if __name__ == "__main__":
    print("正在批量检测链接...\n")
    
    # 11. 开启多线程：同时检测15个链接，速度更快
    with ThreadPoolExecutor(max_workers=15) as executor:
        # 12. 把所有链接交给检测函数，开始批量检测
        results = list(executor.map(check_url, urls))
    
    # 13. 循环打印每一个链接的检测结果
    for result in results:
        print(result)
    
    # 14. 运行完暂停，不让窗口一闪而过
    input("\n检测完成！按回车键退出")