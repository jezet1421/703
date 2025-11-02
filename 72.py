import pandas as pd

datos = {
    'producto': ['bimbo', 'alpura', 'suavitel', 'pachoncito'],
    'precio': [47, 27, 72, 103],
    'cantidad': [400, 350, 273, 321]
}

df = pd.DataFrame(datos)

print("DataFrame:")
print(df)

print("\nEstadísticos descriptivos:")
print(df.describe())
