# pyMinColab

pyMin, versione Colab 2023 — **aggiornato December 2025**

by Michele Zucali, Department of Earth Sciences - University of Milan - Italy

https://github.com/mzucali/pyMinColab

This is a basic code to re-calculate mineral structural formula for rock-forming minerals starting from SEM-EMPA data, Wt% of oxides (e.g., SiO2, Al2O3, MgO, etc.).

## Novità December 2025

- **54 minerali supportati** (aggiunti st, stp, talc, pre, sod, can, sca, zeo, clay, top, ber, ap, wol, serp)
- Bug fix in `formula.py`, `inoutfile.py`, `dataset.py`
- Stima Fe3+ (metodi Droop 1987 e Y-site per garnet)
- End-members pirosseno corretti (Di/He split)
- Notebook migliorato: validazione ambiente, error handling, anteprima risultati
- **Visualizzazione grafica**: diagrammi ternari (garnet Py-Alm-Gr, pirosseno En-Fs-Wo) e istogrammi distribuzione cationi

## HOW TO USE IT

1) Select the pyMinColab02.ipynb file
2) Select the Open in Colab banner
3) You will be re-directed to Google Colab (you need a google account) => works better in Chrome
4) There, follow the instructions

## INPUT FILE PREPARATION

1) **INPUT** file format is preferably XLSX but XLS, TAB, CSV, TXT are also accepted.

2) **MANDATORY** headers are **Sample**, **Mineral** and **oxides** names (e.g. SiO2, Al2O3, MgO, etc.). Case **INSENSITIVE**.

3) **REMOVE** any column with numerical data NOT oxides names (e.g., TOTAL), but you can leave any text comment

4) **SAMPLE** column is FREE and reports your sample labels

5) **MINERAL** column is **mandatory** and reports a label specific for the mineral phase (e.g., grt, als, ttn, amp, etc...). See [labelsMIN.xlsx](https://github.com/mzucali/pyMinColab/blob/main/testData/labelsMIN.xlsx) for the full list.

**Example input file:** [example_input_file.xlsx](https://github.com/mzucali/pyMinColab/blob/main/testData/example_input_file.xlsx)

## HOW TO RUN

1) Select **Run All** from Runtime menu
2) Select **Choose Files** from the button that appears
3) The computation starts; a folder **mydata** is created with your input file and the output file (`inputfilename_RECALC.xlsx`)
4) The notebook shows a preview of the results inline
5) You can download the output files from **mydata**

## Supported minerals

| Category | Labels |
|----------|--------|
| Garnet | grt |
| Pyroxene | cpx, opx, px |
| Amphibole | amph |
| Mica | bt, wm |
| Feldspar | fsp |
| Olivine | ol |
| Chlorite | chl |
| Epidote | ep |
| Cordierite | crd |
| Chloritoid | ctd |
| Staurolite | st |
| Stilpnomelane | stp |
| Talc | talc |
| Serpentine | serp |
| Prehnite | pre |
| Pumpellyite | pump |
| Titanite | ttn |
| Zircon | zrc |
| Rutile | rt |
| Ilmenite | ilm |
| Spinel | sp |
| Corundum | cor |
| Tourmaline | tur |
| Beryl | ber |
| Topaz | top |
| Apatite | ap |
| Wollastonite | wol |
| Carbonate | cc |
| Aluminosilicate | als |
| Melilite | mel |
| Nepheline | neph |
| Leucite | leuc |
| Analcime | analcime |
| Sodalite | sod |
| Cancrinite | can |
| Scapolite | sca |
| Zeolite | zeo |
| Clay | clay |

## Reference dataset

The `DHZ_3rd_2013_dataset.xlsx` in the project root contains 222 analyses extracted from Deer, Howie & Zussman, *An Introduction to the Rock-Forming Minerals*, 3rd edition (2013), validated against the PDF reference values.
