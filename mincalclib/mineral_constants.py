# http://www.lenntech.com/calculators/molecular/molecular-weight-calculator.htm
#

# AGGIORNAMENTO 31 Jan 2023


#phonebook = {'Andrew Parson':8806336, \
#'Emily Everett':6784346, 'Peter Power':7658344, \
#'Lewis Lame':1122345}

# Molecular weights computed from dict_mass below (IUPAC atomic weights)
_dict_mass_O = 15.9994

dict_molecular_weights = {
    'SiO2': 28.0855 + 2 * _dict_mass_O,          # 60.0843
    'Al2O3': 2 * 26.981539 + 3 * _dict_mass_O,   # 101.9613
    'FeO': 55.847 + _dict_mass_O,                # 71.8464
    'Na2O': 2 * 22.989768 + _dict_mass_O,        # 61.9795
    'MgO': 24.3050 + _dict_mass_O,               # 40.3044
    'Fe2O3': 2 * 55.847 + 3 * _dict_mass_O,      # 159.6922
    'K2O': 2 * 39.0983 + _dict_mass_O,           # 94.196
    'TiO2': 47.88 + 2 * _dict_mass_O,            # 79.8788
    'MnO': 54.93805 + _dict_mass_O,              # 70.93745
    'Mn2O3': 2 * 54.93805 + 3 * _dict_mass_O,    # 157.8743
    'CaO': 40.078 + _dict_mass_O,                # 56.0774
    'Cr2O3': 2 * 51.9961 + 3 * _dict_mass_O,     # 151.9914
    'ZnO': 65.39 + _dict_mass_O,                 # 81.3894
    'P2O5': 2 * 30.973762 + 5 * _dict_mass_O,    # 141.9451
    'SrO': 87.62 + _dict_mass_O,                 # 103.6194
    'NiO': 58.6934 + _dict_mass_O,               # 74.6928
    'B2O3': 2 * 10.811 + 3 * _dict_mass_O,       # 69.6202
    'V2O3': 2 * 50.9415 + 3 * _dict_mass_O,      # 149.8812
    'Y2O3': 2 * 88.90585 + 3 * _dict_mass_O,     # 225.8099
    'BaO': 137.327 + _dict_mass_O,               # 153.3264
    'Cl': 35.4527,
    'F': 18.9984032,
    # Rare-earth and actinide oxides (previously missing)
    'Th2O3': 2 * 232.0381 + 3 * _dict_mass_O,    # 512.0744
    'PbO': 207.2 + _dict_mass_O,                 # 223.1994
    'UO2': 238.0289 + 2 * _dict_mass_O,          # 270.0277
    'La2O3': 2 * 138.9055 + 3 * _dict_mass_O,    # 325.8092
    'Ce2O3': 2 * 140.115 + 3 * _dict_mass_O,     # 328.2282
    'Pr2O3': 2 * 140.90765 + 3 * _dict_mass_O,   # 329.8135
    'As2O5': 2 * 74.92159 + 5 * _dict_mass_O,    # 229.8402
    'Dy2O5': 2 * 162.50 + 5 * _dict_mass_O,      # 404.997
    'Gd2O3': 2 * 157.25 + 3 * _dict_mass_O,      # 362.4982
}


# Number of oxygen atoms per formula unit
dict_oxydes_by_formula = {
    'SiO2': 2.0, 'Al2O3': 3.0, 'FeO': 1.0, 'Na2O': 1.0, 'MgO': 1.0,
    'Fe2O3': 3.0, 'K2O': 1.0, 'TiO2': 2.0, 'MnO': 1.0, 'Mn2O3': 3.0,
    'CaO': 1.0, 'Cr2O3': 3.0, 'ZnO': 1.0, 'P2O5': 5.0, 'SrO': 1.0,
    'NiO': 1.0, 'B2O3': 3.0, 'V2O3': 3.0, 'Y2O3': 3.0, 'BaO': 1.0,
    'Cl': 1.0, 'F': 1.0,
    'Th2O3': 3.0, 'PbO': 1.0, 'UO2': 2.0, 'La2O3': 3.0, 'Ce2O3': 3.0,
    'Pr2O3': 3.0, 'As2O5': 5.0, 'Dy2O5': 5.0, 'Gd2O3': 3.0,
}


