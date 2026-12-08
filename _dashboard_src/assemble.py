import json, os
SITE = "C:/Users/habib/OneDrive/Desktop/BOOTCAMP FILE/site/"
DATA = "C:/Users/habib/AppData/Local/Temp/claude/s/911010159744/scratchpad/data/"
META = {
 "capstone-1": ("Capstone 1: Bright Automotive Prediction", "Does a customer's salary predict the price of the car they buy? Explore buyers, car makes and a simple price model.", "bright_automotive_company.csv"),
 "capstone-2": ("Capstone 2: Airline Delay Cause", "Why are US flights delayed, which carriers and airports are most affected, and when? Interactive answers from the airline delay data.", "Airline_Delay_Cause.csv"),
 "labour-earning": ("Labour Earning Prediction", "How do education, age, race and marital status relate to worker earnings in 1974, 1975 and 1978?", "LabourTrainingEvaluationData.csv"),
 "viva-credit": ("Viva Credit Analysis", "Which customers default on their credit card payments, and which model finds them best?", "viva_credit.csv"),
 "zomato": ("Zomato Country Analysis", "Top restaurants, cuisines, ratings and prices across cities and countries.", "zomato.csv"),
}
for k, (title, desc, csv) in META.items():
    body = open(SITE + "_src/" + k + ".html", encoding="utf8").read()
    data = open(DATA + k + ".json", encoding="utf8").read().replace("</", "<\/")
    body = body.replace("/*DATA*/", data)
    html = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · Dashboard</title>
<meta name="description" content="{desc}">
<link rel="stylesheet" href="../assets/style.css">
<script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.7/dist/chart.umd.min.js"></script>
<script src="../assets/app.js" defer></script>
</head><body>
<div class="top"><a class="back" href="../">← All projects</a>
<div class="links"><a href="./">Notebook</a><a href="{csv}">Data (CSV)</a></div></div>
<header class="hero"><h1>{title}</h1><p>{desc}</p></header>
<main>
{body.split("<script>")[0]}
</main>
<footer>Figures are computed from the project's CSV using the same cleaning steps as the notebook. Model scores are the ones recorded in the notebook.</footer>
<script>window.addEventListener('DOMContentLoaded',function(){{
{body.split("<script>")[1].split("</script>")[0]}
}});</script>
</body></html>'''
    open(SITE + k + "/dashboard.html", "w", encoding="utf8").write(html)
    print(k, len(html)//1024, "KB")
