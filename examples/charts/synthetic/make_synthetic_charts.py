"""Synthetic example charts for the public repo (all data are made up).
Usage: python make_synthetic_charts.py OUTDIR  (needs numpy, pandas, matplotlib)
"""
import sys, os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import pandas as pd

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(42)
C1, C2, C3 = "#257de0", "#f47230", "#00b894"   # validated categorical slots 1-3
GOOD, WARN, BAD = "#008a17", "#f2a600", "#ec4647"
TXT, TXT2, GRID = "#191919", "#666666", "#e6e6e6"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 11, "axes.edgecolor": "#bbbbbb",
    "axes.labelcolor": TXT2, "xtick.color": TXT2, "ytick.color": TXT2,
    "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True,
    "grid.color": GRID, "grid.linewidth": 0.8, "axes.axisbelow": True,
    "lines.linewidth": 2, "figure.dpi": 100,
})
FOOT = "Synthetic example data (made up for illustration). Not a real person."

def finish(fig, name, title, subtitle):
    fig.subplots_adjust(top=0.83, bottom=0.14, left=0.08, right=0.9)
    fig.suptitle(title, x=0.02, ha="left", fontsize=15, fontweight="bold", color=TXT, y=0.985)
    fig.text(0.02, 0.915, subtitle, ha="left", fontsize=10.5, color=TXT2)
    fig.text(0.02, 0.012, FOOT, ha="left", fontsize=9, color=TXT2, style="italic")
    fig.savefig(os.path.join(OUT, name), dpi=150, facecolor="white")
    plt.close(fig)

def label_end(ax, x, y, s, c, dy=0):
    ax.annotate(s, (x, y), xytext=(6, dy), textcoords="offset points", color=c,
                fontsize=10, va="center", fontweight="bold")

# 1. Inspiration: weight + waist, 8 months, two stacked panels (no dual axis)
d = pd.date_range("2027-01-10", periods=34, freq="W")
t = np.arange(len(d))
trend = 212 - 26 * (1 - np.exp(-t / 22)) / (1 - np.exp(-33 / 22))
trend = trend + np.where((t >= 15) & (t <= 16), 2.4, 0)      # vacation blip
w = trend + rng.normal(0, 0.7, len(t))
waist_t = np.arange(0, 34, 2)
waist = 42.0 - 4.6 * (1 - np.exp(-waist_t / 20)) / (1 - np.exp(-32 / 20)) + rng.normal(0, 0.2, len(waist_t))
fig, (a1, a2) = plt.subplots(2, 1, figsize=(12, 7.2), sharex=True, gridspec_kw={"hspace": 0.12})
a1.plot(d, w, color=C1, alpha=0.35, lw=1.5, marker="o", ms=3)
a1.plot(d, pd.Series(w).rolling(3, center=True, min_periods=1).mean(), color=C1, lw=2.5)
a1.set_ylabel("Weight (lb, weekly mean)")
a1.annotate("Vacation: a couple of pounds up, gone in 2 weeks", (d[16], w[16]), xytext=(25, 30), textcoords="offset points",
            fontsize=9.5, color=TXT2, arrowprops=dict(arrowstyle="-", color="#999999"))
label_end(a1, d[-1], w[-1], f"-{w[0]-w[-1]:.0f} lb", C1)
a2.plot(d[waist_t], waist, color=C2, marker="o", ms=6, lw=2.2)
a2.set_ylabel("Waist at navel (in, tape)")
label_end(a2, d[waist_t][-1], waist[-1], f"-{waist[0]-waist[-1]:.1f} in", C2)
a2.xaxis.set_major_formatter(mdates.DateFormatter("%b"))
finish(fig, "s01_weight_and_waist_inspiration.png",
       f"What a steady, healthy cut can look like: {w[0]-w[-1]:.0f} lb and {waist[0]-waist[-1]:.1f} in off in 8 months",
       "About 0.8 lb/week on average, faster early and slower later, with a vacation blip. Waist measured every 2 weeks with a tape.")

