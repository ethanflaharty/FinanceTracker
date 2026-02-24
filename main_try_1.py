import tkinter as tk
from tkinter import ttk
from constants import *
from variable_saves import load_variable, save_variable
from process_check import process_check


def main():
    window = tk.Tk()
    window.title("Finance Tracker")

    window_width = 950
    window_height = 600
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()
    center_x = int(screen_width/2 - window_width/2)
    center_y = int(screen_height/2 - window_height/2)
    window.geometry(f"{window_width}x{window_height}+{center_x}+{center_y}")

    ttk.Label(window, text='Current Check Amount:').pack(pady=5)

    entry = ttk.Entry(window)
    entry.pack()

    ttk.Button(window, text='Submit', command=lambda: process_check(entry)).pack()

    after_bills = current_check - total_bills
    current_check = round(after_bills, 2)

    car_insurnace_total = load_variable("car_insurance_total")
    if car_insurnace_total >= 288:
        car_insurnace_total = 0
    car_insurnace_total += car_insurnace
    print(f"Updated Car Insurance total: ${round(car_insurnace_total, 2)}")
    save_variable("car_insurance_total", car_insurnace_total)

    gas_total = load_variable("gas_total")
    if gas_total >= 200:
        gas_total = 0
    gas_total += gas
    print(f"Updated Gas total: ${round(gas_total, 2)}")
    save_variable("gas_total", gas_total)

    emergency_fund_total = load_variable("emergency_fund_total")
    if emergency_fund_total >= 42000:
        print("1 year Emergency Fund saved!")
    elif emergency_fund_total >= 32500:
        print("9 months Emergency Fund saved!")
    elif emergency_fund_total >= 21000:
        print("6 months Emergency Fund saved!")
    elif emergency_fund_total >= 10500:
        print("3 months Emergency Fund saved!")
    emergency_fund_total += emergency_fund
    print(f"Updated Emergency Fund total: ${round(emergency_fund_total, 2)}")
    save_variable("emergency_fund_total", emergency_fund_total)

    adobe_total = load_variable("adobe_total")
    if adobe_total >= 72:
        adobe_total = 0
    adobe_total += adobe
    print(f"Updated Adobe total: ${round(adobe_total, 2)}")
    save_variable("adobe_total", adobe_total)

    yt_prem_total = load_variable("yt_prem_total")
    if yt_prem_total >= 24:
        yt_prem_total = 0
    yt_prem_total += yt_prem
    print(f"Updated Youtube Premium total: ${round(yt_prem_total, 2)}")
    save_variable("yt_prem_total", yt_prem_total)

    wolfes_patreon_total = load_variable("wolfes_patreon_total")
    if wolfes_patreon_total >= 12:
        wolfes_patreon_total = 0
    wolfes_patreon_total += wolfes_patreon
    print(f"Updated Wolfe's Patreon total: ${round(wolfes_patreon_total, 2)}")
    save_variable("wolfes_patreon_total", wolfes_patreon_total)

    nfl_total = load_variable("nfl_total")
    if nfl_total >= 8:
        nfl_total = 0
    nfl_total += nfl
    print(f"Updated NFL+ total: ${round(nfl_total, 2)}")
    save_variable("nfl_total", nfl_total)

    icloud_total = load_variable("icloud_total")
    if icloud_total >= 4:
        icloud_total = 0
    icloud_total += icloud
    print(f"Updated iCloud Storage total: ${round(icloud_total, 2)}")
    save_variable("icloud_total", icloud_total)

    amazon_total = load_variable("amazon_total")
    if amazon_total >= 8:
        amazon_total = 0
    amazon_total += amazon
    print(f"Updated Amazon total: ${round(amazon_total, 2)}")
    save_variable("amazon_total", amazon_total)

    crunchyroll_total = load_variable("crunchyroll_total")
    if crunchyroll_total >= 12:
        crunchyroll_total = 0
    crunchyroll_total += crunchyroll
    print(f"Updated Crunchyroll total: ${round(crunchyroll_total, 2)}")
    save_variable("crunchyroll_total", crunchyroll_total)

    sunday_ticket_total = load_variable("sunday_ticket_total")
    if sunday_ticket_total >= 68:
        sunday_ticket_total = 0
    sunday_ticket_total += sunday_ticket
    print(f"Updated NFL Sunday Ticket total: ${round(sunday_ticket_total, 2)}")
    save_variable("sunday_ticket_total", sunday_ticket_total)

    rocket_money_total = load_variable("rocket_money_total")
    if rocket_money_total >= 52:
        rocket_money_total = 0
    rocket_money_total += rocket_money
    print(f"Updated Rocket Money total: ${round(rocket_money_total, 2)}")
    save_variable("rocket_money_total", rocket_money_total)

    nintendo_total = load_variable("nintendo_total")
    if nintendo_total >= 22.36:
        nintendo_total = 0
    nintendo_total += nintendo
    print(f"Updated Nintendo Online total: ${round(nintendo_total, 2)}")
    save_variable("nintendo_total", nintendo_total)

    pokemon_home_total = load_variable("pokemon_home_total")
    if pokemon_home_total >= 18.2:
        pokemon_home_total = 0
    pokemon_home_total += pokemon_home
    print(f"Updated Pokemon Home total: ${round(pokemon_home_total, 2)}")
    save_variable("pokemon_home_total", pokemon_home_total)

    norton_total = load_variable("norton_total")
    if norton_total >= 112.32:
        norton_total = 0
    norton_total += norton
    print(f"Updated Norton total: ${round(norton_total, 2)}")
    save_variable("norton_total", norton_total)

    BandN_total = load_variable("BandN_total")
    if BandN_total >= 43.16:
        BandN_total = 0
    BandN_total += BandN
    print(f"Updated Barnes & Noble total: ${round(BandN_total, 2)}")
    save_variable("BandN_total", BandN_total)

    bootdev_total = load_variable("bootdev_total")
    if bootdev_total >= 347.88:
        bootdev_total = 0
    bootdev_total += bootdev
    print(f"Updated Boot.dev total: ${round(bootdev_total, 2)}")
    save_variable("bootdev_total", bootdev_total)

    print(f"Left after bills: ${current_check}")
    long_term_inv = current_check - roth_ira - hsa
    current_check = round(long_term_inv, 2)
    print(f"Left after bills and long term investments: ${current_check}, Taken out for Roth IRA: ${roth_ira}, Taken out for HSA: ${hsa}")

    if current_check > 0:
        guilt_free_spending = current_check * guilt_free_percent
        total_savings = current_check * savings_percent
        house_savings = total_savings * house_savings_percent
        travel_savings = total_savings * travel_savings_percent
        random_investing = total_savings * random_investing_percent
        tattoo_savings = total_savings * tattoo_savings_percent
        future_wedding_savings = total_savings * future_wedding_savings_percent

        print(f"Total added to Guilt Free Spending: ${round(guilt_free_spending, 2)}")
        print(f"Total being added to all savings: ${round(total_savings, 2)}")
        print(f"Total being added to House Savings: ${round(house_savings, 2)}")
        print(f"Total being added to Travel Savings: ${round(travel_savings, 2)}")
        print(f"Total being added to Random Investments: ${round(random_investing, 2)}")
        print(f"Total being added to Tattoo Savings total: ${round(tattoo_savings, 2)}")
        tattoo_savings_total = load_variable("tattoo_savings_total")
        tattoo_savings_total += tattoo_savings
        print(f"Updated Tattoo Savings total: ${round(tattoo_savings_total, 2)}")
        save_variable("tattoo_savings_total", tattoo_savings_total)
        print(f"Total being added to Future Wedding Savings total: ${round(future_wedding_savings, 2)}")
        future_wedding_savings_total = load_variable("future_wedding_savings_total")
        future_wedding_savings_total += future_wedding_savings
        print(f"Updated Future Wedding Savings total: ${round(future_wedding_savings_total, 2)}")
        save_variable("future_wedding_savings_total", future_wedding_savings_total)

        window.mainloop()

if __name__ == "__main__":
    main()