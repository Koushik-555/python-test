import pandas as pd
file="Book2.xlsx"
user_col="name"
sheets=pd.read_excel(file,sheet_name=None)
records=[]
print(list(sheets.keys()))
for sheet_name, df in sheets.items():
    users=(df[user_col].dropna()
          .astype(str)
          .str.strip()
          .str.lower()
           .drop_duplicates()
    )
    
    for u in users:
        records.append((u,sheet_name))
all_df =pd.DataFrame(records,columns=["name","sheets"])
result=(all_df.groupby("name")
        .agg(count=("sheets","count"),
             sheets=("sheets",lambda x:",".join(sorted(set(x)))))
             .reset_index()
             .sort_values("count",ascending=False))
result
output_file= "final_users.xlsx"
result.to_excel(output_file,index="False")
print("file saved successfully")
