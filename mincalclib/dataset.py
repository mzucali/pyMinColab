# coding=utf-8
'''
Created on Mar 29, 2019

@author: miki
'''

from copy import deepcopy

from mincalclib import formula, inoutfile


class dataset(object):
    """Orchestrates the full pyMin calculation pipeline:
    read input file → recalculate formulas → site-specific corrections → write output.
    """

    def __init__(self, inputfile_path):
        self.inputfile_path = inputfile_path
        self._fileout = None
        self._recalc_list = None
        self._by_mineral = None

        list_input = inoutfile.readFILE_E_ESTRAI_DATI_MA_CONTROLLA_MINLABEL_SET_OX(inputfile_path)

        self._recalc_list = formula.formula_for_a_list_of_dict_oxides(list_input)

        new_list = deepcopy(self._recalc_list)
        self._by_mineral = formula.extract_check_calc_specific_sites(new_list)

        self._fileout = inoutfile.write_out_base_data(self._recalc_list, inputfile_path)
        inoutfile.write_out_data_by_mineral_with_specific_sites2(self._by_mineral, self._fileout)
        inoutfile.writeAX_formatted_input(self._by_mineral, self._fileout)

    def return_recalculated_data(self):
        return self._by_mineral

    def return_fileout(self):
        return self._fileout


if __name__ == '__main__':
    import sys
    if len(sys.argv) < 2:
        print("Usage: python -m mincalclib.dataset <input_file.xlsx>")
        sys.exit(1)
    dataset(sys.argv[1])
