from src.tools.tools import scrape_url, web_search

# output = web_search("what is python?")
# print(output)

output = web_search.invoke("what is python?")
print(output)


# output = scrape_url('https://pynative.com/what-is-python')
# print(output)

output = scrape_url.invoke('https://pynative.com/what-is-python')
print(output)