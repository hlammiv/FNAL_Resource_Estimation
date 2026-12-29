"""The results in the chapter table (Table 1.1) and the top-line bullets vs the chapter models.

test_table.py checks each row's register and hard-operation count. This file checks what the
table adds to them: the 2033 first-result and campaign wall times, and the status symbols.

The wall times are read from the paper in reading order and compared with the models at the
printed precision, and nothing is written down twice. Each symbol must be the one its model
gives: the upper end of the range against the target, the worse of register and hard
operations, or for the campaign against the five-year window. Fits means at or below the target
(ruling 2026-12-20: a value over it does not fit even when it rounds to it), near means below 3 times it, and anything else is not yet fitting.
A lower bound below its target is open; at or above it, it takes near or not yet fitting by the
same rule (PR-q-09, 2026-11-13).

Three things fail the run: a wall time that does not round to its model, a printed number with
no source in SPEC, and a symbol that disagrees with its model. Qualifiers such as a lower-bound
mark are the chapter's statement and are not checked.

Runs through sync_paper.sh, which copies this file beside the other tests; it needs the paper.
"""

import re
from functools import lru_cache
from pathlib import Path

import pytest

from estimates import load
from estimates.common import SECONDS_PER_YEAR as YEAR

DOC = Path(__file__).resolve().parents[3]
OVERVIEW = DOC / "main-overview.tex"
WINDOW_S = 5 * YEAR
TARGET = {"2028": 1e5, "2033": 1e9}
LABEL = {"nu_nucleus": 2, "mu2e_0nubb": 3, "hybrid_lqcd": 4, "qgp_transport": 5, "collider": 6,
         "curved_space": 7, "baryogenesis": 8, "chiral": 9, "finite_density": 10}
LQ_TARGET = {"2028": 250, "2033": 1000}
NEAR = 3.0
SECONDS = {"h": 3600.0, "d": 86400.0, "yr": YEAR, "mo": YEAR / 12}   # "h": CH91121, Ch. 9's 2033 first result '10.3 h'

# Not results: removed before numbers are read.
NOT_NUMBERS = (r"\\fits(?:yes|near|no|open)",)
NUMBER = re.compile(r"(\\sim\s*)?(\d+(?:\.\d+)?)(?:\\times\s*10\^\{(\d+)\})?")
UNIT = re.compile(r"\$?\s*(\\times|\\%|yr\b|d\b|h\b|mo\b|LQ\b)")


@lru_cache(maxsize=None)
def result(ch, era):
    module = load(ch)
    return module.model(module.Assumptions(), era)


def pick(value, end):
    return value[end] if isinstance(value, (tuple, list)) else value


def ops(ch, era, end=1):
    return pick(result(ch, era).hard_ops, end)


def lq(ch, era, end=1):
    return pick(result(ch, era).lq, end)


def x(ch, era, key, end=1):
    return pick(result(ch, era).intermediates[key], end)


def over(ch, era, end=1):
    """Per-shot hard operations as a multiple of the era's target."""
    return ops(ch, era, end) / TARGET[era]


def campaign_over_window(ch, end=1):
    return x(ch, "2033", "wall_campaign_s", end) / WINDOW_S


# Cells whose per-shot count is a lower bound (the table prints ${\gtrsim}$; test_table.py t_rel). A campaign is a lower
# bound when its 2033 shot is. PR-q-09 (2026-11-13, replaces referee follow-up F6): a lower bound below 1x its target
# is open; at or above 1x it is near or a miss by the point-value thresholds. The bound applies to the hard operations
# only; the register is a point value.
# rn_est v2 (2026-11-14) to CH91121 (2026-11-21): Ch. 9's 2033 cell printed ${\gtrsim}$ for the SU(2)-Higgs N_CS test.
# The gauged-ladder target is a point count (nothing omitted from the sweep), so (9, "2033") left the set.
LOWER_BOUND = {(5, "2028"), (8, "2028"), (10, "2028"), (5, "2033"), (6, "2033"), (8, "2033"), (10, "2033")}   # R5-ch01-K02 (2026-12-23): Ch. 5 added, its counts omit the controlled A_k (2028) and are stated lower bounds (2033)


ORDER = (r"\fitsyes", r"\fitsopen", r"\fitsnear", r"\fitsno")


