'''
Created on Mar 28, 2019

Jan 27, 2023

@author: miki
'''

import math
from collections import OrderedDict
from copy import deepcopy

import scipy.constants

from mincalclib.mineral_constants import (
    dict_molecular_weights, dict_oxydes_by_formula,
    dict_cations_by_formula, list_oxides_order, list_cations_order,
    dict_mineral_oxigens, dict_cation_labels, dict_ideal_cations,
)

# Module-level state (kept minimal for backward compatibility)
oxygens_in_formula_list = []
dict_completo = {}
dict_data_recalc_Ox = {}


def formula_for_a_list_of_dict_oxides(lista):
    """Recalculate structural formula for a list of oxide analyses."""
    global dict_completo
    listaOUT = []
    for input_data_OX_single_dict in lista:
        formula_from_oxides(input_data_OX_single_dict)
        listaOUT.append(dict_completo)
    return listaOUT


def flat(key):
    return key.upper().lower()



def compareLabelsDictDataToListOx(dict_data, list_oxides_order):
  dict_unsorted_data_recalc_Ox = {}
  for key,val in dict_data.items():
    matched = False
    for k in list_oxides_order: # controlla tutti i termini nella list_oxides_order (e.g., sample, mineral
      if flat(k) in flat(key):
        dict_unsorted_data_recalc_Ox[k] = dict_data[key]
        matched = True
        break
    if not matched:
      # Keep unmatched keys as-is (e.g. text comment columns)
      dict_unsorted_data_recalc_Ox[key] = dict_data[key]

  return dict_unsorted_data_recalc_Ox

## RIORDINA un dict di ossidi {'SiO2':23.34, 'TiO2':1.2}
## PERO' deve avere già i labels corretti come in list_oxides_order
def sortDictOxides(dict_unsorted_Ox):
    dict_sorted_Ox = {}
    for k in list_oxides_order:
        if k in dict_unsorted_Ox:
            dict_sorted_Ox[k] = dict_unsorted_Ox[k]
    # Also include any keys not in the order list (e.g. extra columns)
    for k, v in dict_unsorted_Ox.items():
        if k not in dict_sorted_Ox:
            dict_sorted_Ox[k] = v
    return dict_sorted_Ox

## RIORDINA un dict di cationi {'Si':23.34, 'Ti':1.2}
## PERO' deve avere già i labels corretti come in list_oxides_order
def sortDictCations(dict_unsorted_cats):
    dict_sorted_Ox = {}
    for k in list_cations_order:
        if k in dict_unsorted_cats:
            dict_sorted_Ox[k] = dict_unsorted_cats[k]
    # Also include any keys not in the order list
    for k, v in dict_unsorted_cats.items():
        if k not in dict_sorted_Ox:
            dict_sorted_Ox[k] = v
    return dict_sorted_Ox