# Cations per oxygen atom (exact fractions, not rounded decimals)
_2_3 = 2.0 / 3.0
_1_2 = 1.0 / 2.0
_2_5 = 2.0 / 5.0

dict_cations_by_formula = {
    'SiO2': _1_2, 'Al2O3': _2_3, 'FeO': 1.0, 'Na2O': 2.0, 'MgO': 1.0,
    'Fe2O3': _2_3, 'K2O': 2.0, 'TiO2': _1_2, 'MnO': 1.0, 'Mn2O3': _2_3,
    'CaO': 1.0, 'Cr2O3': _2_3, 'ZnO': 1.0, 'P2O5': _2_5, 'SrO': 1.0,
    'NiO': 1.0, 'B2O3': _2_3, 'V2O3': _2_3, 'Y2O3': _2_3, 'BaO': 1.0,
    'Cl': 1.0, 'F': 1.0,
    'Th2O3': _2_3, 'PbO': 1.0, 'UO2': _1_2, 'La2O3': _2_3, 'Ce2O3': _2_3,
    'Pr2O3': _2_3, 'As2O5': _2_5, 'Dy2O5': _2_5, 'Gd2O3': _2_3,
}

#!/usr/bin/env python
#
#  chemweight.py
#
#import re
dict_mass = {
  "H":	1.00794,
  "He":	4.002602,
  "Li":	6.941,
  "Be":	9.012182,
  "B":	10.811,
  "C":	12.011,
  "N":	14.00674,
  "O":	15.9994,
  "F":	18.9984032,
  "Ne":	20.1797,
  "Na":	22.989768,
  "Mg":	24.3050,
  "Al":	26.981539,
  "Si":	28.0855,
  "P":	30.973762,
  "S":	32.066,
  "Cl":	35.4527,
  "Ar":	39.948,
  "K":	39.0983,
  "Ca":	40.078,
  "Sc":	44.955910,
  "Ti":	47.88,
  "V":	50.9415,
  "Cr":	51.9961,
  "Mn":	54.93805,
  "Fe":	55.847,
  "Co":	58.93320,
  "Ni":	58.6934,
  "Cu":	63.546,
  "Zn":	65.39,
  "Ga":	69.723,
  "Ge":	72.61,
  "As":	74.92159,
  "Se":	78.96,
  "Br":	79.904,
  "Kr":	83.80,
  "Rb":	85.4678,
  "Sr":	87.62,
  "Y":	88.90585,
  "Zr":	91.224,
  "Nb":	92.90638,
  "Mo":	95.94,
  "Tc":	98,
  "Ru":	101.07,
  "Rh":	102.90550,
  "Pd":	106.42,
  "Ag":	107.8682,
  "Cd":	112.411,
  "In":	114.82,
  "Sn":	118.710,
  "Sb":	121.757,
  "Te":	127.60,
  "I":	126.90447,
  "Xe":	131.29,
  "Cs":	132.90543,
  "Ba":	137.327,
  "La":	138.9055,
  "Ce":	140.115,
  "Pr":	140.90765,
  "Nd":	144.24,
  "Pm":	145,
  "Sm":	150.36,
  "Eu":	151.965,
  "Gd":	157.25,
  "Tb":	158.92534,
  "Dy":	162.50,
  "Ho":	164.93032,
  "Er":	167.26,
  "Tm":	168.93421,
  "Yb":	173.04,
  "Lu":	174.967,
  "Hf":	178.49,
  "Ta":	180.9479,
  "W":	183.85,
  "Re":	186.207,
  "Os":	190.2,
  "Ir":	192.22,
  "Pt":	195.08,
  "Au":	196.96654,
  "Hg":	200.59,
  "Tl":	204.3833,
  "Pb":	207.2,
  "Bi":	208.98037,
  "Po":	209,
  "At":	210,
  "Rn":	222,
  "Fr":	223,
  "Ra":	226.0254,
  "Ac":	227,
  "Th":	232.0381,
  "Pa":	213.0359,
  "U":	238.0289,
  "Np":	237.0482,
  "Pu":	244,
  "Am":	243,
  "Cm":	247,
  "Bk":	247,
  "Cf":	251,
  "Es":	252,
  "Fm":	257,
  "Md":	258,
  "No":	259,
  "Lr":	260,
  "Rf":	261,
  "Db":	262,
  "Sg":	263,
  "Bh":	262,
  "Hs":	265,
  "Mt":	266,
}

