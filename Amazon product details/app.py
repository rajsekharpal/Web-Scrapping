# This app scrap data of product from amazon website

from bs4 import BeautifulSoup
import requests
import lxml
import csv

url = 'https://www.amazon.in/Apple-iPhone-15-128-GB/dp/B0CHX1W1XY/ref=sr_1_1_sspa?crid=37HQQXQUU7SQI&dib=eyJ2IjoiMSJ9.LAOeCfRf5hGlewzXDbccdmj_2Dcms8p6tnd2jXAI_PQ2jxaiHGLt-9jMmKFSoG5OgWXMY5qJDMXG84i1maoe0RJdhm-Xmiykdp0ka9rhv8Ta371YWfFpARwGp8S_ZxuSQS1coO1vIUGkLgObzjOCiALE6Xn9JFRRAUyhSZlISxhh0ARVPyCweJ2uSn-vSVPAqBseI27Ed5xITyR97FDOfygbRZWled03LfnaukGEMX0.5W12xQj4b68Kz2NzRtVfr1OiSB8RvFqDwl1y1-_yXc8&dib_tag=se&keywords=iphone&qid=1759868433&sprefix=iphon%2Caps%2C200&sr=8-1-spons&sp_csd=d2lkZ2V0TmFtZT1zcF9hdGY&th=1'

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/125.0.0.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9",
    "Accept-Encoding": "gzip, deflate, br",
    "Dnt": "1",
    "Connection": "keep-alive"
}


# Capturing the response
response = requests.get(url,headers=headers)


if response.status_code == 200:
    #print(response.status_code)
    html_content = response.text
    
else:
    print('Error',response.status_code)

soup = BeautifulSoup(html_content,'lxml')
# print(soup.prettify())

product_title = soup.find('span',id='productTitle').text
product_price = soup.find('span',class_='a-price-whole').text
product_rating = soup.find('span',id='acrPopover').text
product_bp = soup.find('ul',class_="a-unordered-list a-vertical a-spacing-mini").text.strip()
product_review = soup.find('ul',id='cm-cr-dp-review-list').text
print(product_title)
print(product_price)
print(product_rating)
print(product_bp)
print('\n \n')
print(product_review)

# saving the data
with open('Amazon_iphone.csv',mode='w',newline='',encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(['product_title','product_price','product_rating','product_bp','product_review'])
    writer.writerow([product_title,product_price,product_rating,product_bp,product_review])
file.close()
print('data saved!')