def formula_from_oxides(mineral_Ox_dict):
    """Recalculate structural formula from wt% oxides for a single analysis.

    Pipeline: normalize labels → sum oxides → mol proportions → oxygen proportions
    → cations apfu → rename cation keys → merge into result dict.
    """
    global dict_completo, dict_data_recalc_Ox

    # Normalize oxide labels to canonical names
    mineral_Ox_dict = compareLabelsDictDataToListOx(mineral_Ox_dict, list_oxides_order)

    # Copy wt% oxides and compute sum
    dict_wt_perc_oxides = deepcopy(mineral_Ox_dict)
    sum_oxides(mineral_Ox_dict)

    # Mole proportions (wt% / molecular weight)
    dict_mol_proportion, mol_prop_sum = mol_proportion(dict_wt_perc_oxides)

    # Multiply by oxygens per formula unit
    mol_by_oxygens_dict, mol_prop_by_oxygens_sum = multipl_by_num_oxygens(dict_mol_proportion)

    # Oxygen proportions (normalized to formula oxygen count)
    dict_oxygens_prop = oxygen_proportion(
        dict_wt_perc_oxides, mol_by_oxygens_dict, mol_prop_by_oxygens_sum
    )

    # Cations per formula unit (apfu)
    cats_per_oxy_dict, cation_per_oxy_sum = cations_apfu(dict_oxygens_prop)

    # Add OX (formula oxygen count) and SUMcat
    oxygens = oxygens_in_formula_list[-1] if oxygens_in_formula_list else 0
    dict_data_recalc_Ox = mineral_Ox_dict
    dict_data_recalc_Ox['OX'] = oxygens

    cats_per_oxy_dict['SUMcat'] = round(cation_per_oxy_sum, 3)

    # Rename oxide keys to cation labels (FeO→Fe2, SiO2→Si, etc.)
    cats_per_oxy_dict = changeALLKeys(cats_per_oxy_dict)

    # Sort oxides and cations into canonical order
    dict_ordered_Ox = sortDictOxides(dict_data_recalc_Ox)
    sorted_cats = sortDictCations(cats_per_oxy_dict)

    # Merge into result
    dict_completo = deepcopy(dict_ordered_Ox)
    dict_completo.update(sorted_cats)

    return dict_completo


def sum_oxides(mineral_dict1):
    summa = 0
    for oxides_value in mineral_dict1.values():
        if isinstance(oxides_value, (int, float)):
            summa += oxides_value
        # skip non-numeric values (Sample, mineral, text comments)

    mineral_dict1.update({"OxSum": round(summa, 2)})
    global dict_data_recalc_Ox
    dict_data_recalc_Ox = mineral_dict1
    return round(summa, 2)


def addValueDict(key, val, old_dict, new_dict):
    new_dict.update({key: val})
    return new_dict


def mol_proportion(wt_oxides_dict):
    mol_proportion_dict_tmp = OrderedDict()
    mol_prop_sum_tmp = 0
    for k, v in wt_oxides_dict.items():
        if not isinstance(v, (int, float)):
            continue  # skip non-numeric (Sample, mineral, comments)
        if k in dict_molecular_weights:
            mol_prop = v / dict_molecular_weights[k]
            mol_proportion_dict_tmp[k] = mol_prop  # no intermediate rounding
            mol_prop_sum_tmp += mol_prop
        elif k not in ('Sample', 'mineral', 'OxSum', 'OX'):
            # Only warn for keys that look like oxide formulas (e.g. Fe2O3, TiO2)
            # Silently skip text/comment columns
            if 'O' in k and k[0].isupper() and len(k) <= 7:
                import warnings
                warnings.warn(f"No molecular weight for oxide '{k}' — skipping. "
                              f"Add it to dict_molecular_weights in mineral_constants.py")
    return mol_proportion_dict_tmp, mol_prop_sum_tmp


def multipl_by_num_oxygens(mol_proportion_dict1):
    """Multiply mole proportions by oxygens per formula unit."""
    mol_by_oxygens_dict_tmp = OrderedDict()
    mol_prop_by_oxygens_sum_tmp = 0
    for k, v in mol_proportion_dict1.items():
        if k in dict_oxydes_by_formula:
            mol_by_oxygens = v * dict_oxydes_by_formula[k]
            mol_by_oxygens_dict_tmp[k] = mol_by_oxygens
            mol_prop_by_oxygens_sum_tmp += mol_by_oxygens
    return mol_by_oxygens_dict_tmp, mol_prop_by_oxygens_sum_tmp