dict_mineral_oxigens = {
#amphibole
    "amph": 23,
    "amph23":23,
    "amph23.5":23.5,
##analcime
    "analcime":6,
#garnet 2
    "grt": 12,
#pyroxene 3
    "px" : 6,
#pyroxene 3
    "cpx" : 6,
#pyroxene 3
    "opx" : 6,
#allumosilicates 4
    "als" : 20,
#biotite 5
    "bt": 22,
    #"bt22": 22,
    #"bt11": 11,
#white mica 18
    "wm": 11,
    "wm11": 11,
    "wm22": 22,
#chlorite 6
    "chl": 28,
#cordierite 7
    "crd" : 18,
#chloritoid 8
    "ctd" : 12,
#calcite/carb/dol 9
    "cc":14,
#clinohumite 10
    "chum":18,
#corindone 11
    "cor": 3,
#epidote 12
    "ep":25,  
#feldspar&plagioclase 13
    "fsp":8,
#ilmenite 14
    "ilm":3,   
# rutile 15
    "rt": 2, 
#SPINEL 16
    "sp": 4,   
#PUMPELLYITE 17
    "pump" : 14,
#op
    "op" : 14,
#olivine 19
    "ol" : 4,
#titanite 20 
    "ttn": 5,
#melilite 21
    "mel": 14, 
#zircon 22
    "zrc": 16,
#turmaline
    "tur": 31,
#leucite
    "leuc":6,
#nepheline
    "neph":32,
#perovskite
    "perov":3,
#sapphirine
    "sapph":20,
#staurolite
    "st": 26,
#stilpnomelane
    "stp": 11,
#talc
    "talc": 12,
#prehnite
    "pre": 22,
#sodalite
    "sod": 12,
#cancrinite
    "can": 12,
#scapolite
    "sca": 24,
#zeolite
    "zeo": 12,
#clay
    "clay": 10,
#topaz
    "top": 6,
#beryl
    "ber": 18,
#apatite
    "ap": 12,
#wollastonite
    "wol": 3,
#serpentine
    "serp": 7,
#UNKNOWN 
    "xx" : 10,

}