def status(ratio, lower_bound=False):
    """The symbol for a value as a multiple of its target. A lower bound below the target is open; at or above it,
    it cannot fit, so it is near below NEAR and a miss from NEAR on."""
    rounded = float(f"{ratio:.2g}")
    if lower_bound and ratio < 1.0:
        return r"\fitsopen"
    if ratio <= 1.0 and not lower_bound:
        return r"\fitsyes"
    return r"\fitsnear" if rounded < NEAR else r"\fitsno"


def machine_status(ch, era):
    """The worse of register and hard operations, at the upper end of each range."""
    return max(status(lq(ch, era) / LQ_TARGET[era]), status(over(ch, era), (ch, era) in LOWER_BOUND), key=ORDER.index)


def campaign_status(ch):
    return status(campaign_over_window(ch), (ch, "2033") in LOWER_BOUND)


def wall_sources(ch, key):
    value = result(ch, "2033").intermediates[key]
    return [lambda: value[0], lambda: value[1]] if isinstance(value, (tuple, list)) else [lambda: value]


# Ranges printed as one number because the model gives one value at the printed precision.
ONE_VALUE = {(2, "wall_first_result_s"), (2, "wall_campaign_s"), (8, "wall_first_result_s"),
             (8, "wall_campaign_s")}   # MD1223-08-N (2026-12-23): Ch. 9's two cells left, they print the range
DIGITAL = sorted(LABEL.values())


def sources(ch, key):
    found = wall_sources(ch, key)
    return found[:1] if (ch, key) in ONE_VALUE else found


def table_rows():
    rows = {}
    for line in OVERVIEW.read_text().splitlines():
        m = re.match(r"\\ref\{ch:(\w+)\}\s*&", line)
        if m and m.group(1) in LABEL:
            cells = [c.strip() for c in re.split(r"(?<!\\)&", line)]
            assert len(cells) == 6, f"expected 6 columns: {line[:80]}"
            rows[LABEL[m.group(1)]] = dict(zip(("2028", "2033", "first", "campaign"), cells[2:]))
    return rows


def tokens(cell):
    """(text, value, unit, approximate) for each number in a cell, in reading order. A number
    joined by -- to the next takes that number's unit: $6.0$--$25$ d is two values in days."""
    for pattern in NOT_NUMBERS:
        cell = re.sub(pattern, " ", cell)
    out = []
    for m in NUMBER.finditer(cell):
        unit = UNIT.match(cell[m.end():])
        exponent = int(m.group(3)) if m.group(3) else 0
        out.append({"text": m.group(2), "scale": 10.0 ** exponent, "unit": unit.group(1) if unit else None,
                    "approx": bool(m.group(1)), "joined": cell[m.end():].lstrip("$ ").startswith("--")})
    for here, next_one in zip(reversed(out[:-1]), reversed(out[1:])):
        if here["unit"] is None and here["joined"]:
            here["unit"] = next_one["unit"]
    return out


def significant(text):
    digits = text.replace(".", "").lstrip("0")
    return len(digits) if "." in text else max(1, len(digits.rstrip("0")))


def agrees(token, value):
    """Does value round to the printed number at the printed significant figures?"""
    printed = float(token["text"])
    value = value / SECONDS.get(token["unit"], 1.0) / token["scale"]
    if token["approx"]:
        return abs(value / printed - 1) < 0.05
    return float(f"{value:.{significant(token['text'])}g}") == printed


def test_every_digital_chapter_has_a_row():
    assert set(table_rows()) == set(DIGITAL)


@pytest.mark.parametrize("ch", DIGITAL)
@pytest.mark.parametrize("col,key", [("first", "wall_first_result_s"), ("campaign", "wall_campaign_s")])
def test_wall_times_match_the_models(ch, col, key):
    found = tokens(table_rows()[ch][col])
    wanted = sources(ch, key)
    assert len(found) == len(wanted), (
        f"Ch. {ch} {col}: {len(found)} numbers printed {[t['text'] for t in found]}, {len(wanted)} have a source")
    for token, value in zip(found, wanted):
        assert agrees(token, value()), (
            f"Ch. {ch} {col}: prints {token['text']} {token['unit'] or ''}, model gives "
            f"{value() / SECONDS.get(token['unit'], 1.0):.4g}")


