import requests
import pandas as pd

url = "https://api.mfapi.in/mf/125497"

response = requests.get(url)

data = response.json()
print(data.keys())

history = pd.DataFrame(data["data"])

history.to_csv(
    "../data/raw/HDFC_Top100_live.csv",
    index=False
)

scheme_codes = {
    "SBI Bluechip":119551,
    "ICICI Bluechip":120503,
    "Nippon Large Cap":118632,
    "Axis Bluechip":119092,
    "Kotak Bluechip":120841
}

for name, code in scheme_codes.items():

    url = f"https://api.mfapi.in/mf/{code}"

    data = requests.get(url).json()

    df = pd.DataFrame(data["data"])

    filename = name.replace(" ", "_") + ".csv"

    df.to_csv(
        f"../data/raw/{filename}",
        index=False
    )

    print(name, "saved.")

    fund_master = pd.read_csv("../data/raw/01_fund_master.csv")

    print(fund_master["fund_house"].unique())

    print(fund_master["category"].unique())

    print(fund_master["sub_category"].unique())

    print(fund_master["risk_category"].unique())
    print(fund_master.columns)

    import pandas as pd

    fund_master = pd.read_csv("../data/raw/01_fund_master.csv")
    nav_history = pd.read_csv("../data/raw/02_nav_history.csv")