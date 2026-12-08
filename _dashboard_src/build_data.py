import json, os, sys
import numpy as np, pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import r2_score, mean_squared_error, confusion_matrix, roc_auc_score, classification_report

SITE = r"C:/Users/habib/OneDrive/Desktop/BOOTCAMP FILE/docs/"
OUT = r"C:/Users/habib/AppData/Local/Temp/claude/s/911010159744/scratchpad/data/"
os.makedirs(OUT, exist_ok=True)

def r(x, n=2):
    return None if pd.isna(x) else round(float(x), n)

def save(name, obj):
    with open(OUT + name + ".json", "w", encoding="utf8") as f:
        json.dump(obj, f, ensure_ascii=False, separators=(",", ":"))
    print(name, os.path.getsize(OUT + name + ".json") // 1024, "KB")

def hist(s, bins, rng=None):
    c, e = np.histogram(s.dropna(), bins=bins, range=rng)
    return {"edges": [round(float(x), 2) for x in e], "counts": [int(x) for x in c]}

# ---------------------------------------------------------------- capstone-1
def capstone1():
    df = pd.read_csv(SITE + "capstone-1/bright_automotive_company.csv")
    df["Gender"] = df["Gender"].replace({"Femal": "Female", "Femle": "Female"})
    df["Make"] = df["Make"].replace({"?": "Unknown"})
    X = df[["Total_salary"]]; y = df[["Price"]]
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, random_state=42)
    lr = LinearRegression().fit(Xtr, ytr)
    pred = lr.predict(Xte)
    r2 = r2_score(yte, pred); rmse = mean_squared_error(yte, pred) ** 0.5
    print("c1 r2", r2, "rmse", rmse, "corr", df["Total_salary"].corr(df["Price"]))
    samp = df.sample(500, random_state=1)
    prof = df["Profession"].fillna("Unknown").value_counts()
    make = df["Make"].value_counts()
    mk = df.groupby("Make")["Price"].mean().round(0)
    pr = df.groupby(df["Profession"].fillna("Unknown"))["Price"].mean().round(0)
    gen = df["Gender"].value_counts()
    sal_bins = pd.cut(df["Total_salary"], [0, 40000, 60000, 80000, 100000, 120000, 1e9],
                      labels=["<40k", "40-60k", "60-80k", "80-100k", "100-120k", "120k+"])
    avg_by_sal = df.groupby(sal_bins, observed=True)["Price"].mean().round(0)
    edu = df.groupby("Education")["Price"].mean().round(0)
    out = {
        "rows": int(len(df)), "cols": int(df.shape[1]),
        "avg_price": r(df["Price"].mean(), 0), "avg_salary": r(df["Total_salary"].mean(), 0),
        "corr": r(df["Total_salary"].corr(df["Price"]), 3),
        "r2": r(r2, 4), "rmse": r(rmse, 0),
        "coef": r(lr.coef_[0][0], 4), "intercept": r(lr.intercept_[0], 2),
        "xmin": r(df["Total_salary"].min(), 0), "xmax": r(df["Total_salary"].max(), 0),
        "scatter": [[int(a), int(b)] for a, b in zip(samp["Total_salary"], samp["Price"])],
        "prof": {"labels": list(prof.index), "values": [int(v) for v in prof.values]},
        "make": {"labels": list(make.index), "values": [int(v) for v in make.values]},
        "make_price": {"labels": list(mk.index), "values": [int(v) for v in mk.values]},
        "prof_price": {"labels": list(pr.index), "values": [int(v) for v in pr.values]},
        "gender": {"labels": list(gen.index), "values": [int(v) for v in gen.values]},
        "sal_price": {"labels": [str(i) for i in avg_by_sal.index], "values": [int(v) for v in avg_by_sal.values]},
        "edu_price": {"labels": list(edu.index), "values": [int(v) for v in edu.values]},
        "price_hist": hist(df["Price"], 12, (0, float(df["Price"].quantile(.99)))), "price_p99": r(df["Price"].quantile(.99), 0), "price_max": r(df["Price"].max(), 0), "price_over": int((df["Price"] > df["Price"].quantile(.99)).sum()), "sal_hist": hist(df["Total_salary"], 12),
        "missing": {k: int(v) for k, v in df.isnull().sum().items() if v > 0},
        "age_mean": r(df["Age"].mean(), 1),
    }
    save("capstone-1", out)