@pytest.mark.parametrize("ch", DIGITAL)
@pytest.mark.parametrize("col", ["2028", "2033", "campaign"])
def test_status_symbols_match_the_models(ch, col):
    cell = table_rows()[ch][col]
    printed = re.findall(r"\\fits(?:yes|near|no|open)\b", cell)
    assert len(printed) == 1, f"Ch. {ch} {col}: expected one symbol: {cell}"
    wanted = campaign_status(ch) if col == "campaign" else machine_status(ch, col)
    assert printed[0] == wanted, f"Ch. {ch} {col}: prints {printed[0]}, model gives {wanted}"


# The bullets above the table: what they count and range over comes from the same sources.

def top_line():
    return re.sub(r"\s+", " ", OVERVIEW.read_text())


def test_registers_bullet():
    registers = [lq(ch, "2028") for ch in DIGITAL]
    assert f"All nine 2028 benchmarks fit the 250-LQ register, at {min(registers):.0f}--{max(registers):.0f} LQ." in top_line()
    assert max(registers) <= 250
    large = [lq(ch, "2033") for ch in (6, 7, 8, 10)]   # staggered ruling 2026-11-13: Ch. 5 dropped to 2^3 (436-536 LQ); was (5, 6, 7, 9)
    # NUM1117-1 2026-11-17: the bullet named Chs. 6-10 (upper ends 964, 1050, 1000, 1235, 1014); was 'reach ... LQ in Chs.' 6, 7, 9
    # CH91121 2026-11-21: Ch. 9's ladder is 833 LQ, below 1000, so the bullet names Chs. 6-8 and 10 (964-1050)
    # MD1223-97 (2026-12-25): Ch. 2's 12C target holds 600 LQ, so it left the list (was [2, 6, 7, 8, 10] with the 909-LQ triton)
    assert [ch for ch in DIGITAL if lq(ch, "2033") > 900] == [6, 7, 8, 10] and lq(9, "2033") < 900 and lq(2, "2033") == 600
    assert (f"The 2033 registers of Chs.~\\ref{{ch:collider}}--\\ref{{ch:baryogenesis}} and~\\ref{{ch:finite_density}} reach "
            f"${min(large):.0f}$--${max(large):.0f}$ LQ, from ${100 * (1 - min(large) / 1000):.0f}\\%$ below to "
            f"${100 * (max(large) / 1000 - 1):.0f}\\%$ above 1000 LQ") in top_line()


# PR-cross-1 2026-11-13: the bullet compares upper ends (5.6 to 41). Ch. 3 string-count Trotter step (2026-11-13):
# Ch. 3's 2033 headline is 4.7x, so six 2033 instances exceed 1e9, from 4.7 to 41 (was five, 5.6 to 41).
# RV1118-3d (2026-11-18): Ch. 3 at the USDB gap is 2.0x, still above 1e9, so six, from 2 to 44
# CH91121 (2026-11-21): Ch. 9's ladder is 0.93x, so six 2033 instances exceed 1e9, from 2 to 25 (was seven, 2 to 44);
# its 2028 slab is 1.08x (1.1 at two digits), still one of the five, and the 2028 ends stay 1.1 and 9.1
# Ruling R1 (H. Lamm, 2026-12-20), 4 T per AND: Ch. 5 (0.83x) and Ch. 9 (0.84x) fall under 1e5, and Ch. 6 (1.035x)
# is over it though it rounds to 1.0 (ruling 2026-12-20: marked near), so three 2028 benchmarks exceed it
# (Chs. 6, 8, 10), from 1.04 (Ch. 6) to 9.0 (Ch. 8). 2033: six, from 2 to 23 (Ch. 6's upper end, was 25).
# MD1223-55 (2026-12-23): Ch. 6's upper end is 19 with the published electric transform (was 20).
@pytest.mark.parametrize("era,target,lo_end,count,fmt", [("2028", r"$10^{5}$", 1, "Three", ("{:.3g}", "{:.1f}")),
                                                         ("2033", r"$10^{9}$", 1, "Six", ("{:.2g}", "{:.2g}"))])
