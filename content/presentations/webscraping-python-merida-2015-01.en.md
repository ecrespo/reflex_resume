---
paginate: true
footer: "Webscraping with Python · #MéridaTechMeetup 2015 · Ernesto Crespo"
---

<!-- _class: lead -->

# #MéridaTechMeetup

Data extraction with Python (webscraping)
Ernesto Crespo
Blog: http://blog.crespo.org.ve Blog: http://ecrespo.github.io Github: https://github.com/ecrespo
Bitbucket https://bitbucket.org/ecrespo Twitter: https://twitter.com/_seraph1

---

## #MéridaTechMeetup

- Data extraction with Python (webscraping)
- "We are like dwarfs on the shoulders of giants. We can see more, and farther than they, not because of the keenness of our sight nor the height of our body, but because we are lifted up by their great stature."
- Bernard of Chartres
- "Data extraction with Python (webscraping)" by Ernesto Crespo is licensed under a Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International License.

---

## #MéridaTechMeetup

- Data extraction with Python (webscraping)
- Agenda:
- What is webscraping?
- What is Python? Open Government
- Open Data
- Python tools for extracting data from web pages Extracting data with Beautiful Soup 4
- Extracting data with Pyquery Extracting data with Scrapperwiki
- Extracting data with Webscraping
- Extracting data with the Scrapy Framework Community initiatives

---

## #MéridaTechMeetup

- What is webscraping?
- It is the process of automatically collecting or extracting data from web pages; it is a very active and evolving field that shares goals with the semantic web,
- text processing, artificial intelligence, and human-computer interaction.

---

## #MéridaTechMeetup

- What is Python?
- An interpreted, multi-paradigm programming language that supports object-oriented, imperative, and, to a lesser extent, functional programming. It uses dynamic typing and is cross-platform.
- It is managed by the Python Software Foundation and has an open-source Python Software Foundation License that is compatible with the GNU General Public License.
- http://www.python.org

---

## #MéridaTechMeetup

- Open Government:
- Open Data Open Processes Social Networks Collaboration
- Citizen participation

---

## #MéridaTechMeetup

- Open Data (Linked Data):
- It is a philosophy and practice aimed at making certain data
- freely available to everyone, without copyright, patent, or other control restrictions.

---

## #MéridaTechMeetup

- But so far there isn't much open data...

---

## #MéridaTechMeetup

- Python tools for extracting data from web pages
- Urllib and urlopen Beautiful Soup 4
- Python Mechanize (based on Perl Mechanize)
- Pyquery Scrapermark ScrapperWiki Webscraping
- Scrapy: Framework for automated data extraction Selenium (for the next version of the presentation)

---

## #MéridaTechMeetup

- Site to extract data from: www.timeanddate.com

---

## #MéridaTechMeetup

- Site to extract data from: www.timeanddate.com

---

## #MéridaTechMeetup

- Site to extract data from: www.timeanddate.com

---

## #MéridaTechMeetup

- Site to extract data from: www.timeanddate.com with Beautiful Soup 4
- #!/usr/bin/env python
- # Import urllib2 and BeautifulSoup import urllib2
- from BeautifulSoup import BeautifulSoup
- # Create the instance and open the timeanddate URL
- # looking up sunrise time information in Venezuela
- soup = BeautifulSoup(urllib2.urlopen( 'http://www.timeanddate.com/worldclock/astronomy.html?n=58').read())
- # Look for the table tag, then its class, and retrieve the contents # of each column in the table.
- for row in soup('table', {'class': 'spad'})[0].tbody('tr'): tds = row('td')
- # Display the date and sunrise time

<!-- print tds[0].string, tds[1].string | The execution output is as follows: | 23 Oct 2013 05:47 | 24 Oct 2013 05:47 | 25 Oct 2013 05:47 | 26 Oct 2013 05:48 | 27 Oct 2013 05:48 | 28 Oct 2013 05:48 | 29 Oct 2013 05:48 -->

---

## #MéridaTechMeetup

