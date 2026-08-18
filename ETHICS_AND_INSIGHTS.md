# GitHub Machine Learning Data Project

## 1. Main Findings and Insights

* **Python is the top language:**
Python and Jupyter notebook make up almost half of the Top 100 Repos. Big libraries like scikit-learn and transformers show that most People in ML use Python for their main work. C++ also did show up in the top list for fast, low level projects (For Example, TensorFlow)
* **Stars are concentrated at the top:** A couple of huge projects like TensorFlow with almost 200k stars, pull the average way up. The average star count was around 20,000, but most repos in the list have between 8,000 and 30,000 stars.
* **Creation years:** Looking at the year chart, most of the top rated repos were created between 2016 and 2018. Older repos had significantly more time to collect stars which is why newer repos from more recent years didn't show up as much in the top 100 list.

---

## 2. Ethics Reflection

### Why is it important to verify data collected from public APIs?
Public APIs do not always return perfect data. Sometimes requests get cut off by stuff like rate limits, empty fields and other similar stuff. Checking the row count, looking for missing values, and verifying columns before analyzing ensures that your final charts and SQL Cueries are truly accurate.

### Why should data analysts document the source of their data?
Documenting where data comes from is extremely important so other people can look at your work, run the exact same query, and get the same results. It also helps track when the data was downloaded, and makes sure you are respecting copyright and licensing rules for the code you analyzed.

### How can missing or inaccurate data affect data analysis and decision-making?
If data has missing values or duplicate rows that don't get cleaned, all the summary stats (like averages and counts) will be wrong. For example, if you do not handle missing license data, a team might accidentally use software that isn't open-source, or make bad decisions based on fake language popularity numbers.