# 2. Weekly training minutes by type, three profiles (small multiples, same y-scale)
weeks = np.arange(1, 13)
profiles = {
    "Competitive cyclist": dict(endur=lambda k: 420 + 60*np.sin(k/2) - np.where(k % 4 == 0, 180, 0), strength=lambda k: 60+0*k, hiit=lambda k: 75+0*k),
    "Active 65-year-old":  dict(endur=lambda k: 150 + 5*k, strength=lambda k: 60+0*k, hiit=lambda k: 0*k + np.where(k > 6, 15, 0)),
    "Busy parent":         dict(endur=lambda k: 40 + 25*rng.random(len(k)), strength=lambda k: 50 + np.where(k % 5 == 0, -50, 0), hiit=lambda k: 20+0*k),
}
fig, axs = plt.subplots(1, 3, figsize=(13, 5), sharey=True, gridspec_kw={"wspace": 0.08})
for ax, (name, p) in zip(axs, profiles.items()):
    e, s, h = p["endur"](weeks), p["strength"](weeks), p["hiit"](weeks)
    ax.bar(weeks, e, color=C1, edgecolor="white", lw=1.5, label="Easy / endurance")
    ax.bar(weeks, s, bottom=e, color=C2, edgecolor="white", lw=1.5, label="Strength")
    ax.bar(weeks, h, bottom=e+s, color=C3, edgecolor="white", lw=1.5, label="Hard intervals")
    ax.set_title(name, loc="left", fontsize=12, color=TXT, fontweight="bold")
    ax.set_xlabel("Week"); ax.set_xticks([1, 4, 8, 12])
axs[0].set_ylabel("Minutes per week")
axs[2].legend(loc="upper right", frameon=False, fontsize=10)
finish(fig, "s02_training_mix_by_profile.png",
       "Same coach, very different weeks: training mix for three people",
       "The cyclist deloads every 4th week; the 65-year-old adds intervals after week 6; the busy parent's minutes bounce but rarely hit zero.")

# 3. Beginner step ramp
days = pd.date_range("2027-01-10", periods=84)
k = np.arange(84)
target = np.minimum(2600 + k * 60, 7500)
steps = target * rng.normal(1, 0.25, 84)
steps[(days.dayofweek == 6)] *= 0.7
steps[40:44] *= 0.45   # sick days
fig, ax = plt.subplots(figsize=(12, 5.2))
ax.bar(days, steps, color="#b9d4f5", width=0.8)
ax.plot(days, pd.Series(steps).rolling(7, min_periods=1).mean(), color=C1, lw=2.5)
ax.plot(days, target, color=TXT2, lw=1.2, ls="--")
label_end(ax, days[-1], target[-1], "weekly goal", TXT2)
label_end(ax, days[-1], pd.Series(steps).rolling(7).mean().iloc[-1], "7-day average", C1, dy=-14)
ax.annotate("Cold: 4 low days,\nthen back on track", (days[42], steps[42]), xytext=(days[18], 9500), textcoords="data",
            fontsize=9.5, color=TXT2, arrowprops=dict(arrowstyle="-", color="#999999"))
ax.set_ylabel("Steps per day"); ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %d"))
finish(fig, "s03_beginner_step_ramp.png",
       "Starting from the couch: daily steps nearly tripled in 12 weeks",
       "Goal raised about 400 steps each week. Bars are days, the line is the 7-day average; a missed stretch doesn't reset progress.")

# 4. Resting HR, three profiles over 6 months
d6 = pd.date_range("2027-01-01", periods=182)
x = np.arange(182)
series = {"Beginner": 78 - 8*(1-np.exp(-x/70)), "Active 65-year-old": 64 - 2.5*(1-np.exp(-x/90)), "Competitive cyclist": 47 - 1.5*np.sin(x/30)}
fig, ax = plt.subplots(figsize=(12, 5.2))
for (n, s), c in zip(series.items(), [C1, C2, C3]):
    y = s + rng.normal(0, 1.6, 182)
    ax.plot(d6, y, color=c, alpha=0.18, lw=1)
    sm = pd.Series(y).rolling(14, min_periods=1).mean()
    ax.plot(d6, sm, color=c, lw=2.5)
    label_end(ax, d6[-1], sm.iloc[-1], n, c)
ax.set_ylabel("Resting heart rate (bpm)"); ax.set_xlim(d6[0], d6[-1] + pd.Timedelta(days=40))
ax.xaxis.set_major_formatter(mdates.DateFormatter("%b"))
finish(fig, "s04_resting_hr_by_profile.png",
       "Resting heart rate: compare each person to their own baseline, not to each other",
       "Beginner: down ~8 bpm in 6 months. 65-year-old: slow drift down. Cyclist: already low, moves with training blocks. Faint = daily, bold = 14-day avg.")

