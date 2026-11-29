import pandas as pd

from validation.data_quality import validate_dataframe


data = {

"id":[1,2,2],

"name":["A","B","B"]

}


df = pd.DataFrame(data)


result = validate_dataframe(df)


print(result)