dict_mineral_labels = {
#amphibole
    'am' : 'amph', "AMP": 'amph',"amp": 'amph',
    "Amp" : 'amph', "a" : 'amph', "amph": 'amph',
    "amphibole": 'amph',
    "gln": 'amph',
    "act": 'amph',
    "Oam" : 'amph',
    "OAm" : 'amph',
    "Gln" : 'amph',
    "g" : 'amph',
    "gl" : 'amph',
    "AM" : 'amph',
    "gedrite" : 'amph',
    "ged" : 'amph',
    
#amph=['AMP' , 'Amp' , 'amp' , 'am' , 'a' , 'amph' , 'Amph' , 'Oam' , 'OAm','gln','g','glau', 'amphibole','act']

#analcime
    "AC":'analcime',

#garnet
    "grt": 'grt',
    "GT": 'grt',
    "gr":'grt',
    "g":'grt',
    'gt':'grt',
    'GRT':'grt',
#garnet=['grt','Gt','gt','g','gr','GRT']

#pyroxene
    "px" : 'cpx',
    "PX" : 'cpx',
    "Px" : 'cpx',
    "cpx" : 'cpx',
    "CPX" : 'cpx',
    "CPx" : 'cpx',
    "pyroxene" : 'cpx',
    "jd" : 'cpx',
    "JD" : 'cpx',
    "omp" : 'cpx',
    "om" : 'cpx',
    "omph" : 'cpx',
    "acm" : 'cpx',
    "aeg" : 'cpx',
    "agt" : 'cpx',
    "augite" : 'cpx',
    "acmite" : 'cpx',
    'OPX' : 'opx' ,
    'opx' : 'opx',
    'Opx' : 'opx' ,
    'OPx' : 'opx',
#px=['px' , 'PX' , 'Px','CPX' , 'Cpx' , 'CPx', 'cpx', 'Jd' , 'jd' , 'JD' , 'OPX' ,'opx' ,'Opx' , 'OPx']

#allumosilicates
    "ky" : 'als',
    "and" : 'als',
    "sill" : 'als',
    "sil" : 'als',
    "als" : 'als',
    "al2sio5": 'als',
    "And": 'als',
    "Sil" : 'als',
    "Sill": 'als',
    "AS" : 'als',
    "as" : 'als',
    
#al2sio5=['al2sio5', 'ky', 'sill', 'and','And','AND','Sill' , 'Sil','Ky' , 'k','als']

#biotite
    "bt": 'bt',
    "bt11": 'bt',
    "bio": 'bt',
    "bi" : 'bt',
    "BT" : 'bt',
    "b" : 'bt',
    "BI" : 'bt',
#bio=['BI', 'BT', 'Bt','Bio','b','bt']


#white mica
    "WM" : 'wm',
    "Wm" : 'wm',
    "mica": 'wm',
    "phn" : 'wm',
    "phen": 'wm',
    "pg" : 'wm',
    
#mica=['WM','Wm', 'wm', 'w','mica'] 

#chlorite
    "chl": 'chl',
    "ch": 'chl',
    "CHL": 'chl',
    "chlorite":'chl',
    "CH": 'chl',
    "Chl" : 'chl',
#chl=['chl', 'CHL','CH', 'Chl', 'chlorite']

#cordierite
    "cd" : 'crd',
    "crd" : 'crd',
    "CD" : 'crd',

#chloritoid
    "ctd" : 'ctd',
    "cld" : 'ctd',
    "ct" : 'ctd',
    "Ctd" : 'ctd',
    "Cld" : 'ctd',
    "CI" : 'ctd',

#ctd= ['Ctd', 'Cld', 'ctd', 'cld']

#staurolite
    "st": 'st',
    "St": 'st',
    "staurolite": 'st',
    "Stau" : 'st',
    "stau" : 'st',
    "ST" : 'st',
    
#stau=['St', 'st', 'staurolite', 'Stau','stau']

#calcite/carb/dol
    "cc":'cc',
    "cal":'cc',
    "calcite":'cc',
    "CC" : 'cc',
    "DOL": 'cc',
    "Dol": 'cc',
    "dol" : 'cc',
    "Ank" : 'cc',
    "ank": 'cc',
    "CB": 'cc',

#cc=['CC', 'DOL','Do', 'dol' , 'd' , 'Cc' , 'cal' , 'Cal' , 'Ank' ,'ank']

#clinohumite
    "chum":'chum',

#corindone
    "cor": 'cor',
    "co":'cor',

#epidote
    "ep":'ep',
    "zo":'ep',
    "czo":'ep',
    "fe-ep":'ep',
    "epidote":'ep',
    "e" : 'ep',
    "Zo" : 'ep',
    "aln":'aln',
    "all":'aln',
    "allanite" : 'aln',
    "Aln" : 'aln',
    "EP" : 'ep',
    
#ep=['aln' , 'all' , 'allanite' , 'Aln','epidote','ep','e', 'cz' , 'czo']

#feldspar&plagioclase
    "ab":'fsp',
    "Ab" : 'fsp',
    "an":'fsp',
    "An" : 'fsp',
    "pl":'fsp',
    "Pl" : 'fsp',
    "fd":'fsp',
    "Fds" : 'fsp',
    "fds":'fsp',
    "feld":'fsp',
    "kfs":'fsp',
    "feldspar":'fsp',
    "albite":'fsp',
    "plagioclase":'fsp',
    "fp" : 'fsp',
    "FP": 'fsp',
    
#fds=['Fd', 'Kfs', 'Ab', 'An','ab','an','kfs','pl', 'Pl']

#ilmenite
    "il":'ilm',
    "ilm":'ilm',
    "IL":'ilm',
#leucite
    "LC": 'leuc',

#nepheline
    "NE": 'neph',
#perovskite
    "PV": 'perov',
#rutile
    "Rt": 'rt',
    "rt": 'rt',
    "Ru": 'rt',
    "rutile": 'rt',
#sapphirine
    "SA":'sa',
    "sa":'sa',
    "Sa":'sa',

#SPINEL
    "sp": 'sp',
    "spinel":'sp',
    "Sp":'sp',
    "spl":'sp',
    "SP":'sp',

#opaque
    "op": 'op',
    "opq":'op',
    "opaque": 'op',    

#monazite
    'mnz':'mnz',
    'MNZ': 'mnz',
    'Mnz': 'mnz',
    'monazite': 'mnz',

#zircon

    'Zrc' : 'zrc', 
    'zrc': 'zrc',
    'zrn':'zrc',
    'zr': 'zrc',
    'zircon': 'zrc',
    'ZC':'zrc',
    "zc" : 'zrc',
    

##PUMPELLYITE
    "pmp" : 'pump',
    "pump": 'pump',

## titanite/sphene
    "SE" : 'ttn',
    "ttn": 'ttn',
    "titanite": 'ttn',
    
#olivine
    "ol" : 'ol',
    "OL" : 'ol',
    "fo": 'ol',
    "fa": 'ol',
    
#melilite
    "ME": 'mel',
    "me": 'mel',

##tourmaline
    "tourmaline":'tur',
    "tur":'tur',
    "turm":'tur',
    "tormalina":'tur',
    "torm" : 'tur',
#stilpnomelane
    "stp": 'stp',
    "STP": 'stp',
    "stilpnomelane": 'stp',

#talc
    "talc": 'talc',
    "Talc": 'talc',
    "TALC": 'talc',

#prehnite
    "pre": 'pre',
    "prehnite": 'pre',
    "Pre": 'pre',

#sodalite
    "sod": 'sod',
    "sodalite": 'sod',
    "Sod": 'sod',

#cancrinite
    "can": 'can',
    "cancrinite": 'can',
    "Can": 'can',

#scapolite
    "sca": 'sca',
    "scapolite": 'sca',
    "Sca": 'sca',

#zeolite
    "zeo": 'zeo',
    "zeolite": 'zeo',
    "Zeo": 'zeo',

#clay
    "clay": 'clay',
    "Clay": 'clay',
    "CLAY": 'clay',

#topaz
    "top": 'top',
    "topaz": 'top',
    "Top": 'top',

#beryl
    "ber": 'ber',
    "beryl": 'ber',
    "Ber": 'ber',

#apatite
    "ap": 'ap',
    "apatite": 'ap',
    "Ap": 'ap',

#wollastonite
    "wol": 'wol',
    "wollastonite": 'wol',
    "Wol": 'wol',

#serpentine
    "serp": 'serp',
    "serpentine": 'serp',
    "Serp": 'serp',

#unknown
    "xx" : 'xx',
    "XX" : 'xx',

}


