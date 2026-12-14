"""Village Weather Advisory System - forecast -> farmer-friendly advice.
Uses a built-in sample forecast (no internet needed). In real use, feed
live IMD-style data into the same advisory rules."""
from dataclasses import dataclass

@dataclass
class DayForecast:
    day: str; temp_c: float; rain_mm: float; wind_kmh: float; humidity: int

CROPS={"wheat":{"ideal_temp":(15,25),"rain_ok":20},"rice":{"ideal_temp":(25,35),"rain_ok":60},"mustard":{"ideal_temp":(18,28),"rain_ok":15},"vegetables":{"ideal_temp":(20,32),"rain_ok":25}}

def advise(f, crop="wheat"):
    msgs=[]
    lo,hi=CROPS[crop]["ideal_temp"]
    if f.rain_mm>=50: msgs.append("HEAVY RAIN: clear field drains, postpone fertiliser/pesticide spray, keep harvested grain covered.")
    elif f.rain_mm>=10: msgs.append("Moderate rain expected: good for sowing; delay irrigation today.")
    elif f.rain_mm==0 and f.humidity<40: msgs.append("Dry day: irrigate early morning/evening to save water.")
    if f.temp_c>hi+5: msgs.append(f"Heat stress risk for {crop}: mulch soil, give livestock shade + extra water.")
    elif f.temp_c<lo-5: msgs.append(f"Cold snap for {crop}: cover nurseries at night, watch for frost.")
    if f.wind_kmh>=40: msgs.append("Strong wind: secure polyhouse sheets, avoid spraying (drift), delay tall-crop harvest.")
    if f.humidity>=85 and f.temp_c>=25: msgs.append("Humid + warm: fungal disease risk - inspect leaves, ensure air flow.")
    return msgs or [f"Normal day for {crop}: continue routine field work."]

def main():
    print("=== Village Weather Advisory System (sample: Sagwara region) ===")
    forecast=[DayForecast("Mon",31,0,12,38),DayForecast("Tue",33,4,18,55),DayForecast("Wed",29,62,45,88),DayForecast("Thu",27,18,22,80),DayForecast("Fri",24,0,10,45),DayForecast("Sat",18,0,8,50),DayForecast("Sun",30,0,14,40)]
    for crop in ["wheat","vegetables"]:
        print(f"\n--- Advisory for {crop} ---")
        for f in forecast:
            print(f"{f.day}: {f.temp_c}C rain={f.rain_mm}mm wind={f.wind_kmh}km/h humidity={f.humidity}%")
            for m in advise(f,crop): print("   *",m)
    total_rain=sum(f.rain_mm for f in forecast)
    print(f"\nWeek total rain: {total_rain}mm | Rainy days: {sum(1 for f in forecast if f.rain_mm>=10)} | Hottest: {max(f.temp_c for f in forecast)}C")

if __name__=="__main__": main()