def test_hard_operations_bullet(era, target, lo_end, count, fmt):
    above = [ch for ch in DIGITAL if over(ch, era) > 1.0]
    assert len(above) == {"Two": 2, "Three": 3, "Five": 5, "Six": 6, "Seven": 7}[count]   # RV1118-8b-mark: Ch. 8's nucleation circuit with the dissipator (13x)
    lo = min(over(ch, era, lo_end) for ch in above)
    hi = max(over(ch, era) for ch in above)
    # re-pinned 2026-12-23 (markup card): the 2033 sentence lost its comma, 'exceed $10^{9}$ by factors of' (was ', by factors of' in both)
    sep = {"2028": ",", "2033": ""}[era]
    assert (f"{count} of the nine {era} " in top_line()
            and f"exceed {target}{sep} by factors of {fmt[0].format(lo)} to {fmt[1].format(hi)}" in top_line())


def test_co_design_band_in_bullet():
    # re-pinned 2026-12-23 (markup card): its own sentence, was ', and two of those (...) reach the co-design band, only at their upper ends'
    # R11-ch01-05 (2026-12-29): 'co-design target' is the defined term, was 'reach the co-design band only at their upper ends.'
    assert ("Two of those (Chs.~\\ref{ch:collider} and~\\ref{ch:baryogenesis}) are "
            "co-design targets only at their upper ends.") in top_line()
    assert [ch for ch in DIGITAL if over(ch, "2033") >= 10] == [6, 8]   # card R4-ch07-S06 (2026-12-22): Ch. 7 with phasing groups is 4.7x (was [6, 7, 8])   # CH91121: Ch. 9 left (0.93x); RV1118-8b-mark: Ch. 8 at 13x   # staggered ruling 2026-11-13: Ch. 5 on 2^3 is 2.5-9.4x (was [5, 6, 7, 9])
    assert over(6, "2033", 0) < 10 <= over(6, "2033", 1)      # "Ch. 6 at its upper end"
    assert over(8, "2033", 0) < 10 <= over(8, "2033", 1)      # RV1118-8b-mark: "Chs. 6 and 8 only at their upper ends"


def test_machine_time_bullet():
    within = [ch for ch in DIGITAL if campaign_over_window(ch) <= 1 and (ch, "2033") not in LOWER_BOUND]
    assert within == [2, 3, 4, 7, 9]    # R9-ch04-07 2026-12-28: Ch. 4 with three subtrees and measurement layers is 0.86-3.1 yr, still inside    # CH91121 2026-11-21: Ch. 9's ladder campaign, 20.4 d, a point value       # RV1118-4d 2026-11-19: Ch. 4 at the unary-iteration load only (1.6-4.6 yr) fits          # rn_est v2 2026-11-14: Ch. 9 (2.1-2.8 yr) is a lower bound below the window; F6: Ch. 8 is one
    assert [ch for ch in DIGITAL if campaign_status(ch) == r"\fitsopen"] == [8]   # CH91121: Ch. 9 fits (was open)  # PR-q-09: Ch. 10 (1.7x) is near; rn_est v2: Ch. 9 open
    misses = [ch for ch in DIGITAL if campaign_status(ch) in (r"\fitsnear", r"\fitsno")]
    assert misses == [5, 6, 10]
    text = top_line()
    assert ("Five of the nine campaigns fit the five-year window on one machine. Ch.~\\ref{ch:baryogenesis} gives a "
            "lower bound below it, but its scan") in text   # CH91121 2026-11-21 (was 'Four ... Chs. 8 and 9 give lower bounds')   # VP2-ch1-a 2026-11-15 split   # re-pinned rn_est v2 2026-11-14 (PR-q-09: 'Ch. 8's gives a lower bound')
    assert "free-lattice readout" not in text      # CH91121: the clause went with the SU(2)-Higgs N_CS test (VP2-ch1-a 2026-11-15)
    assert "The other three miss at their upper ends" in text
    # RV1118-10c (2026-11-18): with the filter degree from the mass-term bound, Ch. 10's depth floor at the upper end
    # (6.2 yr) also exceeded the window (was 'every range but Ch. 10's'). 2026-12-21: Ch. 10's T-depth rescaled to the
    # T count its schedule was built for puts its floor at 4.7 yr, inside the window, so more factories close its gap only
    assert [ch for ch in misses if x(ch, "2033", "floor_wall_s") <= WINDOW_S] == [10]
    # 2026-12-21: the floor is shots x D_R x t_r in Chs. 5, 6 and 10 alike, the bound of the overview's rule (was D_T)
    # re-pinned 2026-12-23 (markup card): two sentences, was 'The depth bound alone (the shots times ...) exceeds five years at the upper ends of ...'
    assert ("The depth bound is the shots times $(D_T+D_M)\\times 10\\,\\mu$s. Alone it exceeds five years at the upper "
            "ends of Chs.~\\ref{ch:qgp_transport} and~\\ref{ch:collider}, so more factories close only "
            "Ch.~\\ref{ch:finite_density}'s gap.") in text   # VP2-ch1-a 2026-11-15 split;   # re-pinned 2026-11-12 (batch 6): the sentence now continues with Ch. 8's scan  # NUM1117-1 2026-11-17: was 'At the upper end of every range but Ch.~\\ref{ch:finite_density}'s, ...'
    assert f"{float(f'{campaign_over_window(5):.2g}'):.0f}\\times$ (Ch." in text
    lo, hi = result(8, "2033").intermediates["nucleation_scan_yr_with_prep_band"]      # batch 6, 2026-11-12: new clause, Ch. 8 model (7.81-50.2 yr at 10 temperatures, card RF3-ch8-M3; 78.1-501.9 at 100 points)
    assert f"scan reaches ${{\\gtrsim}}\\,{lo:.2g}$--${hi:.2g}$ yr with Gibbs preparation" in text   # card R4-ch08-N09: a lower bound
    assert lo * YEAR > WINDOW_S                      # the clause says the scan misses the window


