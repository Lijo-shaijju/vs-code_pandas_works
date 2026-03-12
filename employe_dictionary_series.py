import pandas as pd

epm_dic = {"a1":"shajeer","a2":"shafi","a3":"abin"}

series = pd.Series(epm_dic)

print(series["a1"])