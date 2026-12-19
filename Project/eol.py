def eol_table(inst, life):
    """Installs reaching the assumed lifetime, summed by year."""
    t = inst.copy()
    t["eol_year"] = t["year"] + life   # install year + assumed lifetime
    return t.groupby("eol_year")["n"].sum() # n(install number)


def median_install_year(inst, postcode):
    """Year by which half of a postcode's systems were installed."""
    d = inst[inst["postcode"] == postcode].sort_values("year")
    cum = d["n"].cumsum()                   # running total by year
    half = d["n"].sum() / 2
    return int(d.loc[cum >= half, "year"].iloc[0])


def my_panel(install_year, life, now=2026):
    """Where a single panel sits in its assumed life."""
    eol_year = install_year + life
    age = now - install_year                    
    ratio = age / life              # share of the assumed life used

    if ratio < 0.5:
        status = "Plenty of life left"
    elif ratio < 0.8:
        status = "Mid-life, keep monitoring"
    elif ratio < 1:              
        status = "Near end of life, plan ahead"
    else:
        status = "Assumed lifetime reached"

    return {"eol_year": eol_year, "age": age, "ratio": round(ratio, 2), "status": status}



def ring_angle(ratio):
    """Map the share of life used to an angle on the ring."""
    if ratio <= 1:
        return 30 + ratio * 210        # In use runs from 30 to 240 degrees
    # past the assumed lifetime: move through End of life (240 to 285 degrees)
    return 240 + min((ratio - 1) / 1.5, 1) * 45