#garnet=['grt','Gt','gt','g','gr','GRT']
#px=['px' , 'PX' , 'Px','CPX' , 'Cpx' , 'CPx', 'cpx', 'Jd' , 'jd' , 'JD' , 'OPX' ,'opx' ,'Opx' , 'OPx']
#ep=['aln' , 'all' , 'allanite' , 'Aln','epidote','ep','e', 'cz' , 'czo']
#amph=['AMP' , 'Amp' , 'amp' , 'am' , 'a' , 'amph' , 'Amph' , 'Oam' , 'OAm','gln','g','glau', 'amphibole','act']

#bio=['BI', 'BT', 'Bt','Bio','b','bt']
#mica=['WM','Wm', 'wm', 'w','mica']  

#al2sio5=['al2sio5', 'ky', 'sill', 'and','And','AND','Sill' , 'Sil','Ky' , 'k','als']
#stau=['St', 'st', 'staurolite', 'Stau','stau']
# chl=['chl', 'CHL','CH', 'Chl', 'chlorite']
# ctd= ['Ctd', 'Cld', 'ctd', 'cld']
#fds=['Fd', 'Kfs', 'Ab', 'An','ab','an','kfs','pl', 'Pl']

# mnz=['mnz','MNZ','Mnz','monazite']
# zrc=['Zrc', 'zrc','zrn','zr','zircon']
#cc=['CC', 'DOL','Do', 'dol' , 'd' , 'Cc' , 'cal' , 'Cal' , 'Ank' ,'ank']
#opaque=['op', 'opaq','ossido']
#spinel=['spinel','sp','Sp']
#ilm=['ilm','ilmenite']
#rt=['Rt','rt','ru','rutile']



