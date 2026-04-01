import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

# from bs4 import BeautifulSoup
# import re



def get_NC_html_content_linux(url):

    # 编号一 linux 需要 mac不需要
    # driver_path = '/home/ecs-user/flaskenv/drivers/chromedriver-linux64/chromedriver'

    chrome_options = Options()
    chrome_options.add_argument("--no-sandbox")  # 禁用沙箱
    chrome_options.add_argument("--disable-dev-shm-usage")  # 禁用/dev/shm用法，防止内存不足
    chrome_options.add_argument("--headless")  # 启用无头模式
    chrome_options.add_argument("--disable-gpu")  # 禁用GPU加速
    chrome_options.add_argument("--window-size=1920x1080")  # 设置窗口大小
    #编号一 linux 需要 mac不需要
    # driver = webdriver.Chrome(executable_path=driver_path, options=chrome_options)
    driver = webdriver.Safari()

    driver.implicitly_wait(20)
    driver.get(url)

    # 模拟页面滚动加载
    while True:
        last_height = driver.execute_script("return document.body.scrollHeight")
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)  # 等待加载
        new_height = driver.execute_script("return document.body.scrollHeight")
        if new_height == last_height:
            break  # 页面已经滚动到底部
        last_height = new_height

    html_content = driver.page_source

    driver.quit()

    return html_content



def save_NC_html_content(html_content, file_name='spider_selenium.html'):
    # 将 HTML 内容写入文件
    with open(file_name, 'w', encoding='utf-8') as file:
        file.write(html_content)



def get_fasta_html_content(url):
    driver = webdriver.Safari()
    driver.get(url)

    # 模拟页面滚动加载
    while True:
        last_height = driver.execute_script("return document.body.scrollHeight")
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(5)  # 等待加载
        new_height = driver.execute_script("return document.body.scrollHeight")
        if new_height == last_height:
            break  # 页面已经滚动到底部
        last_height = new_height

    fasta_html_content = driver.page_source
    driver.quit()
    return fasta_html_content


def save_fasta_html_content(fasta_html_content, file_name='spider_fasta.html'):
    # 将 fasta HTML 内容写入文件
    with open(file_name, 'w', encoding='utf-8') as file:
        file.write(fasta_html_content)

# get_NC_html_content("https://www.baidu.com")