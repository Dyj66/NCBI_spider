import time
from selenium import webdriver
from bs4 import BeautifulSoup


def get_douban_top250(get_url):
    # 启动Safari浏览器
    driver = webdriver.Safari()
    # driver = webdriver.Chrome()
    driver.get(get_url)
    # 模拟页面滚动加载
    while True:
        last_height = driver.execute_script("return document.body.scrollHeight")
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)  # 等待加载
        new_height = driver.execute_script("return document.body.scrollHeight")
        if new_height == last_height:
            break  # 页面已经滚动到底部
        last_height = new_height
    html = driver.page_source

    # 关闭浏览器
    driver.quit()
    return html


if __name__ == '__main__':

    # 发送HTTP GET请求获取豆瓣电影Top250页面内容
    base_url = 'https://movie.douban.com/top250?start='
    headers = {
        "User-agent": 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36'}

    for i in range(10):
        get_url = base_url + str(i * 25)
        html = get_douban_top250(get_url)
        # print(html)

        # 使用Beautiful Soup解析页面内容
        soup = BeautifulSoup(html, 'html.parser')

        # 定位到包含电影条目的HTML元素
        movie_items = soup.find_all('div', class_='info')

        # 遍历电影条目并输出电影名称和评分
        for item in movie_items:
            movie_name = item.find('span', class_='title').text.strip()
            movie_rating = item.find('span', class_='rating_num').text.strip()
            print(f'电影：{movie_name}，评分：{movie_rating}')