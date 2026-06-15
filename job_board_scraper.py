from playwright.sync_api import sync_playwright
import csv

BASE_URL = "https://weworkremotely.com"
StART_URL = "https://weworkremotely.com/categories/remote-product-jobs"

def get_text(item, selector):
    if item.locator(selector).count() > 0:
        return item.locator(selector).text_content().strip()
    return ""
    
def get_attribute(item, selector, attr):
    if item.locator(selector).count() > 0:
        return item.locator(selector).get_attribute(attr) or ""
    return ""
    
#循环抓取每个job父元素里的title，company，location，tags_text，full_link并返回rows列表
def scrape_jobs(page):
    rows = []
    failed_rows = []
    
    #抓取所有父元素
    items = page.locator(".new-listing-container").all()

    #循环所有父元素抓取里面信息
    for index,item in enumerate(items, start=1):
        try:
            class_name = item.get_attribute("class") or ""
            
            #跳过广告
            if "listing-ad" in class_name:
                continue
            
            #定位job链接位置
            relative_link = get_attribute(item, "a.listing-link--unlocked","href")

            #二重保险，如果链接不是/remote-jobs/开头的，则跳过该链接
            if not relative_link.startswith("/remote-jobs/"):
                continue

            #在父元素基础上定位抓取title和company
            title = get_text(item, ".new-listing__header__title")
            company = get_text(item, ".new-listing__company-name")
    
            #判断是否存在公司位置元素，如果有则抓取
            location = get_text(item, ".new-listing__company-headquarters")

            #定位单个job所有标签并循环写入tags列表里
            tag_items = item.locator(".new-listing__categories__category").all()
            tags = []

            for tag in tag_items:
                tags.append(tag.text_content().strip())

            #讲tags列表合并成一个字符串，并用逗号隔开
            tags_text = ", ".join(tags)

            full_link = BASE_URL + relative_link

            rows.append([title,company,location,tags_text,full_link])
        

        except Exception as e:
            failed_rows.append([index,str(e)])
            continue

    return rows,failed_rows

#创建CSV文件循环写入rows列表的元素
def save_to_csv(rows,filename):
    with open(filename,"w", newline="", encoding="UTF-8-sig") as f:
        writer = csv.writer(f)
        writer.writerows(rows)

#
def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        #打开网页等待父元素加载
        page.goto(StART_URL, wait_until="domcontentloaded")
        page.wait_for_selector(".new-listing-container", timeout=10000)
        
        #抓取信息并存入rows列表
        rows ,failed_rows = scrape_jobs(page)

        job_header = [["job_title","company","location","tags","job_link"]]
        save_to_csv(job_header + rows,"data.csv")

        failed_header = [["item_index","error"]]
        save_to_csv(failed_header + failed_rows,"failed_jobs.csv")

        print(f"Scraped {len(rows)} jobs.")
        print(f"Failed {len(failed_rows)} items.")

        browser.close()

run()