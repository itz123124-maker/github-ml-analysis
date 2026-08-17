# Term 2 Data Science Project: Data Insights & Ethics Reflection

**Project:** GitHub Top Machine Learning Repositories Analysis  
**Author:** Beginner Python Developer  
**Environment:** Python 3.14 | Pandas | SQLite3 | Matplotlib  
**Dataset:** Top 100 Most-Starred GitHub Repositories tagged with `machine learning`  

---

## Part 1: Key Data Insights

### 1. Dominance of Python and the Notebook Ecosystem
* **Analysis:** Python stands out as the predominant primary language across the top machine learning repositories, accounting for **30 repositories** (average **26,546.77 stars**). When combined with **Jupyter Notebook** (**18 repositories**, average **17,524.56 stars**), Python-centric tooling represents nearly half of the entire top-100 dataset.
* **Context:** Foundational libraries such as `transformers` (164k+ stars), `scikit-learn` (66k+ stars), and `gradio` (43k+ stars) demonstrate that Python remains the industry standard for modeling, experimentation, and AI deployment. C++ (12 repositories, including `tensorflow` and performance-critical inference engines) maintains a high star average (~32,173 stars), serving as the underlying compute foundation.

### 2. High Star Concentration (Power-Law Distribution)
* **Analysis:** The dataset demonstrates severe positive skewness (power-law distribution) in star distribution:
  * **Top 2 Repositories:** `tensorflow` (~196,989 stars) and `transformers` (~164,193 stars) represent a massive share of total stars.
  * **Overall Average:** The average star count across all repositories is **~20,921 stars**, while the median and lower quartile sit significantly lower (with minimum entry at **~7,485 stars**).
  * **Ecosystem Hubs:** Beyond software frameworks, educational repositories and curated awesome-lists (`ML-For-Beginners` at ~89k stars, `awesome-machine-learning` at ~74k stars) capture immense community attention by acting as learning hubs.

### 3. Repository Creation Timeline & Community Growth
* **Analysis:** The yearly creation trend chart (`repo_creation_trends.png`) reveals a distinct wave:
  * **Acceleration Phase (2014–2015):** Steady initial growth (6 to 7 repos/year) as deep learning gained mainstream academic traction.
  * **Peak Surge (2016–2018):** Peak creation years for top-starred projects, reaching **18 repositories created in 2018** and **17 in 2017**.
  * **Accumulation Dynamics (2019–2024):** Newer repositories appear less frequently in the top-100 star rankings not because machine learning development slowed down, but because GitHub stars are cumulative over time. Established projects benefit from long-term compound growth and community network effects.

---

## Part 2: Ethics Reflection Questions

### Question 1: Verifying API Data Authenticity and Completeness
> **Reflection:** *How should data science practitioners ensure that data acquired through public web APIs is accurate, complete, and unbiased?*

**Response:**
1. **Query & Ranking Transparency:** When querying search endpoints (such as GitHub's `q=machine+learning&sort=stars`), the returned dataset reflects GitHub's specific indexing and search ranking algorithms. It is essential to recognize that keyword searches may include multi-domain curated lists while omitting highly relevant specialized repositories that lack the exact keyword in their descriptions or topic tags.
2. **API Schema Validation & Rate Limits:** Automated pipelines must validate HTTP response status codes, check rate-limit headers (`X-RateLimit-Remaining`), and inspect response payload structures before processing. Handling pagination errors or unannounced schema adjustments prevents silent data truncation.
3. **Cross-Validation:** For critical research, API data should be cross-referenced against independent sources (such as package registry download metrics from PyPI/Conda, commit frequencies, or peer-reviewed publication citations) rather than relying solely on social signals like star counts.

---

### Question 2: The Importance of Documenting Data Sources and Provenance
> **Reflection:** *Why is comprehensive documentation of data provenance, collection parameters, and timestamps essential for ethical data science?*

**Response:**
1. **Scientific Reproducibility:** Public repository metrics (stars, forks, open issues) fluctuate continuously. Recording exact query URLs, API headers, retrieval timestamps (e.g., `2026-08-17`), and version tags enables other researchers to replicate findings or trace data drift over time.
2. **Licensing and Legal Attribution:** Publicly visible code on GitHub does not automatically grant unrestricted reuse. Documenting repository licenses (e.g., MIT, Apache 2.0, BSD, or "No License") ensures compliance with intellectual property laws and attribution requirements.
3. **Data Provenance Accountability:** Maintaining an auditable trail (from raw JSON response to cleaned CSV and SQLite database) prevents unintentional data tampering and ensures downstream stakeholders understand any transformations or filtering steps applied during preprocessing.

---

### Question 3: The Impact of Inaccurate, Incomplete, or Missing Data
> **Reflection:** *What are the risks and consequences of propagating inaccurate or unhandled missing data into downstream models and decision-making systems?*

**Response:**
1. **Legal & Compliance Hazards:** A repository with missing license information (`No License` / null) defaults under standard copyright law to the author's exclusive rights. Misclassifying or ignoring missing licenses in open-source aggregation pipelines could lead developers to illegally adopt proprietary or legally ambiguous code.
2. **Distorted Analytical Conclusions:** Failing to handle missing values (e.g., null primary languages defaulted or unhandled) distorts descriptive statistics such as language market shares and averages. For instance, markdown-based guide repositories often return null for `language` on GitHub; treating them as software frameworks without cleaning skews software development insights.
3. **Algorithmic Bias in Machine Learning:** If metadata collected from APIs is used to train recommendation systems or ranking algorithms, uncleaned data and unrepresentative sampling perpetuate popularity bias—amplifying legacy mega-projects while suppressing innovative, emerging open-source contributors.