def oxygen_proportion(mineral_input_dict, mol_by_oxygens_dict, mol_prop_sum):
    oxygens_prop_dict_tmp = OrderedDict()
    mineral_label = mineral_input_dict.get('mineral', '')
    oxygens = None
    for k, v in dict_mineral_oxigens.items():
        if k.lower() == str(mineral_label).lower():
            oxygens = v
            break
    if oxygens is None:
        raise ValueError(f"Unknown mineral label: '{mineral_label}'. "
                         f"Available: {sorted(dict_mineral_oxigens.keys())}")
    if mol_prop_sum == 0:
        raise ValueError("mol_prop_sum is zero — cannot compute oxygen proportion. "
                         "Check that oxides have valid molecular weights.")

    oxygens_in_formula_list.append(oxygens)

    for k, v in mol_by_oxygens_dict.items():
        oxygen_prop = v * (oxygens / mol_prop_sum)
        oxygens_prop_dict_tmp[k] = oxygen_prop  # no intermediate rounding

    return oxygens_prop_dict_tmp


def cations_apfu(oxygens_prop_dict_tmp):
    cats_per_oxy_dict_tmp = OrderedDict()
    cats_per_oxy_sum_tmp = 0
    for k, v in oxygens_prop_dict_tmp.items():
        if k not in dict_cations_by_formula:
            import warnings
            warnings.warn(f"No cation ratio for '{k}' — skipping")
            continue
        cation_per_oxy = v * dict_cations_by_formula[k]
        cats_per_oxy_dict_tmp[k] = cation_per_oxy  # no intermediate rounding
        cats_per_oxy_sum_tmp += cation_per_oxy

    return cats_per_oxy_dict_tmp, cats_per_oxy_sum_tmp


def changeALLKeys(cats_dict):
    """Rename oxide keys to cation labels (FeO→Fe2, SiO2→Si, etc.)."""
    for key in list(cats_dict.keys() & dict_cation_labels.keys()):
        new_key = dict_cation_labels[key]
        cats_dict[new_key] = cats_dict[key]
        del cats_dict[key]
    return cats_dict


# Fe3+ estimation method: 'droop' or 'ysite' (garnet only)
# 'droop'  = Droop (1987) equation: Fe3 = 2*X*(1 - T/SUMcat)
# 'ysite'  = Y-site deficit (garnet): Fe3 = 2 - Al.VI - Ti - Cr
FE3_METHOD = 'droop'


def estimate_fe3_droop(mine, single):
    """Estimate Fe3+ using Droop (1987) equation.

    Fe3 = 2 * X * (1 - T / SUMcat)
    where X = oxygens in formula, T = ideal cation count (mineral-specific).
    Only applies when Fe3 was not measured (all Fe reported as FeO).
    Negative results are clamped to 0. Updates Fe2 accordingly.
    """
    if 'Fe3' in single:
        return
    X = dict_mineral_oxigens.get(mine)
    T = dict_ideal_cations.get(mine)
    if X is None or T is None:
        return
    sumcat = single.get('SUMcat', 0)
    if sumcat <= 0:
        return
    fe_total = single.get('Fe2', 0) + single.get('Fe3', 0)
    fe3 = 2 * X * (1 - T / sumcat)
    fe3 = max(0, min(fe3, fe_total))  # clamp to [0, Fe_total]
    single['Fe3'] = round(fe3, 3)
    single['Fe2'] = round(fe_total - fe3, 3)


def estimate_fe3_ysite(single):
    """Estimate Fe3+ for garnet using Y-site deficit method (GISELLA approach).

    Fe3 = 2 - Al.VI - Ti - Cr
    The Y site (octahedral) should contain 2 cations total.
    Requires Al_VI to be already calculated.
    Capped at Fe_total, clamped at 0. Updates Fe2 accordingly.
    """
    if 'Fe3' in single:
        return
    alvi = single.get('Al_VI', 0)
    ti = single.get('Ti', 0)
    cr = single.get('Cr', 0)
    fe_total = single.get('Fe2', 0) + single.get('Fe3', 0)
    y_remaining = 2 - alvi - ti - cr
    fe3 = max(0, min(y_remaining, fe_total))
    single['Fe3'] = round(fe3, 3)
    single['Fe2'] = round(fe_total - fe3, 3)