# ---------------------------------------------------------------- capstone-2
def capstone2():
    d = pd.read_csv(SITE + "capstone-2/Airline_Delay_Cause.csv")
    num = d.select_dtypes(include=np.number).columns
    d[num] = d[num].fillna(d[num].median())
    cat = d.select_dtypes(include="object").columns
    d[cat] = d[cat].fillna(d[cat].mode().iloc[0])
    d["date"] = pd.to_datetime(d[["year", "month"]].assign(day=1))
    # carrier table
    g = d.groupby("carrier_name").agg(flights=("arr_flights", "sum"), delayed=("arr_del15", "sum"),
                                     cancelled=("arr_cancelled", "sum"), delay_min=("arr_delay", "sum"),
                                     avg_delay_rec=("arr_delay", "mean"))
    g["delay_pct"] = g["delayed"] / g["flights"] * 100
    g["cancel_pct"] = g["cancelled"] / g["flights"] * 100
    g["min_per_flight"] = g["delay_min"] / g["flights"]
    g = g.sort_values("flights", ascending=False)
    carriers = [{"name": n, "flights": int(x.flights), "delayed": int(x.delayed), "delay_pct": r(x.delay_pct, 1),
                 "cancel_pct": r(x.cancel_pct, 2), "min_per_flight": r(x.min_per_flight, 1),
                 "avg_delay_rec": r(x.avg_delay_rec, 0)} for n, x in g.iterrows()]
    # monthly series
    mt = d.groupby("date")["arr_del15"].sum()
    dates = [x.strftime("%Y-%m") for x in mt.index]
    per = {}
    for n in g.index[:12]:
        s = d[d.carrier_name == n].groupby("date")["arr_del15"].sum().reindex(mt.index).fillna(0)
        per[n] = [int(v) for v in s.values]
    # causes
    cause_ct = d[["carrier_ct", "weather_ct", "nas_ct", "security_ct", "late_aircraft_ct"]].sum()
    cause_min = d[["carrier_delay", "weather_delay", "nas_delay", "security_delay", "late_aircraft_delay"]].sum()
    cause_names = ["Carrier", "Weather", "NAS (air traffic)", "Security", "Late aircraft"]
    avg_ct = d[["carrier_ct", "weather_ct", "nas_ct", "security_ct", "late_aircraft_ct"]].mean()
    # airports
    ap = d.groupby("airport").agg(flights=("arr_flights", "sum"), delayed=("arr_del15", "sum"))
    ap = ap[ap.flights > 20000]
    ap["pct"] = ap.delayed / ap.flights * 100
    ap_top = ap.sort_values("pct", ascending=False).head(15)
    ap_best = ap.sort_values("pct").head(15)
    # seasonality
    sm = d.groupby("month").agg(f=("arr_flights", "sum"), x=("arr_del15", "sum"))
    season = [r(a / b * 100, 1) for a, b in zip(sm.x, sm.f)]
    # yearly
    ym = d.groupby("year").agg(f=("arr_flights", "sum"), x=("arr_del15", "sum"), c=("arr_cancelled", "sum"))
    yearly = {"years": [int(y) for y in ym.index], "delay_pct": [r(a / b * 100, 1) for a, b in zip(ym.x, ym.f)],
              "cancel_pct": [r(a / b * 100, 2) for a, b in zip(ym.c, ym.f)]}
    # correlation (raw, numeric delay columns)
    cols = ["arr_flights", "arr_del15", "carrier_delay", "weather_delay", "nas_delay", "security_delay",
            "late_aircraft_delay", "arr_delay"]
    corr = d[cols].corr()["arr_delay"].drop("arr_delay").round(2)
    out = {
        "rows": int(len(d)), "carriers_n": int(d.carrier.nunique()), "airports_n": int(d.airport.nunique()),
        "years": f"{int(d.year.min())}-{int(d.year.max())}",
        "flights": int(d.arr_flights.sum()), "delayed": int(d.arr_del15.sum()),
        "delay_pct": r(d.arr_del15.sum() / d.arr_flights.sum() * 100, 1),
        "cancel_pct": r(d.arr_cancelled.sum() / d.arr_flights.sum() * 100, 2),
        "carriers": carriers, "dates": dates, "monthly_total": [int(v) for v in mt.values], "monthly_by_carrier": per,
        "cause_names": cause_names, "cause_ct": [int(v) for v in cause_ct.values],
        "cause_min": [int(v) for v in cause_min.values], "avg_ct": [r(v, 2) for v in avg_ct.values],
        "ap_worst": {"labels": list(ap_top.index), "values": [r(v, 1) for v in ap_top.pct]},
        "ap_best": {"labels": list(ap_best.index), "values": [r(v, 1) for v in ap_best.pct]},
        "season": season, "yearly": yearly,
        "corr": {"labels": list(corr.index), "values": [float(v) for v in corr.values]},
        "missing_before": {"arr_del15": 443, "other_cols": 240},
    }
    print("c2 delay pct", out["delay_pct"], "cancel", out["cancel_pct"])
    save("capstone-2", out)

