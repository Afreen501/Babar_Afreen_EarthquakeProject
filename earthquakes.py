# Afreen Babar
# December 12, 2026
# ESC 113 | Earthquake analysis
from pathlib import Path
import pandas as pd

root = Path(__file__).resolve().parent
# UTC origin time, coordinates in degrees, source depth in km,
# reported magnitude, descriptive location and event type.
fields = ["time", "latitude", "longitude", "depth", "mag", "place", "type"]
raw = pd.read_csv(root / "4.5_month.csv")
print("Records:", len(raw))
print(raw[fields].head().to_string(index=False))
print("Missing values:", raw[fields].isna().sum(), sep="\n")
events = raw.loc[raw.type == "earthquake", fields].dropna().copy()
events["time"] = pd.to_datetime(events.time, utc=True)
print("UTC range:", events.time.min(), events.time.max())
print(events[["mag", "depth"]].agg(["count", "mean", "min", "max"]))

def magnitude(m):
    if m < 5:
        return "Below 5"
    elif m < 6:
        return "5 to <6"
    elif m < 7:
        return "6 to <7"
    else:
        return "7+"

def depth_group(km):
    if km < 70:
        return "Shallow"
    elif km <= 300:
        return "Intermediate"
    else:
        return "Deep"

def show_extreme(column):
    print("Maximum", column)
    print(events.loc[events[column] == events[column].max(), fields].to_string(index=False))

events["band"] = events.mag.map(magnitude)
events["zone"] = events.depth.map(depth_group)
counts = events.band.value_counts().reindex(["Below 5","5 to <6","6 to <7","7+"],fill_value=0)
print(counts, events.zone.value_counts(), sep="\n")
for field in ["mag","depth"]:
    show_extreme(field)
# Screen sizeable sources near the surface for a closer review of ground motion.
selected = events[(events.mag >= 5) & (events.depth < 50)].sort_values("mag", ascending=False)
print("Screened events:", len(selected))
print(selected.head().to_string(index=False))
print("Pearson r:", events.mag.corr(events.depth))
print("Median depth:",events.depth.median())
print(events.mag.value_counts().sort_index())
print(events.time.dt.date.value_counts().head())

# Draw four monochrome charts with the same margins and readable axis labels.
from PIL import Image, ImageDraw, ImageFont
import numpy as np

folder = root / "figures"
folder.mkdir(exist_ok=True)

def chart(name, title, xlabel, ylabel, labels, ymax, step, bars=None):
    picture = Image.new("RGB", (1200, 740), "white")
    pen = ImageDraw.Draw(picture)
    font = ImageFont.load_default(size=25)
    pen.text((600,34), title, font=ImageFont.load_default(size=34), fill="black", anchor="mm")
    pen.text((120,92), ylabel, font=font, fill="black", anchor="lm")
    pen.text((630,700), xlabel, font=font, fill="black", anchor="mm")
    def height(value):
        return 600 - 470 * value / ymax
    for tick in range(0, ymax + 1, step):
        y = height(tick)
        pen.line((120,y,1140,y), fill="lightgray",width=2)
        pen.text((100,y),str(tick),font=font,fill="black",anchor="rm")
    for x, label in labels:
        pen.text((120+x*1020,635),str(label),font=font,fill="black",anchor="mm")
    if bars is None:
        for depth, mag in zip(events.depth, events.mag):
            x = 120 + 1020 * depth / 700
            y = height(mag)
            pen.ellipse((x-5,y-5,x+5,y+5),outline="black",width=2)
    else:
        width = 1020 / len(bars)
        gap = 0 if name == "1_histogram" else width * 0.12
        for i, count in enumerate(bars):
            x = 120 + width*i
            pen.rectangle((x+gap,height(count),x+width-gap,600),fill="#444444",outline="white")
            if count and len(bars) < 20:
                pen.text((x+width/2,height(count)-18),str(count),font=font,fill="black",anchor="mm")
    pen.line((120,130,120,600,1140,600),fill="black",width=3)
    picture.save(folder / (name + ".png"))

# Fixed-width bins include their left endpoints.
hist, edges = np.histogram(events.mag,bins=np.linspace(4.5,7.5,13))
chart("1_histogram","Magnitude distribution of USGS earthquakes","Magnitude","Events",
      [(i/6,4.5+i/2) for i in range(7)],260,50,hist)
print("The 4.50 to below 4.75 bin contains 233 earthquakes. The thin upper tail extends to 7.4.")
chart("2_scatter","Magnitude versus source depth","Depth (km)","Magnitude",
      [(i/7,100*i) for i in range(8)],8,1)
print("The largest earthquake was shallow. The linear correlation is only 0.022 across all depths.")
chart("3_groups","Earthquakes by magnitude band","Magnitude band","Events",
      [((i+0.5)/4,key) for i,key in enumerate(counts.index)],360,50,counts)
print("332 events were below magnitude 5. Only 12 reached magnitude 6 or above.")
daily = events.groupby(events.time.dt.floor("D")).size().sort_index()
chart("4_daily","Daily earthquake counts, 2026 (first and last days partial)","UTC date","Events",
      [((i+0.5)/len(daily),day.strftime("%b %d")) for i,day in enumerate(daily.index) if i%5==0],45,5,daily)
print("November 30 peaked at 40 earthquakes. On that date 23 place descriptions mention Attu Station.")
print("Attu references:", events.loc[events.time.dt.strftime("%Y-%m-%d")=="2026-11-30","place"].str.contains("Attu").sum())

