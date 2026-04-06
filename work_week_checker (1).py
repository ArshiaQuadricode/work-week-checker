import streamlit as st
from datetime import date, timedelta

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Work Week Checker",
    page_icon="📅",
    layout="centered",
)

# ── Core logic (unchanged from your original script) ─────────────────────────
WEEKDAY_NAMES = [
    "Monday", "Tuesday", "Wednesday", "Thursday",
    "Friday", "Saturday", "Sunday",
]

def week_start(d: date, start_weekday: int) -> date:
    """Return the most recent week-start day on or before d."""
    days_since_start = (d.weekday() - start_weekday) % 7
    return d - timedelta(days=days_since_start)

def is_work_week(d: date, reference: date, start_weekday: int) -> bool:
    start = week_start(d, start_weekday)
    ref_start = week_start(reference, start_weekday)
    weeks_from_reference = (start - ref_start).days // 7
    return weeks_from_reference % 2 == 0

# ── UI ────────────────────────────────────────────────────────────────────────
st.title("📅 Work Week Checker")
st.caption("Determine whether any date falls on a work week or an off week in your biweekly schedule.")

st.divider()

col1, col2 = st.columns(2)

with col1:
    st.subheader("Reference date")
    ref = st.date_input(
        "Start date of a known work week",
        value=date.today(),
        help="Pick any date that you know is the first day of a work week.",
    )
    st.caption(f"Work weeks start on: **{WEEKDAY_NAMES[ref.weekday()]}**")

with col2:
    st.subheader("Date to check")
    check = st.date_input(
        "Which date do you want to check?",
        value=date.today(),
    )
    st.caption(f"That's a **{WEEKDAY_NAMES[check.weekday()]}**")

st.divider()

# ── Result ────────────────────────────────────────────────────────────────────
start_weekday = ref.weekday()
work = is_work_week(check, ref, start_weekday)

if work:
    st.success(
        f"✅ **{check.strftime('%B %d, %Y')} ({check.strftime('%A')})** "
        f"is a **WORK** week.",
        icon="💼",
    )
else:
    st.info(
        f"🏖️ **{check.strftime('%B %d, %Y')} ({check.strftime('%A')})** "
        f"is an **OFF** week.",
        icon="🌿",
    )

# ── Extra: show the surrounding schedule ─────────────────────────────────────
with st.expander("Show nearby schedule (±4 weeks)"):
    ws = week_start(check, start_weekday)
    rows = []
    for offset in range(-4, 5):
        w = ws + timedelta(weeks=offset)
        label = "→ this week" if offset == 0 else ""
        rows.append({
            "Week start": w.strftime("%b %d, %Y"),
            "Day": WEEKDAY_NAMES[w.weekday()],
            "Status": "WORK 💼" if is_work_week(w, ref, start_weekday) else "OFF 🌿",
            "": label,
        })
    st.table(rows)
