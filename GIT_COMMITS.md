# План истории Git (10+ коммитов)

Выполняйте команды из корня проекта. Коммиты делайте по мере добавления файлов/функций, а не одним коммитом в конце.

1. `git add README.md .gitignore && git commit -m "initialize sales analysis project"`
2. `git add data/README.md download_data.py && git commit -m "add open dataset download instructions"`
3. `git add src/load_data.py src/__init__.py && git commit -m "add csv reader"`
4. `git add src/analysis.py && git commit -m "calculate sales totals and category leaders"`
5. `git add src/analysis.py && git commit -m "add monthly sales aggregation"`
6. `git add src/analysis.py && git commit -m "add city comparison and derived metric"`
7. `git add src/analysis.py && git commit -m "add numpy arrays and boolean mask"`
8. `git add src/analysis.py && git commit -m "add matplotlib charts"`
9. `git add dashboard/DATALENS_GUIDE.md dashboard/LINK.txt && git commit -m "document datalens dashboard"`
10. `git add report.md requirements.txt && git commit -m "add project report and dependencies"`
11. После создания скриншота: `git add dashboard/dashboard.png && git commit -m "add published dashboard screenshot"`
12. После запуска и проверки: `git add results/answers.txt charts/ && git commit -m "add generated analysis results"`

Перед первым коммитом настройте имя и почту Git:
`git config --global user.name "Krasikov Andrey"`
`git config --global user.email "YOUR_EMAIL"`