def test_far_end_bullet():
    """The bullet names the beyond-RFI region without numbers; those stay in the chapters (H. Lamm, 2026-11-06)."""
    text = top_line()
    assert "lie in the beyond-RFI region" in text
    r2, r3 = result(2, "codesign"), result(3, "codesign")
    assert min(r2.hard_ops) >= 1e12 and min(r3.hard_ops) >= 1e12


def walls_2028(ch):
    """Every 2028 wall time a chapter prints for its benchmark, in seconds: the first result where the model has one,
    the campaign, and for Ch. 2 the campaign at the explicit circuit's T-depth."""
    r = result(ch, "2028")
    out = []
    for key in ("wall_first_result_s", "wall_campaign_s", "wall_campaign_depth_s"):
        v = r.intermediates.get(key)
        if v is not None:
            out += list(v) if isinstance(v, (tuple, list)) else [v]
    return out


def test_wall_time_sentence():
    # AUD1121-1 (2026-11-21): the two ends are the minimum and maximum over all nine models (the earlier pin named
    # Chs. 9 and 8 without checking that). Shortest: Ch. 5's first result from the explicit circuit, 19 s (CIRC1118-2).
    # Longest: Ch. 2 at its circuit's T-depth, 7.2 h (CIRC1118-4), above Ch. 8's 6.8 h (RV1118-8d) and Ch. 4's 6.4 h.
    text = top_line()
    lo = {ch: min(walls_2028(ch)) for ch in DIGITAL}
    hi = {ch: max(walls_2028(ch)) for ch in DIGITAL}
    # CH91121 (2026-11-21): the shortest is now Ch. 9's slab first result, 4.9 s (49 shots of 94.5-108 ms), below Ch. 5's 19 s
    # Ruling R1/R4 (2026-12-20): Ch. 2's depth wall falls to 4.7 h and Ch. 4's measurement layers raise it to 7.1 h,
    # the longest; Ch. 9's first result is 3.9-5.4 s, its low end still the shortest.
    assert min(lo, key=lo.get) == 9 and max(hi, key=hi.get) == 4
    assert x(8, "2028", "slope_wall_min") * 60 == pytest.approx(hi[8])
    # re-pinned 2026-12-23 (markup card): was 'from $3.9$~s (the first result of Ch.~\ref{ch:chiral}) to'
    assert (f"from ${lo[9]:.2g}$~s (Ch.~\\ref{{ch:chiral}}) to "
            f"${hi[4] / 3600:.1f}$~h (Ch.~\\ref{{ch:hybrid_lqcd}})") in text


REACTION_MEASURED_OVER_ASSUMED = 6.3    # 63 us measured against the 10 us assumed (Overview, T-depth paragraph)


def campaign_at_measured_reaction(ch, end=1):
    """The 2033 campaign with every T-depth layer at 63 us: the longer of the printed campaign and 6.3 x its depth floor."""
    return max(x(ch, "2033", "wall_campaign_s", end), REACTION_MEASURED_OVER_ASSUMED * x(ch, "2033", "floor_wall_s", end))


