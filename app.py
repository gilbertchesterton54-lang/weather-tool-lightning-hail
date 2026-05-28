import streamlit as st
import requests


def wtable(event, yeari, yearf, latp, longp):
    long = str(longp)
    lat = str(latp)
    years = [yeari + i for i in range(yearf-yeari+1)]
    table = []
    for yr in years:
        year = str(yr)
        nxtyr = str(yr+1)

        url = f'https://www.ncei.noaa.gov/swdiws/json/{event}/{year}0101:{nxtyr}0101?stat=tilesum%3A{long}%2C{lat}'
        data = requests.get(url).json()
        results = data["result"]

        row_val_data = [int(i['DAY'].split('-')[1]) for i in results]
        row = [0]*12
        for i in row_val_data:
            row[i-1] += 1

        table.append(row)
    return table


st.title("Weather Tool Test #1 (lightning/hail) - b")

event_in = st.text_input("Event (type 'nldn' for lightning, 'nx3hail' for filtered hail)")
yeari_in = st.number_input("First year in range (e.g. 2010)", value=2010, step=1)
yearf_in = st.number_input("Last year in range (e.g. 2020)", value=2020, step=1)
lat_in = st.number_input("Latitude (decimal form)", value=39.00)
long_in = st.number_input("Longitude (decimal form)", value=-105.00)

if st.button("Run"):
    result = wtable(event_in, yeari_in, yearf_in, lat_in, long_in)
    st.table(result)


# Press the green button in the gutter to run the script.
# if __name__ == '__main__':
    # t = wtable('nldn', 2019, 2019, 39, -105)
    # print(t)

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
