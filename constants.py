from variable_saves import save_variable, load_variable

current_payments = {
    "car_insurance": 72,
    "gas": 50,
    "emergency_fund": 30,
    "adobe": 18,
    "yt_prem": 6,
    "wolfes_patreon": 3,
    "nfl": 2,
    "icloud": 1,
    "amazon": 2,
    "crunchyroll": 3,
    "sunday_ticket": 17,
    "rocket_money": 1,
    "nintendo": 0.43,
    "pokemon_home": 0.35,
    "norton": 2.16,
    "BandN": 0.83,
    "bootdev": 6.69
}

car_insurnace = 72
gas = 50
emergency_fund = 30
adobe = 18
yt_prem = 6
wolfes_patreon = 3
nfl = 2
icloud = 1
amazon = 2
crunchyroll = 3
sunday_ticket = 17
rocket_money = 1
nintendo = 0.43
pokemon_home = 0.35
norton = 2.16
BandN = 0.83
bootdev = 6.69
total_bills = car_insurnace + gas + emergency_fund + adobe + yt_prem + wolfes_patreon + nfl + icloud + amazon + crunchyroll + sunday_ticket + rocket_money + nintendo + pokemon_home + norton + BandN + bootdev

roth_ira = 135
hsa = 83

car_insurnace_total = 0
gas_total = 0
emergency_fund_total = 0
adobe_total = 0
yt_prem_total = 0
wolfes_patreon_total = 0
nfl_total = 0
icloud_total = 0
amazon_total = 0
crunchyroll_total = 0
sunday_ticket_total = 0
rocket_money_total = 0
nintendo_total = 0
pokemon_home_total = 0
norton_total = 0
BandN_total = 0 
bootdev_total = 0

guilt_free_percent = 0.50

house_savings_percent = 0.40
travel_savings_percent = 0.15
random_investing_percent = 0.15
tattoo_savings_percent = 0.20
future_wedding_savings_percent = 0.10
savings_percent = 0.50

guilt_free_spending = 0
total_savings = 0
tattoo_savings_total = 0
future_wedding_savings_total = 0

stored_totals = {
    "car_insurance": load_variable("car_insurance_total"),
    "gas": load_variable("gas_total"),
    "adobe": load_variable("adobe_total"),
    "yt_prem": load_variable("yt_prem_total"),
    "wolfes_patreon": load_variable("wolfes_patreon_total"),
    "nfl": load_variable("nfl_total"),
    "icloud": load_variable("icloud_total"),
    "amazon": load_variable("amazon_total"),
    "crunchyroll": load_variable("crunchyroll_total"),
    "sunday_ticket": load_variable("sunday_ticket_total"),
    "rocket_money": load_variable("rocket_money_total"),
    "nintendo": load_variable("nintendo_total"),
    "pokemon_home": load_variable("pokemon_home_total"),
    "norton": load_variable("norton_total"),
    "BandN": load_variable("BandN_total"),
    "bootdev": load_variable("bootdev_total")
}

limits = {
    "car_insurance": 288,
    "gas": 200,
    "adobe": 72,
    "yt_prem": 24,
    "wolfes_patreon": 12,
    "nfl": 8,
    "icloud": 4,
    "amazon": 8,
    "crunchyroll": 12,
    "sunday_ticket": 68,
    "rocket_money": 52,
    "nintendo": 23,
    "pokemon_home": 20,
    "norton": 115,
    "BandN": 45,
    "bootdev": 350
}

