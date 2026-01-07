# 🌴 Vacation Optimizer

**Maximize your time off** by strategically combining your limited Paid Time Off (PTO) with weekends, public holidays, and company holidays—**without using extra PTO days**.

This tool finds the smartest way to schedule your vacation breaks so you get the **most total days off** while using **only your allocated PTO**.

---

## ✨ Features

- Automatically bridges weekends and holidays with minimal PTO
- Supports custom public holidays and company days off
- Optimizes for **longer continuous breaks** (e.g., turn 3 PTO days into a 9-day vacation!)
- Configurable break preferences (min/max length, spacing)
- Clear visual report with break details and PTO usage
- Web-based (Streamlit) + CLI version included

---

## 🚀 How to Use

### 1. **Install Requirements**
```bash
pip install streamlit
```

### 2. **Run the Web App**
Place both files in the same folder:
- `source.py` (core logic)
- `app.py` (this Streamlit interface)

Then run:
```bash
streamlit run app.py
```

### 3. **Fill in Your Details**
- **Year**: The year you want to plan for (e.g., 2026)
- **Paid Leave Days**: How many PTO days you have
- **Public Holidays**: Add national/company holidays (they don’t use PTO!)
- **Company Days Off**: Internal shutdowns or retreats
- *(Optional)* **Advanced Options**:  
  - **Min/Max Break Length**: Total days per break (including weekends/holidays)  
  - **Spacing**: Minimum gap between breaks (in days)

### 4. **Click "Optimize My Vacation!"**
You’ll get:
- Total days off vs. PTO used
- List of recommended breaks
- Exact PTO dates to request
- Full report & JSON output

---

## 💡 Example

With **5 PTO days** in 2026 and Republic Day (Jan 26) as a holiday:

> **Break**: Jan 24 – Feb 1 (9 days off)  
> **PTO Used**: Only 5 days (Jan 23, 24, 27, 28, 29)  
> **Free Days**: Weekend (Jan 25–26) + Holiday (Jan 26) + Weekend (Jan 31–Feb 1)

✅ You get **9 days off** for **5 PTO days**!

---

## 📁 Files

- `source.py` — Core optimization engine (can also be used via CLI)
- `app.py` — Streamlit web interface

> 💡 Tip: For CLI usage, see the comments in `source.py`.

---

Plan smarter, vacation longer! 🏖️