# 5. Older adult strength: chair stands + leg press, two panels
wk = np.arange(0, 17)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 5), gridspec_kw={"wspace": 0.25})
cs = np.round(11 + 6*(1-np.exp(-wk/7)) + rng.normal(0, 0.5, 17))
a1.plot(wk, cs, color=C1, marker="o", ms=5)
a1.axhline(12, color=TXT2, ls="--", lw=1); a1.text(0.3, 12.2, "typical floor for age 65-69 (approx.)", fontsize=9, color=TXT2)
a1.set_title("30-second chair stands", loc="left", fontweight="bold", fontsize=12); a1.set_xlabel("Week"); a1.set_ylabel("Reps")
lp = np.array([90,96,102,108,114,120,126,132,138,125,125,138,144,150,156,162,168])
a2.plot(wk, lp, color=C2, marker="o", ms=5)
a2.annotate("Back off after a sore knee,\nthen resume", (9, lp[9]), xytext=(15, -35), textcoords="offset points", fontsize=9.5, color=TXT2,
            arrowprops=dict(arrowstyle="-", color="#999999"))
a2.set_title("Leg press, top set of 10 (lb)", loc="left", fontweight="bold", fontsize=12); a2.set_xlabel("Week")
finish(fig, "s05_older_adult_strength.png",
       "Age 60+: strength comes back fast with simple, steady progress",
       "Chair stands are a quick function test; the leg press shows planned progression, a back-off week, and recovery.")

# 6. Type 2 diabetes / prediabetes: CGM day with and without a post-dinner walk
h = np.arange(0, 24, 5/60)
def day(walk):
    g = 105 + 4*np.sin(h/24*2*np.pi)
    for meal_h, amp in [(7.5, 45), (12.5, 55), (18.5, 75)]:
        a = amp * (0.6 if (walk and meal_h == 18.5) else 1)
        g += a * np.exp(-((h - meal_h - 0.75)**2) / (2*0.55**2)) * (h > meal_h)
    return g + rng.normal(0, 3, len(h))
fig, ax = plt.subplots(figsize=(12, 5.2))
ax.axhspan(70, 180, color="#e8f4ea", zorder=0)
ax.text(20.3, 183, "target range 70-180 mg/dL", fontsize=9, color=GOOD); ax.set_ylim(60, 210)
ax.plot(h, day(False), color=C2, lw=2, label="Tuesday: sat after dinner")
ax.plot(h, day(True), color=C1, lw=2, label="Wednesday: 15-min walk after dinner")
for mh, lab in [(7.5, "breakfast"), (12.5, "lunch"), (18.5, "dinner")]:
    ax.axvline(mh, color="#bbbbbb", lw=1, ls=":"); ax.text(mh + 0.1, 72, lab, fontsize=9, color=TXT2)
ax.set_xlim(0, 24); ax.set_xticks(range(0, 25, 3)); ax.set_xlabel("Hour of day"); ax.set_ylabel("Glucose (mg/dL)")
ax.legend(frameon=False, loc="upper left", ncol=2)
finish(fig, "s06_glucose_post_meal_walk.png",
       "Type 2 diabetes or prediabetes: a short walk after dinner flattens the spike",
       "Two days from one person's 2-week CGM trial. Use a CGM with a specific question, and review medication changes with the clinician.")

# 7. Athlete training load with deloads and test results
wk = np.arange(1, 17)
load = np.array([6, 7, 8, 4.5, 7, 8, 9, 5, 8, 9, 10, 5.5, 9, 10, 8, 5])
fig, (a1, a2) = plt.subplots(2, 1, figsize=(12, 6.5), sharex=True, gridspec_kw={"hspace": 0.12, "height_ratios": [2, 1]})
cols = [C3 if v < 6 else C1 for v in load]
a1.bar(wk, load, color=cols, edgecolor="white", lw=1.5)
a1.set_ylabel("Training hours / week")
a1.text(4, 4.8, "deload", ha="center", fontsize=9, color=TXT2)
ftp = {4: 268, 8: 276, 12: 281, 16: 290}
a2.plot(list(ftp), list(ftp.values()), color=C2, marker="o", ms=7)
for kk, v in ftp.items(): a2.annotate(f"{v} W", (kk, v), xytext=(0, 8), textcoords="offset points", ha="center", fontsize=9.5, color=C2)
a2.set_ylabel("FTP test (W)"); a2.set_xlabel("Week"); a2.set_ylim(260, 300); a2.set_xticks(wk)
finish(fig, "s07_athlete_load_and_ftp.png",
       "Athlete: 3 weeks building, 1 week easy, test at the end of each easy week",
       "Load and fitness on separate panels (never two y-axes on one chart). FTP rises about 8% over 16 weeks.")

