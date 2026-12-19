from src.tools.tools import scrape_url, web_search
from src.pipelines.pipelines import run_reasearch_pipeline

# output = web_search("what is python?")
# print(output)

# output = web_search.invoke("what is python?")
# print(output)


# output = scrape_url('https://pynative.com/what-is-python')
# print(output)

# output = scrape_url.invoke('https://pynative.com/what-is-python')
# print(output)


topic = "The impace of AI on the job market in 2027"
output = run_reasearch_pipeline(topic=topic)