def test_measured_reaction_time_sentence():
    # AUD1121-1 (2026-11-21): no test covered this sentence. Ch. 4 joined it when RV1118-4d made its campaign fit at
    # 10 us while fully depth-bound (10-29 yr at 63 us; 5.4-19 yr since card R9-ch04-07, 2026-12-28). Chs. 5 and 6 miss by more than 3x at 10 us already and are
    # not named. Chs. 2, 3 and 9 stay inside the window.
    has_depth = [ch for ch in DIGITAL if result(ch, "2033").intermediates.get("floor_wall_s") is not None]
    # MD1223-08-N (2026-12-23): every 2033 target has a T-depth (was: all but [2, 9]). Chs. 2 and 9 stay inside the
    # window at 63 us, at 0.86 yr and 0.56 yr
    # MD1223-97 (2026-12-25): Ch. 2 is 12C. Its depth bound holds D_T + D_M and the failed attempts, 49.7 d, and
    # 6.3 times that is 0.86 yr again (the triton's bound was 49.6 d)
    # MD1223-98-1 (2026-12-25): the 12C step is 0.004 MeV^-1 (was 0.003). The depth bound is 41.5 d and 6.3 times
    # that is 0.71 yr (was 0.86 yr)
    assert has_depth == DIGITAL
    assert "have no T-depth and thus no correction" not in top_line()
    over = {ch: campaign_at_measured_reaction(ch) / WINDOW_S for ch in has_depth}
    exceed = [ch for ch in has_depth if over[ch] > 1]
    assert (round(5 * over[2], 2), round(5 * over[9], 2)) == (0.71, 0.56)
    assert exceed == [4, 5, 6, 7, 8, 10]   # card R4-ch07-S07 (2026-12-22): Ch. 7 with one phasing group runs at its depth bound, 1.8x the window at 63 us
    named = [ch for ch in exceed if campaign_status(ch) != r"\fitsno"]
    assert named == [4, 7, 8, 10]
    # Card R9-ch04-07 (2026-12-28): Ch. 4 counts three parallel subtrees with their measurement layers. Its depth
    # bound is 0.86-3.1 yr, so at 63 us the campaign is 5.4-19 yr, 1.1-3.9 times the window (was 10-29 yr, up to
    # 5.8 times). It still exceeds five years, but no longer by more than 5x. Ch. 10 alone does (5.8x).
    assert [ch for ch in named if over[ch] > 5] == [10] and 3.8 < over[4] < 3.9
    assert campaign_at_measured_reaction(4, 0) / WINDOW_S > 1          # Ch. 4 exceeds five years at both ends
    # re-pinned 2026-12-28 (card R9-ch04-07): was 'Chs. 4 and 10 do so by more than 5x at their upper ends.'
    # re-pinned 2026-12-23 (markup card): two sentences, was '... exceed five years, Chs. 4 and 10 by more than $5\times$ at their upper ends.'
    assert ("At the measured $63\\,\\mu$s, the campaigns of Chs.~\\ref{ch:hybrid_lqcd}, \\ref{ch:curved_space}, \\ref{ch:baryogenesis} and~"
            "\\ref{ch:finite_density} exceed five years. Ch.~\\ref{ch:finite_density} does so by more "
            "than $5\\times$ at its upper end.") in top_line()


# AUD1121-6 (2026-11-21): wall-time cells that print the lower-bound mark. Chs. 8-10 had it. Chs. 5 and 6 call their
# 2033 wall times lower bounds in the chapter (omitted shots and circuit parts), so their cells now carry it too.
# Their marks do not move (a lower bound above its target takes the mark of its value). Ch. 2 is held: its campaign
# is inside the window, so the mark rule would turn it open.
WALL_LOWER_BOUND = {5, 6, 8, 10}      # CH91121 (2026-11-21): Ch. 9's ladder walls have no mark (was in). MD1223-08-N (2026-12-23): a layer schedule, still no mark


@pytest.mark.parametrize("ch", DIGITAL)
def test_wall_cells_marked_as_lower_bounds(ch):
    row = table_rows()[ch]
    for col in ("first", "campaign"):
        assert ("\\gtrsim" in row[col]) == (ch in WALL_LOWER_BOUND), (ch, col, row[col])