import yfinance as yf
from datetime import date
import pandas as pd
import pyarrow.parquet as pq
import pyarrow as pa
import os
import boto3


# CONFIGURAÇÕES

BUCKET_NAME = "techchallenge-fase2"
PREFIX = "raw/ibovespa"
TICKER = "^BVSP"
INGESTION_DATE = date.today().strftime("%Y-%m-%d")


# EXTRAÇÃO

df = yf.download(TICKER, interval="1d")
df.reset_index(inplace=True)

# Adiciona metadados
df["ticker"] = TICKER
df["ingestion_date"] = INGESTION_DATE

print("Dados da B3 extraídos com sucesso!")

# 
# SALVAR LOCAL EM PARQUET
# 
os.makedirs("data", exist_ok=True)
local_file = f"data/b3_{INGESTION_DATE}.parquet"

table = pa.Table.from_pandas(df)
pq.write_table(table, local_file)

print("Arquivo Parquet criado localmente com sucesso!")

# 
# UPLOAD PARA O S3
# 
s3 = boto3.client("s3")

# Padronizamos para ingestion_date (evita conflito com 'date')
s3_key = f"{PREFIX}/ingestion_date={INGESTION_DATE}/b3.parquet"

s3.upload_file(local_file, BUCKET_NAME, s3_key)
print(f"Arquivo enviado para o S3 com sucesso: s3://{BUCKET_NAME}/{s3_key}")
