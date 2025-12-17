import json

lista = [
  {
    "Nombre": "Melgar",
    "País": "Perú",
    "nivelAtaque": 85,
    "nivelDefensa": 80
  },{
    "Nombre": "Dinamo Zagreb",
    "País": "Croacia",
    "nivelAtaque": 78,
    "nivelDefensa": 82
  }, {
    "Nombre": "AS Mónaco",
    "País": "Francia",
    "nivelAtaque": 75,
    "nivelDefensa": 90
  }
]

texto_json = json.dumps(lista, indent=2)
print(texto_json)