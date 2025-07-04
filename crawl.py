# crawl.py
import argparse
from spider import ZhihuSpider, JuejinSpider  # ✅ 从 spider.py 中导入类

def main():
    spiders = {
        "zhihu": ZhihuSpider(),
        "juejin": JuejinSpider()
    }

    parser = argparse.ArgumentParser()
    parser.add_argument("site", help="站点名，如：zhihu / juejin")
    args = parser.parse_args()

    spider = spiders.get(args.site)
    if not spider:
        print(f"❌ 不支持的站点：{args.site}")
        return

    spider.run()

if __name__ == "__main__":
    main()