dict_cation_labels={'FeO': 'Fe2',
               'Fe2O3':'Fe3',
               'MgO':'Mg',
               'SiO2':'Si',
               'Al2O3':'Al', 
               'TiO2':'Ti',
               'Na2O':'Na',
               'CaO':'Ca',
               'K2O': 'K',
               'MnO': 'Mn',
               'Th2O3':'Th',
                    'PbO':'Pb',
                    'UO2':'U',
                    'Cr2O3':'Cr',
                    'ZnO':'Zn',
                    'NiO':'Ni',
                    'P2O5':'P',
                    'La2O3':'La',
                    'Y2O3':'Y',
                    'Ce2O3':'Ce',
                    'Pr2O3':'Pr',
                    'As2O5':'As',
                    'Dy2O5':'Dy',
                    'Gd2O3':'Gd',
                    'BaO':'Ba',
                    'Cl':'Cl1',
                    'F' : 'FF',
                    }


list_cations_order = ['Si', 'Ti', 'Al', 'AlVI', 'AlIV', 'Fe3', 'Fe2', 'Mn', 'Mg', 'Ca', 'Na', 'K',
                'Th','Pb','U','Cr','Zn','Ni','P','La','Y','Ce','Pr','As', 'Dy','Gd','Ba','Cl1','FF', 'SUMcat']



list_oxides_order = ['Sample', 'mineral', 'SiO2', 'TiO2', 'Al2O3', 'Fe2O3', 'FeO', 'MnO', 'MgO', 'CaO', 'Na2O', 'K2O',
                'Th2O3','PbO','UO2','Cr2O3','ZnO','NiO','P2O5','La2O3','Y2O3','Ce2O3','Pr2O3','As2O5', 'Dy2O5','Gd2O3','BaO','Cl','OxSum','FF', 'OX']


# Ideal total cation count (T) for Fe3+ estimation via Droop (1987) equation:
#   Fe3 = 2 * X * (1 - T / SUMcat)
# where X = oxygens in formula (dict_mineral_oxigens), T = ideal cations.
# Only defined for minerals with site-distribution code in formula.py.
dict_ideal_cations = {
    'grt': 8,       # X3Y2Si3O12, 12 oxygens
    'px': 4,        # XYSi2O6, 6 oxygens
    'cpx': 4,       # XYSi2O6, 6 oxygens
    'opx': 4,       # XYSi2O6, 6 oxygens
    'amph': 16,     # A0-1B2C5T8O22(OH)2, 23 oxygens
    'bt': 11,       # K(Mg,Fe)3AlSi3O10(OH)2, 22 oxygens
}



