# this app scrap data from the Booking.com

'''
give url & file name

Greetings
Start scraping
hotel name , price , location, ratings , review , links will be provided

After that file will be saved in csv file

'''

# libraries
import requests
import lxml
from bs4 import BeautifulSoup
import csv
import time
import random


# url ='https://www.booking.com/searchresults.html?ss=Darjeeling&ssne=Darjeeling&ssne_untouched=Darjeeling&efdco=1&label=gen173nr-10CAEoggI46AdIM1gEaGyIAQGYATO4ARfIAQzYAQPoAQH4AQGIAgGoAgG4ApSLm8cGwAIB0gIkYjk5NDdhOTctNWExMC00MzAzLTk2M2ItNGY2MTY2MDExNzY32AIB4AIB&aid=304142&lang=en-us&sb=1&src_elem=sb&src=searchresults&dest_id=-2094056&dest_type=city&checkin=2025-11-27&checkout=2025-11-30&group_adults=2&no_rooms=1&group_children=0'


def webscrapper(web_url,file_name):
    
    print('Thanks for sharing the url and file name\nStrarting the webscarpping!!')

    delay = random.randint(2,5)
     # to add delay..
    time.sleep(delay)

    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                    "AppleWebKit/537.36 (KHTML, like Gecko) "
                    "Chrome/125.0.0.0 Safari/537.36",
        "Accept-Language": "en-US,en;q=0.9",
        "Accept-Encoding": "gzip, deflate, br",
        "Dnt": "1",
        "Connection": "keep-alive"
    }
   


    response = requests.get(web_url,headers=headers)

    if response.status_code == 200:  
        print('Connected to the website')
        # decoding the compressed html response
        html_content = response.content.decode('utf-8',errors='ignore')

        # soup creation
        soup = BeautifulSoup(html_content,'lxml')
        print(soup.prettify())

        # main container
        hotel_divs = soup.find_all('div',role="listitem")
        # print(hotel_divs)
        
        with open(f'{file_name}.csv',mode = 'w',newline = '',encoding = 'utf-8') as file:
            writer = csv.writer(file)

            # adding the header
            
            writer.writerow(['hotel_name','location','discounted_price','rating','rating_out_of_10','review','link'])


            for hotel in hotel_divs:
                
                hotel_name = hotel.find('div',class_="b87c397a13 a3e0b4ffd1").text.strip()
                
                hotel_name if hotel_name else 'NA'

                location = hotel.find('span',class_="d823fbbeed f9b3563dd4").text.strip()

                location if location else 'NA'

                discounted_price = hotel.find('span',class_="b87c397a13 f2f358d1de ab607752a2").text.replace('₹','')

                discounted_price if discounted_price else 'NA'

                rating = hotel.find('div',class_="f63b14ab7a f546354b44 becbee2f63").text.strip()
                rating if rating else 'NA' 

                rating_out_of_10 = hotel.find('div',class_="f63b14ab7a dff2e52086").text.strip()

                rating_out_of_10 if rating_out_of_10 else 'NA'

                review = hotel.find('div',class_="fff1944c52 fb14de7f14 eaa8455879").text.strip() 

                review if review else 'NA'

                # getting the link
                link = hotel.find('a',href = True).get('href')
                
                link if link else 'NA'

                #Saving the file
                writer.writerow([hotel_name,location,discounted_price,rating,rating_out_of_10,review,link])

        # print(hotel_name)
        # print(location)
        # print(discounted_price) 
        # print(rating)
        # print(rating_out_of_10) 
        # print(review)
        # print(link) 
        # print(' ') 

    else:    

        print('Connection failed! ',response.status_code)


if __name__ == '__main__':
    url = input('Enter the Url: ')
    fn= input("Ente the file name!: ")

    webscrapper(url,fn)