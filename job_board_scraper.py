from playwright.sync_api import sync_playwright
import csv

BASE_URL = "https://weworkremotely.com"
StART_URL = "https://weworkremotely.com/categories/remote-product-jobs"

#循环抓取每个job父元素里的title，company，location，tags_text，full_link并返回rows列表
def scrape_jobs(page):
    rows = []
    
    #抓取所有父元素
    items = page.locator(".new-listing-container").all()

    #循环所有父元素抓取里面信息
    for item in items:
        class_name = item.get_attribute("class") or ""
        
        #跳过广告
        if "listing-ad" in class_name:
            continue
        
        #定位job链接位置
        link_locator = item.locator("a.listing-link--unlocked")

        #如果没有链接则跳过
        if link_locator.count() == 0:
            continue
        
        #抓取job链接
        relative_link = link_locator.get_attribute("href")

        #二重保险，如果链接不是/remote-jobs/开头的，则跳过该链接
        if not relative_link.startswith("/remote-jobs/"):
            continue

        #在父元素基础上定位抓取title和company
        title = item.locator(".new-listing__header__title").text_content().strip()
        company = item.locator(".new-listing__company-name").text_content().strip()

        #判断是否存在公司位置元素，如果有则抓取
        if item.locator(".new-listing__company-headquarters").count() > 0:
            location = item.locator(".new-listing__company-headquarters").text_content().strip()
        else:
            location = ""

        #定位单个job所有标签并循环写入tags列表里
        tag_items = item.locator(".new-listing__categories__category").all()
        tags = []

        for tag in tag_items:
            tags.append(tag.text_content().strip())

        #讲tags列表合并成一个字符串，并用逗号隔开
        tags_text = ", ".join(tags)

        full_link = BASE_URL + relative_link

        rows.append([title,company,location,tags_text,full_link])

    return rows

#创建CSV文件循环写入rows列表的元素
def save_to_csv(rows,filename):
    with open(filename,"w", newline="", encoding="UTF-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(["job_title","company","location","tags","job_link"])

        for row in rows:
            writer.writerow(row)

#
def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        #打开网页等待父元素加载
        page.goto(StART_URL, wait_until="domcontentloaded")
        page.wait_for_selector(".new-listing-container", timeout=10000)
        
        #抓取信息并存入rows列表
        rows = scrape_jobs(page)
        #将rows列表的信息循环写入CSV
        save_to_csv(rows, "data.csv")

        print(f"Scraped {len(rows)} jobs.")

        browser.close()

run()