def estimate_fe3(mine, single):
    """Dispatch to the configured Fe3+ estimation method."""
    if FE3_METHOD == 'ysite' and mine == 'grt':
        estimate_fe3_ysite(single)
    else:
        estimate_fe3_droop(mine, single)


def extract_check_calc_specific_sites(recalc_data_oxides_cats_OX_list):
    """Group analyses by mineral and apply mineral-specific site distribution
    and thermobarometry calculations."""
    lista = list(recalc_data_oxides_cats_OX_list)

    # Group analyses by mineral
    minerals = []
    for l in lista:
        if l['mineral'] not in minerals:
            minerals.append(l['mineral'])
    dict_of_list = {m: [] for m in minerals}
    for l in lista:
        dict_of_list[l['mineral']].append(l)

    for mine, value in dict_of_list.items():
        if mine == 'grt':
            # GARNET#
            for single in value:
                # --- Step 1: T site (tetrahedral) ---
                Si_T = min(single['Si'], 3)
                if 3 - single['Si'] > 0:
                    Al_T = min(single['Al'], 3 - Si_T)
                else:
                    Al_T = 0
                Sum_T = Si_T + Al_T
                Al_VI = single['Al'] - Al_T  # octahedral Al
                single['Al_VI'] = round(Al_VI, 3)

                # --- Step 2: Fe3 estimation (updates Fe2 if estimated) ---
                estimate_fe3(mine, single)

                # --- Step 3: Y site (octahedral) ---
                Si_Y = max(0, single['Si'] - 3)
                Al_Y = Al_VI
                Ti_Y = single['Ti']
                Cr_Y = single['Cr']

                y_used = Si_Y + Al_Y + Ti_Y + Cr_Y
                Mg_Y = min(single['Mg'], max(0, 2 - y_used))
                y_used += Mg_Y
                Fe2_Y = min(single['Fe2'], max(0, 2 - y_used))
                y_used += Fe2_Y
                Mn_Y = min(single['Mn'], max(0, 2 - y_used))
                Sum_Y = y_used + Mn_Y

                # --- Step 4: X site (dodecahedral) ---
                Mg_X = single['Mg'] - Mg_Y
                Fe2_X = single['Fe2'] - Fe2_Y
                Mn_X = single['Mn'] - Mn_Y
                Ca_X = single['Ca']
                Na_X = single['Na']
                Y_X = single.get('Y', 0)
                Sum_X = Y_X + Mg_X + Fe2_X + Mn_X + Ca_X + Na_X

                # --- Step 5: End-members (using updated Fe2) ---
                x_denom = single['Fe2'] + single['Mg'] + single['Ca'] + single['Mn']
                if x_denom > 0:
                    alm = single['Fe2'] / x_denom
                    py = single['Mg'] / x_denom
                    gr = single['Ca'] / x_denom
                    sps = single['Mn'] / x_denom
                    XFe = single['Fe2'] / x_denom
                    XMg = single['Mg'] / x_denom
                    XCa = single['Ca'] / x_denom
                    XMn = single['Mn'] / x_denom
                else:
                    alm = py = gr = sps = XFe = XMg = XCa = XMn = 0

                # --- Store all results ---
                single.update({'alm': round(alm, 3)})
                single.update({'py': round(py, 3)})
                single.update({'gr': round(gr, 3)})
                single.update({'sps': round(sps, 3)})
                single.update({'XFe': round(XFe, 3)})
                single.update({'XMg': round(XMg, 3)})
                single.update({'XMn': round(XMn, 3)})
                single.update({'XCa': round(XCa, 3)})
                single.update({'Si_T': round(Si_T, 3)})
                single.update({'Al_T': round(Al_T, 3)})
                single.update({'Sum_T': round(Sum_T, 3)})
                single.update({'Si_Y': round(Si_Y, 3)})
                single.update({'Al_Y': round(Al_Y, 3)})
                single.update({'Ti_Y': round(Ti_Y, 3)})
                single.update({'Cr_Y': round(Cr_Y, 3)})
                single.update({'Mg_Y': round(Mg_Y, 3)})
                single.update({'Fe2_Y': round(Fe2_Y, 3)})
                single.update({'Mn_Y': round(Mn_Y, 3)})
                single.update({'Sum_Y': round(Sum_Y, 3)})
                if 'Y' in single:
                    single.update({'Y_X': round(Y_X, 3)})
                single.update({'Mg_X': round(Mg_X, 3)})
                single.update({'Fe2_X': round(Fe2_X, 3)})
                single.update({'Mn_X': round(Mn_X, 3)})
                single.update({'Ca_X': round(Ca_X, 3)})
                single.update({'Na_X': round(Na_X, 3)})
                single.update({'Sum_X': round(Sum_X, 3)})

                #print("every mineral analysis: ", single, "")
                # P_grt(kbar@550°C)-doi.org/10.3390/min9090540
                TempK = 923  # 650 Celsius
                R = scipy.constants.R
                Grt_a = 0.337*(XFe**2)-24.976*(XMg**2)+9.67*(XCa**2)-5.07*(XMn**2)+1.4335*XFe*XMg\
                    -20.014*XFe*XCa-4.6665*XFe*XMn-16.1735*XMg*XCa-16.173*XMg*XMn-5.4735*XCa*XMn
                #print("Grt_a = ", Grt_a)
                Grt_b = 0.04*(XFe**2)+0.102*(XMg**2)-0.135*(XCa**2)-5.19*(XMn**2)-0.1515*XFe*XMg\
                    +0.19*XFe*XCa+0.1165*XFe*XMn+0.3315*XMg*XCa+0.137*XMg*XMn+0.0035*XCa*XMn
                #print("Grt_b = ", Grt_b)
                # NOTE: verified against pattern of Grt_a/Grt_b — all four squared terms
                # (XFe², XMg², XCa², XMn²) must be present. Original had XCa² twice;
                # the second occurrence (-19932.0) should be XMg².
                Grt_c = -1304.0*(XFe**2)-19932.0*(XMg**2)+71786*(XCa**2)+1002.0*(XMn**2)\
                    +8082.5*XFe*XMg+42472*XFe*XCa+9122*XFe*XMn+20191.5*XMg*XCa+42769.5*XMg*XMn+28282*XCa*XMn
                #print("Grt_c = ", Grt_c)
                if XCa > 0 and XFe >0 :
                    P_grt = (-8904.5+24.542*TempK+0.45*R*TempK*math.log(XCa/XFe)+0.15*TempK*Grt_a+0.15*Grt_c)/(1-0.15*Grt_b)/1000   ## Minerals 2019, 9(9), 540; https://doi.org/10.3390/min9090540
                else:
                    P_grt = 0
                single.update({'P_grt(kbar@550°C)-doi.org/10.3390/min9090540': round(P_grt, 3)})
                single.update({'Grt_a': round(Grt_a,5)})
                single.update({'Grt_b': round(Grt_b, 5)})
                single.update({'Grt_c': round(Grt_c, 5)})

        elif mine == 'amph':
            for single in value:
                si = single.get('Si', 0)
                al = single.get('Al', 0)
                aliv = max(0, 8 - si)
                single['aliv'] = aliv
                single['alvi'] = round(al - aliv, 3)
                estimate_fe3(mine, single)

        elif mine in ('px', 'cpx', 'opx'):
            for single in value:
                # Use .get() with default 0 for robustness against missing cations
                si = single.get('Si', 0)
                al = single.get('Al', 0)
                na = single.get('Na', 0)
                k = single.get('K', 0)
                ti = single.get('Ti', 0)
                cr = single.get('Cr', 0)
                ca = single.get('Ca', 0)
                mg = single.get('Mg', 0)
                mn = single.get('Mn', 0)
                fe2 = single.get('Fe2', 0)
                ni = single.get('Ni', 0)

                # --- Site allocation: Al.IV and Al.VI ---
                aliv = max(0, 2 - si)
                single['aliv'] = round(aliv, 3)
                alvi = al - aliv
                single['alvi'] = round(alvi, 3)

                # --- Fe3+ estimation (Droop) ---
                estimate_fe3(mine, single)
                fe3 = single.get('Fe3', 0)

                # --- Pyroxene end-members (GISELLA approach) ---
                # Jd (jadeite) and Acm (aegirine)
                na_k = na + k
                jd = min(alvi, na_k)
                acm = max(0, na_k - alvi)
                single['jd2'] = round(jd, 3)
                single['acm'] = round(acm, 3)

                # Ca-Fe-Tschermak: min((Fe3+ + Cr)/2, Acm)
                ca_fe_ts = min((fe3 + cr) / 2, acm)
                single['CaFeTs'] = round(ca_fe_ts, 3)

                # Ca-Ti-Tschermak
                single['CaTiTs'] = round(ti, 3)

                # Ca-Al-Tschermak
                ca_ts = (aliv + alvi - jd - 2 * ti) / 2
                single['CaTs'] = round(max(0, ca_ts), 3)

                # Remaining Ca after Tschermak components
                ca_remaining = ca - ca_fe_ts - ti - max(0, ca_ts)
                ca_remaining = max(0, ca_remaining)

                # Di (diopside) and He (hedenbergite): split remaining Ca by Mg/(Mg+Fe2) and Fe2/(Mg+Fe2)
                mg_fe2 = mg + fe2
                if mg_fe2 > 0:
                    di = ca_remaining * mg / mg_fe2
                    he = ca_remaining * fe2 / mg_fe2
                else:
                    di = 0
                    he = 0
                single['Di'] = round(di, 3)
                single['He'] = round(he, 3)

                # En (enstatite) and Fs (ferrosilite): subtract Di/He from Mg/Fe2
                en = (mg - di) / 2
                fs = (fe2 - he) / 2
                single['en'] = round(max(0, en), 3)
                single['fs'] = round(max(0, fs), 3)

                # Keep 'woll' for backward compatibility ( = Di + He )
                single['woll'] = round(di + he, 3)

        elif mine == 'bt':
            for single in value:
                estimate_fe3(mine, single)

                # Biotite barometer: Jiang et al 2008 - Acta Petrologica Sinica
                P_bt = 3.03 * single['Al'] - 6.53
                # Geochemical and Sr-Nd-Hf
                # isotopic compositions of granodiorite from the Wushan
                # copper deposit, Jiangxi Province and their implications
                # for petrogenesis
                single.update({'P_bt(kbar)-Jiang et al 2008-22-OX-Total Al': round(P_bt, 3)})

                if not (single['Ti'] > 0.06 and single['Ti'] < 0.6):
                    single['T_henry2005'] = 'OutOf_Ti_Range'
                    continue

                b = 4.6482E-09
                a = -2.3594
                c = -1.7283
                lnTi = math.log(single['Ti'])
                mg_fe = single['Mg'] + single['Fe2']
                if mg_fe <= 0:
                    single['T_henry2005'] = 'OutOf_XMg_Range'
                    continue
                xmg = single['Mg'] / mg_fe

                quinto = (lnTi - a - c * (xmg ** 3)) / b
                if quinto <= 0:
                    single['T_henry2005'] = 'OutOf_XMg_Range'
                    continue

                T_henry2005 = quinto ** 0.333
                if 400 < T_henry2005 < 800:
                    single['T_henry2005'] = round(T_henry2005, 3)
                else:
                    single['T_henry2005'] = 'OutOf_T_Range'

    return dict_of_list  ##LISTE_DI_LISTE_DI_MINERALI_CON_specific_sites
