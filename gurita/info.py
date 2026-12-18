'''
Module      : describe 
Description : Display summary information about the columns in the current data frame 
Copyright   : (c) Bernie Pope, 16 Oct 2019 
License     : MIT 
Maintainer  : bjpope@unimelb.edu.au 
Portability : POSIX
'''

import argparse
import pandas as pd
from gurita.command_base import CommandBase
import gurita.utils as utils
import gurita.constants as const 

class Describe(CommandBase, name="describe"):
    description = "Show summary information about the input data set."
    category = "summary information"
    
    def __init__(self):
        super().__init__()
        self.optional.add_argument(
            '-c', '--col', metavar='COLUMN', nargs="*", type=str, required=False,
            help=f'Select only these columns')

    def run(self, df):
        options = self.options
        pd.set_option('display.max_columns', None)

        if options.col:
            utils.validate_columns_error(df, options.col)
            target_df = df[options.col]
        else:
            target_df = df

        stats = target_df.describe(include='all')

        missing_row = {
            col: int(target_df[col].isna().sum())
            for col in target_df.columns
        }
        dtype_row = {
            col: str(target_df[col].dtype)
            for col in target_df.columns
        }

        meta_df = pd.DataFrame([missing_row, dtype_row], index=['missing', 'dtype'])
        combined = pd.concat([meta_df, stats])
        combined = combined.reindex(columns=target_df.columns)

        print(combined)
        return df
    

class Pretty(CommandBase, name="pretty"):
    description = "Pretty print a fragment of the data set."
    category = "summary information"
    
    def __init__(self):
        super().__init__()
        self.optional.add_argument(
            '-c', '--col', metavar='COLUMN', nargs="*", type=str, required=False,
            help=f'Select only these columns')
        self.optional.add_argument(
            '--maxrows', metavar='NUM', type=int, required=False, default=const.DEFAULT_PRETTY_MAX_ROWS,
            help=f'Maximum number of rows to pretty print. Default: %(default)s.')
        self.optional.add_argument(
            '--maxcols', metavar='NUM', type=int, required=False, default=const.DEFAULT_PRETTY_MAX_COLS,
            help=f'Maximum number of columns to pretty print. Default: %(default)s.')


    def run(self, df):
        options = self.options
        selected_df = df
        if options.col:
            utils.validate_columns_error(df, options.col)
        print(selected_df.to_string(columns=options.col, header=True, max_rows=options.maxrows, max_cols=options.maxcols, show_dimensions=False, index=False))
        nrows, ncols = df.shape
        print(f"\n[{nrows} rows x {ncols} columns]")
        return df


#class Unique(CommandBase, name="unique"):
#    description = "Get the unique values from a column."
#    category = "transformation"
#    
#    def __init__(self):
#        super().__init__()
#        self.optional.add_argument(
#            '-c', '--col', metavar='COLUMN', type=str, required=True,
#            help=f'Select unique items from this column')
#        self.optional.add_argument(
#            '--sort', action='store_true',
#            default=False, required=False,
#            help=f'Sort the items in ascending order')
#
#
#    def run(self, df):
#        options = self.options
#        utils.check_df_has_columns(df, [options.col])
#        this_unique = df[options.col].unique()
#        new_column_name = '_'.join([options.col, 'unique'])
#        unique_df = pd.DataFrame({new_column_name: this_unique})
#        return unique_df 