- Site to extract data from: www.timeanddate.com with pyquery
- #!/usr/bin/env python
- # Import pyquery from pyquery import *
- # Create the PyQuery class instance passing the # timeanddate URL.
- html = PyQuery(url=' http://www.timeanddate.com/worldclock/astronomy.html?n=58') # Look for the HTML table tag.
- # Retrieve all elements of the table.
- trs = html('table.spad tbody tr')
- # Display the table elements. print trs
- # Iterate over the table elements for tr in trs:
- tds = tr.getchildren()

<!-- print tds[1].text, tds[2].text | The script execution output is shown below: 05:47 17:36 | 05:47 17:36 | 05:48 17:35 | 05:48 17:34 -->

---

## #MéridaTechMeetup

- Site to extract data from: www.timeanddate.com with ScrapperWiki
- #!/usr/bin/env python # Import scraperwiki
- import scraperwiki # Import lxml.html import lxml.html
- # URL of the timeanddate page with # Venezuela info.
- url = " http://www.timeanddate.com/worldclock/astronomy.html?n=58 "
- # Create the scrape instance passing the # URL of the site to extract information from.
- html = scraperwiki.scrape(url)
- # Parse the page HTML code root = lxml.html.fromstring(html)
- # Create a list that will store the dictionaries containing # the needed information
- lista = []

<!-- # Look for the tbody and tr HTML tags. | # This generates a list with the tbody contents. This # list is then iterated over | for tr in root.cssselect("tbody tr "): | # Select the information inside # the td HTML tag | tds = tr.cssselect("td") | # Store the information in a dictionary | Datos = { 'fecha': tds[0].text_content(), 'amanecer': tds[1].text_content(), 'atardecer': tds[2].text_content() } # Append the data to the list | lista.append(datos) | # Display the list on screen for i in lista: | print i | Script execution output below: | {'fecha': '26 Oct 2013', 'atardecer': '17:35', 'amanecer': '05:48'} | {'fecha': '27 Oct 2013', 'atardecer': '17:35', 'amanecer': '05:48'} | {'fecha': '28 Oct 2013', 'atardecer': '17:35', 'amanecer': '05:48'} | {'fecha': '29 Oct 2013', 'atardecer': '17:34', 'amanecer': '05:48'} | {'fecha': '30 Oct 2013', 'atardecer': '17:34', 'amanecer': '05:48'} | {'fecha': '31 Oct 2013', 'atardecer': '17:34', 'amanecer': '05:48'} | {'fecha': '1 Nov 2013', 'atardecer': '17:33', 'amanecer': '05:49'} -->

---

## #MéridaTechMeetup

- Site to extract data from: www.timeanddate.com with Webscraping
- #!/usr/bin/env python
- # Import download and xpath from webscraping from webscraping import download, xpath
- # Define the Download instance D = download.Download()
- # Fetch sunrise and sunset information in # Venezuela from the timeanddate page.
- html = D.get( 'http://www.timeanddate.com/worldclock/astronomy.html?n=58')
- # Search the information in the displayed table.
- for row in xpath.search(html, '//table[@class="spad"]/tbody/tr'): # Search the row for the /td tag
- cols = xpath.search(row, '/td')
- # Display the information on screen

<!-- print 'Amanecer: %s, Atardecer: %s' % (cols[1], cols[2]) | Below is the script execution output: Amanecer: 05:47, Atardecer: 17:36 | Amanecer: 05:47, Atardecer: 17:36 | Amanecer: 05:48, Atardecer: 17:35 | Amanecer: 05:48, Atardecer: 17:34 -->

---

## #MéridaTechMeetup

- Extracting data with the Scrapy Framework
- Extracting data from web pages with Scrapy http://blog.crespo.org.ve/2015/01/extraccion-de-datos-de-paginas- web- con.html Extracting data from web pages with Scrapy and MongoDB http://blog.crespo.org.ve/2015/01/extraccion-de-datos-de-paginas- web- con_2.html

---

## #MéridaTechMeetup

- Community initiatives

---

## #MéridaTechMeetup

- Community initiatives

---

## #MéridaTechMeetup

- Questions?
- "If I have seen further, it is by standing on the shoulders of giants." Isaac Newton
- Download the presentation:
- http://www.slideshare.net/ecrespo/ley- de- infogobierno-antecedentes-situacin- actual- y-lo- que-se-espera- a-futuro Blog: http://blog.crespo.org.ve/search/label/webscraping