# ---------------------------------------------------------------- labour
def labour():
    d = pd.read_csv(SITE + "labour-earning/LabourTrainingEvaluationData.csv")
    E = ["Earnings_1974", "Earnings_1975", "Earnings_1978"]
    def grp(col, order=None):
        g = d.groupby(col)[E].mean().round(0)
        n = d[col].value_counts()
        if order: g = g.loc[order]
        return {"labels": [str(i) for i in g.index], "e74": [int(v) for v in g[E[0]]], "e75": [int(v) for v in g[E[1]]],
                "e78": [int(v) for v in g[E[2]]], "n": [int(n[i]) for i in g.index]}
    edu_order = ["LessThanHighSchool", "HighSchool", "Intermediate", "graduate", "PostGraduate"]
    ageb = pd.cut(d.Age, [15, 24, 34, 44, 54, 100], labels=["16-24", "25-34", "35-44", "45-54", "55+"])
    d["ageb"] = ageb
    out = {
        "rows": int(len(d)), "avg_age": r(d.Age.mean(), 1),
        "avg": {"e74": r(d.Earnings_1974.mean(), 0), "e75": r(d.Earnings_1975.mean(), 0), "e78": r(d.Earnings_1978.mean(), 0)},
        "median": {"e74": r(d.Earnings_1974.median(), 0), "e75": r(d.Earnings_1975.median(), 0), "e78": r(d.Earnings_1978.median(), 0)},
        "zero": {"e74": r((d.Earnings_1974 == 0).mean() * 100, 1), "e75": r((d.Earnings_1975 == 0).mean() * 100, 1), "e78": r((d.Earnings_1978 == 0).mean() * 100, 1)},
        "nodeg_pct": r(d.Nodeg.mean() * 100, 1),
        "edu": grp("Eduacation", edu_order), "race": grp("Race"), "hisp": grp("Hisp"), "marital": grp("MaritalStatus"),
        "nodeg": grp("Nodeg"), "age": grp("ageb"),
        "hist78": hist(d.Earnings_1978, 12), "cap78": r(d.Earnings_1978.max(), 0), "cap78_n": int((d.Earnings_1978 == d.Earnings_1978.max()).sum()),
        "scatter": [[r(a, 0), r(b, 0)] for a, b in zip(d.sample(500, random_state=1).Earnings_1975, d.sample(500, random_state=1).Earnings_1978)],
        "age_hist": hist(d.Age, 12),
    }
    print("labour", out["avg"], out["zero"], out["nodeg_pct"])
    save("labour-earning", out)

