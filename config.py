from default_args import *
import os
############################################
# region Data config
# RESULT_PATH = os.path.join(
#     "results",
#     model_path.split('/')[-1],  input_format+ 
#     '/'
# )
# swap_space : int  =  4   # GiB 

if model_path.startswith('/raid/'):
    model_name = model_path.split('/')[-1]
else:
    model_name = model_path.split('/')[-1]


RESULT_PATH = os.path.join(
    "results", 
    model_name +   
    '/'
)

DATA_PATH = "Graphs/"



############################################
# region ReOrder config
reverse_order = False
Full_QA=True


print(RESULT_PATH)