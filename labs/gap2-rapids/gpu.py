import cudf

df = cudf.DataFrame({
    "amount":[100,200,300,400],
    "country":["US","US","UK","UK"]
})

print(df.groupby("country").sum())