# ---------------------------------------------------------------- viva
def viva():
    d = pd.read_csv(SITE + "viva-credit/viva_credit.csv")
    d.columns = [c.strip().lower().replace(".", "_") for c in d.columns]
    d = d.drop_duplicates()
    tgt = "default_payment_next_month"
    rate = d[tgt].mean() * 100
    def by(col, labels=None):
        g = d.groupby(col)[tgt].agg(["mean", "count"])
        idx = [labels.get(i, str(i)) if labels else str(i) for i in g.index]
        return {"labels": idx, "rate": [r(v * 100, 1) for v in g["mean"]], "count": [int(v) for v in g["count"]]}
    age_b = pd.cut(d.age, [20, 25, 30, 35, 40, 50, 60, 100], labels=["21-25", "26-30", "31-35", "36-40", "41-50", "51-60", "60+"])
    lim_b = pd.cut(d.limit_bal, [0, 50000, 100000, 200000, 300000, 1e9], labels=["≤50k", "50-100k", "100-200k", "200-300k", "300k+"])
    def byb(b):
        g = d.groupby(b, observed=True)[tgt].agg(["mean", "count"])
        return {"labels": [str(i) for i in g.index], "rate": [r(v * 100, 1) for v in g["mean"]], "count": [int(v) for v in g["count"]]}
    pay0 = by("pay_0", {i: str(i) for i in sorted(d.pay_0.unique())})
    # model replica
    m = d.copy()
    cat_cols = ["sex", "education", "marriage", tgt]
    for c in cat_cols:
        m[c] = m[c].astype("category")
    num = [c for c in m.columns if "limit_bal" in c or "bill_amt" in c or "pay_amt" in c]
    for c in num:
        q1, q3 = m[c].quantile(.25), m[c].quantile(.75); i = q3 - q1
        lo, hi = q1 - 1.5 * i, q3 + 1.5 * i
        m[c] = np.where(m[c] < lo, lo, np.where(m[c] > hi, hi, m[c]))
    from sklearn.preprocessing import LabelEncoder
    le = LabelEncoder()
    for c in ["sex", "education", "marriage"]:
        m[c] = le.fit_transform(m[c])
    X = m.drop(tgt, axis=1); y = m[tgt]
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, random_state=42)
    lrm = LogisticRegression(class_weight="balanced", max_iter=1000, solver="liblinear").fit(Xtr, ytr)
    p = lrm.predict(Xte)
    print("LR cm", confusion_matrix(yte, p).tolist(), roc_auc_score(yte, p))
    rf = RandomForestClassifier(class_weight="balanced", n_estimators=100, random_state=42, n_jobs=-1).fit(Xtr, ytr)
    pr = rf.predict(Xte)
    print("RF cm", confusion_matrix(yte, pr).tolist(), roc_auc_score(yte, pr))
    fi_lr = pd.Series(lrm.coef_[0], index=X.columns).sort_values(key=abs, ascending=False).head(10)
    fi_rf = pd.Series(rf.feature_importances_, index=X.columns).sort_values(ascending=False).head(10)
    out = {
        "rows": int(len(d)), "cols": int(d.shape[1]), "default_rate": r(rate, 2),
        "defaults": int(d[tgt].sum()), "avg_limit": r(d.limit_bal.mean(), 0), "avg_age": r(d.age.mean(), 1),
        "sex": by("sex", {1: "Male", 2: "Female"}), "education": by("education", {0: "Other(0)", 1: "Graduate school", 2: "University", 3: "High school", 4: "Other", 5: "Unknown", 6: "Unknown(6)"}),
        "marriage": by("marriage", {0: "Other(0)", 1: "Married", 2: "Single", 3: "Other"}),
        "age": byb(age_b), "limit": byb(lim_b), "pay0": pay0,
        "lr": {"cm": confusion_matrix(yte, p).tolist(), "auc": r(roc_auc_score(yte, p), 3),
               "acc": r((p == yte).mean() * 100, 1),
               "report": classification_report(yte, p, output_dict=True)},
        "rf": {"cm": confusion_matrix(yte, pr).tolist(), "auc": r(roc_auc_score(yte, pr), 3),
               "acc": r((pr == yte).mean() * 100, 1),
               "report": classification_report(yte, pr, output_dict=True)},
        "fi_lr": {"labels": list(fi_lr.index), "values": [r(v, 4) for v in fi_lr.values]},
        "fi_rf": {"labels": list(fi_rf.index), "values": [r(v, 4) for v in fi_rf.values]},
    }
    for k in ("lr", "rf"):
        rep = out[k]["report"]
        out[k]["report"] = {"p1": r(rep["1"]["precision"] * 100, 0), "r1": r(rep["1"]["recall"] * 100, 0),
                            "f1": r(rep["1"]["f1-score"], 2), "p0": r(rep["0"]["precision"] * 100, 0),
                            "r0": r(rep["0"]["recall"] * 100, 0)}
    save("viva-credit", out)

