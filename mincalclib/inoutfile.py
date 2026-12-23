'''
Created on Mar 28, 2019

@author: miki
'''
# import START

# from openpyxl.writer.excel import ExcelWriter


import os
import os.path
from collections import OrderedDict

import openpyxl
import pandas as pd
from openpyxl import load_workbook

from mincalclib import mineral_constants

row_oxides = 0
col_oxides = 0


# workbook = xlsxwriter.Workbook()

def check_filein_if_xlsx(filein):
    """Ensure the input file is .xlsx, converting from other formats if needed."""
    fin = filein
    filename1, file_extension1 = os.path.splitext(fin)
    file_extension1 = file_extension1.lower()

    if file_extension1 == ".xlsx":
        return fin

    elif file_extension1 == ".xls":
        print(f"Converting old Excel file: {fin}")
        df = pd.read_excel(fin, header=None)
        new_fin = filename1 + "_new.xlsx"
        df.to_excel(new_fin, index=False, header=False)
        return new_fin

    elif file_extension1 in (".txt", ".tab"):
        print(f"Converting tab-delimited file: {fin}")
        read_file = pd.read_csv(fin, sep='\t')
        new_fin = filename1 + "_new.xlsx"
        read_file.to_excel(new_fin, index=False, header=True)
        return new_fin

    elif file_extension1 == ".csv":
        print(f"Converting CSV file: {fin}")
        read_file = pd.read_csv(fin)
        new_fin = filename1 + "_new.xlsx"
        read_file.to_excel(new_fin, index=False, header=True)
        return new_fin

    else:
        raise ValueError(
            f"Unsupported file extension: '{file_extension1}'. "
            f"Supported: .xlsx, .xls, .csv, .txt, .tab"
        )

# questo modulo legge il file XLSX di input dove si trova SAMPLE, MINERAL e UN CERTO NUMERO DI OSSIDI (WT%)
# RESTITUISCE data_input_Ox_dict_list <= un dict con 'Sample', XXX; 'minerl',grt; SiO2, 12.34; etc

def readFILE_E_ESTRAI_DATI_MA_CONTROLLA_MINLABEL_SET_OX(file_Input_XLSX):
    """Read an xlsx file with Sample, Mineral, and oxide wt% columns.
    Returns a list of OrderedDicts, one per analysis row."""
    list_data_input_Ox_dict = []
    fin = check_filein_if_xlsx(file_Input_XLSX)

    wb = openpyxl.load_workbook(fin)
    active_sheet = wb.active

    # Read and normalize headers
    headers = []
    for colo in range(active_sheet.max_column):
        h = str(active_sheet.cell(1, colo + 1).value).strip()
        # Normalize Sample/Mineral column names case-insensitively
        if h.lower() == 'sample':
            h = 'Sample'
        elif h.lower() == 'mineral':
            h = 'mineral'
        headers.append(h)

    # Validate that Sample and mineral columns exist
    if 'Sample' not in headers or 'mineral' not in headers:
        raise ValueError(
            f"Input file must have 'Sample' and 'mineral' columns. Found: {headers}"
        )

    # Read data rows
    for rows in range(1, active_sheet.max_row):
        values = []
        for cols in range(active_sheet.max_column):
            values.append(active_sheet.cell(rows + 1, cols + 1).value)

        # Skip fully-empty rows
        if all(v is None for v in values):
            continue

        data_dict = OrderedDict(zip(headers, values))
        data_dict = changeMineralLabels(data_dict)
        list_data_input_Ox_dict.append(data_dict)

    wb.close()
    return list_data_input_Ox_dict


def changeMineralLabels(cats_dict):
    """Normalize mineral label to canonical form using dict_mineral_labels.
    Lookup is case-insensitive."""
    label = cats_dict.get('mineral')
    if label is None:
        return cats_dict

    labels = mineral_constants.dict_mineral_labels
    # Exact match first
    if label in labels:
        cats_dict['mineral'] = labels[label]
        return cats_dict

    # Case-insensitive match
    label_lower = str(label).lower()
    for k, v in labels.items():
        if k.lower() == label_lower:
            cats_dict['mineral'] = v
            return cats_dict

    # Unknown label — keep as-is, formula.py will raise a clear error
    return cats_dict


def removeEXT(file_name_path):
    filename = os.path.splitext(file_name_path)[0]
    return filename


def write_out_base_data(recalc_data_oxides_cats_OX__list, inputfile_path):
    """Write recalculated data to a new Excel file (transposed: keys as rows)."""
    file_output = removeEXT(inputfile_path) + '_RECALC.xlsx'

    wbook = openpyxl.Workbook()
    # Remove default sheet
    wbook.remove(wbook.active)
    wsheet = wbook.create_sheet("data")

    if not recalc_data_oxides_cats_OX__list:
        wbook.save(file_output)
        wbook.close()
        return file_output

    # Write keys as row headers (column A)
    row = 1
    for k in recalc_data_oxides_cats_OX__list[0]:
        wsheet.cell(row, 1).value = k
        row += 1

    # Write each analysis as a column
    col = 2
    for mineral in recalc_data_oxides_cats_OX__list:
        r = 1
        for k, v in mineral.items():
            wsheet.cell(r, col).value = v
            r += 1
        col += 1

    wbook.save(file_output)
    wbook.close()
    transpose_excel(file_output)
    return file_output


def transpose_excel(fileOUT):
    """Add 'TAB' (original) and 'APPEND' (transposed) sheets to the output file."""
    df = pd.read_excel(fileOUT, sheet_name="data", engine='openpyxl', header=None)
    # First column contains the keys; use it as index
    df = df.set_index(0)

    with pd.ExcelWriter(fileOUT, engine='openpyxl', mode='a', if_sheet_exists='replace') as writer:
        df.to_excel(writer, sheet_name='TAB')
        df.transpose().to_excel(writer, sheet_name='APPEND')


def write_out_data_by_mineral_with_specific_sites2(recalc_data_oxides_cats_OX_by_mineral_list, fileOUT):
    """Add one worksheet per mineral group to the output file."""
    wb2 = load_workbook(fileOUT)

    for mineral_name, analyses in recalc_data_oxides_cats_OX_by_mineral_list.items():
        if mineral_name in wb2.sheetnames:
            del wb2[mineral_name]
        sheet = wb2.create_sheet(mineral_name)

        if not analyses:
            continue

        # Write keys as row headers (column A)
        row = 1
        for k in analyses[0]:
            sheet.cell(row=row, column=1).value = k
            row += 1

        # Write each analysis as a column
        col = 2
        for mineral in analyses:
            r = 1
            for k, v in mineral.items():
                sheet.cell(row=r, column=col).value = v
                r += 1
            col += 1

    wb2.save(fileOUT)
    wb2.close()


def writeAX_formatted_input(recalc_data_oxides_cats_OX_by_mineral_list, fileOUT):
    """TODO: export in AX format. Not yet implemented."""
    return
