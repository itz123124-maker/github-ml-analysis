SELECT 
    name, 
    owner, 
    language, 
    stars, 
    forks
FROM Repositories
WHERE stars > 10000
ORDER BY stars DESC;

SELECT 
    name, 
    owner, 
    language, 
    stars, 
    license
FROM Repositories
WHERE name LIKE '%Machine%'
ORDER BY stars DESC;

SELECT 
    name, 
    owner, 
    language, 
    stars, 
    forks
FROM Repositories
WHERE (language = 'Python' OR language = 'Jupyter Notebook')
  AND stars > 50000
ORDER BY stars DESC;

SELECT 
    name, 
    owner, 
    license, 
    stars, 
    language
FROM Repositories
WHERE NOT (license = 'No License')
  AND stars > 40000
ORDER BY stars DESC;

SELECT 
    name, 
    owner, 
    language, 
    stars, 
    forks, 
    open_issues
FROM Repositories
ORDER BY stars DESC
LIMIT 10;

SELECT 
    COUNT(*) AS total_repositories,
    ROUND(AVG(stars), 2) AS average_stars,
    MAX(stars) AS max_stars,
    MIN(stars) AS min_stars
FROM Repositories;

SELECT 
    language,
    COUNT(*) AS repo_count,
    ROUND(AVG(stars), 2) AS avg_stars
FROM Repositories
GROUP BY language
HAVING repo_count > 5
ORDER BY repo_count DESC;