# ---------------------------------------------------------------- zomato
def zomato():
    d1 = pd.read_csv(SITE + "zomato/zomato.csv", encoding="ISO-8859-1")
    d1["Cuisines"] = d1["Cuisines"].fillna("Not specified")
    col = "Average Cost for two"
    q1, q3 = d1[col].quantile(.25), d1[col].quantile(.75); i = q3 - q1
    lo, hi = q1 - 1.5 * i, q3 + 1.5 * i
    d1 = d1[(d1[col] >= lo) & (d1[col] <= hi)]
    d2 = pd.read_excel(SITE + "zomato/Country-Code.xlsx")
    m = d1.merge(d2, how="left").dropna()
    print("zomato merged", m.shape)
    cc = m["Country"].value_counts()
    tr = m[m["Aggregate rating"] > 0].sort_values(["City", "Aggregate rating", "Votes"], ascending=[True, False, False])
    cities = {}
    for city, g in tr.groupby("City"):
        cities[city] = {"country": g.Country.iloc[0], "n": int(len(m[m.City == city])),
                        "top": [[x["Restaurant Name"], r(x["Aggregate rating"], 1), int(x["Votes"]), int(x[col]), x["Cuisines"]]
                                for _, x in g.head(5).iterrows()]}
    onl = m[m["Has Online delivery"] == "Yes"].sort_values(["Aggregate rating", "Votes"], ascending=False).head(5)
    cheap = m[(m[col] <= 400) & (m["Aggregate rating"] >= 4)].sort_values(["City", "Aggregate rating"], ascending=[True, False]).groupby("City").first().reset_index()
    cheap = cheap.sort_values("Aggregate rating", ascending=False)
    top_cities = m.City.value_counts().head(5)
    india = m[m.Country == "India"]
    ind_c = india.Cuisines.value_counts().head(5)
    tc = m.groupby(["Country", "Cuisines"]).size().reset_index(name="n").sort_values(["Country", "n"], ascending=[True, False]).groupby("Country").first().reset_index()
    rb = pd.cut(m["Aggregate rating"], [-0.1, 0.01, 2.0, 2.5, 3.0, 3.5, 4.0, 5.0], labels=["0 (unrated)", "0.1-2.0", "2.1-2.5", "2.6-3.0", "3.1-3.5", "3.6-4.0", "4.1-5.0"])
    rc = m.groupby(rb, observed=True)[col].agg(["mean", "median", "count"])
    samp = m[m["Aggregate rating"] > 0].sample(600, random_state=1)
    rating_text = m["Rating text"].value_counts()
    out = {
        "rows": int(len(m)), "raw_rows": 9551, "removed": 9551 - int(len(m)), "cities_n": int(m.City.nunique()),
        "countries_n": int(m.Country.nunique()), "avg_rating": r(m[m["Aggregate rating"] > 0]["Aggregate rating"].mean(), 2),
        "corr": r(m[["Aggregate rating", "Votes"]].corr().iloc[0, 1], 3),
        "countries": {"labels": list(cc.index), "values": [int(v) for v in cc.values]},
        "cities": cities,
        "online": [[x["Restaurant Name"], x.City, r(x["Aggregate rating"], 1), int(x.Votes)] for _, x in onl.iterrows()],
        "cheap": [[x["Restaurant Name"], x.City, int(x[col]), r(x["Aggregate rating"], 1)] for _, x in cheap.iterrows()],
        "pie_cities": {"labels": list(top_cities.index), "values": [int(v) for v in top_cities.values]},
        "pie_india": {"labels": list(ind_c.index), "values": [int(v) for v in ind_c.values]},
        "top_cuisine": [[x.Country, x.Cuisines, int(x.n)] for _, x in tc.iterrows()],
        "rating_cost": {"labels": [str(i) for i in rc.index], "mean": [r(v, 0) for v in rc["mean"]], "median": [r(v, 0) for v in rc["median"]], "n": [int(v) for v in rc["count"]]},
        "scatter": [[int(v), r(a, 1)] for v, a in zip(samp.Votes, samp["Aggregate rating"])],
        "rating_text": {"labels": list(rating_text.index), "values": [int(v) for v in rating_text.values]},
        "delivery": {"yes": int((m["Has Online delivery"] == "Yes").sum()), "no": int((m["Has Online delivery"] == "No").sum())},
        "table_booking": {"yes": int((m["Has Table booking"] == "Yes").sum()), "no": int((m["Has Table booking"] == "No").sum())},
    }
    save("zomato", out)

which = sys.argv[1] if len(sys.argv) > 1 else "all"
if which in ("all", "c1"): capstone1()
if which in ("all", "c2"): capstone2()
if which in ("all", "labour"): labour()
if which in ("all", "viva"): viva()
if which in ("all", "zomato"): zomato()