# 8. Busy parent: plan vs actual
wk = np.arange(1, 13)
planned = np.full(12, 3)
done = np.array([3, 2, 3, 1, 3, 3, 2, 0, 2, 3, 3, 3])
modified = np.array([0, 1, 0, 1, 0, 0, 1, 1, 1, 0, 0, 0])
fig, ax = plt.subplots(figsize=(12, 5))
ax.bar(wk, done, color=C1, edgecolor="white", lw=1.5, label="Done as planned")
ax.bar(wk, modified, bottom=done, color=C3, edgecolor="white", lw=1.5, label="Done, shortened (minimum version)")
ax.step(np.r_[wk - 0.5, 12.5], np.r_[planned, 3], where="post", color=TXT2, ls="--", lw=1.2)
ax.text(12.6, 3, "planned", va="center", fontsize=9.5, color=TXT2)
ax.annotate("Kids sick: zero full sessions,\none 15-min walk", (8, 1), xytext=(8.6, 3.45), textcoords="data", fontsize=9.5, color=TXT2,
            arrowprops=dict(arrowstyle="-", color="#999999"))
pct = (done + modified).sum() / planned.sum() * 100
ax.set_ylabel("Sessions"); ax.set_xlabel("Week"); ax.set_xticks(wk); ax.set_ylim(0, 4)
ax.legend(frameon=False, loc="upper left", ncol=2)
finish(fig, "s08_busy_parent_plan_vs_actual.png",
       f"Busy parent: {pct:.0f}% of planned sessions done or shortened over 12 weeks",
       "Counting shortened sessions as wins keeps the habit alive. The bad week didn't break the streak of showing up.")

# 9. Activity-limiting condition: walking minutes vs pain score
dd = pd.date_range("2027-01-10", periods=56)
k = np.arange(56)
walk = np.minimum(8 + k * 0.45, 30) + rng.normal(0, 2, 56)
walk[24:28] = 8 + rng.normal(0, 1, 4)
pain = 3.2 - 1.2 * (k / 55) + rng.normal(0, 0.5, 56)
pain[22:25] += 2.5
fig, (a1, a2) = plt.subplots(2, 1, figsize=(12, 6.5), sharex=True, gridspec_kw={"hspace": 0.12})
a1.bar(dd, walk, color=C1, width=0.8); a1.set_ylabel("Walking (min/day)")
a2.axhspan(0, 3, color="#e8f4ea", zorder=0); a2.text(dd[40], 0.35, "OK to progress (pain 3/10 or less)", fontsize=9, color=GOOD)
a2.axhspan(5, 10, color="#fdeaea", zorder=0); a2.text(dd[1], 5.3, "Back off and check in", fontsize=9, color=BAD)
a2.plot(dd, pain, color=C2, marker="o", ms=3.5); a2.set_ylim(0, 8); a2.set_ylabel("Pain (0-10)")
a2.xaxis.set_major_formatter(mdates.DateFormatter("%b %d"))
finish(fig, "s09_limited_condition_walking_vs_pain.png",
       "Health condition that limits activity: progress walking by the pain rule, not the calendar",
       "A flare in week 4 triggered a planned back-off; minutes came back within a week. Plan the rules with the person's clinician or physical therapist.")

# 10. Muscle gain / underweight: bodyweight, waist, top set
wk = np.arange(0, 21)
bw = 138 + 0.28*wk + rng.normal(0, 0.6, 21)
waist2 = 30.5 + 0.02*wk + rng.normal(0, 0.15, 21)
sq = 95 + 4.5*wk
fig, axs = plt.subplots(1, 3, figsize=(13, 4.8), gridspec_kw={"wspace": 0.3})
for ax, y, c, t_ in zip(axs, [bw, waist2, sq], [C1, C2, C3], ["Bodyweight (lb)", "Waist (in)", "Goblet/back squat top set (lb)"]):
    ax.plot(wk, y, color=c, marker="o", ms=4); ax.set_title(t_, loc="left", fontsize=11.5, fontweight="bold"); ax.set_xlabel("Week")
axs[1].set_ylim(28, 33)
finish(fig, "s10_muscle_gain_dashboard.png",
       "Building muscle: weight up slowly, waist flat, strength up a lot",
       "A lean gain is about 0.25-0.5 lb/week. If the waist climbs as fast as weight, ease the surplus.")

print("done", sorted(os.listdir(OUT)))
