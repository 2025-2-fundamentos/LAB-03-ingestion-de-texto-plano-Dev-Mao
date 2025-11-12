"""
Escriba el codigo que ejecute la accion solicitada en cada pregunta.
"""

# pylint: disable=import-outside-toplevel


def pregunta_01():
  """Construya y retorne un dataframe de Pandas a partir del archivo
  'files/input/clusters_report.txt'. Los requierimientos son los siguientes:

  - El dataframe tiene la misma estructura que el archivo original.
  - Los nombres de las columnas deben ser en minusculas, reemplazando los
    espacios por guiones bajos.
  - Las palabras clave deben estar separadas por coma y con un solo
    espacio entre palabra y palabra.
  """
  import re
  import pandas as pd

  path = "files/input/clusters_report.txt"

  with open(path, encoding="utf-8") as f:
    lines = f.readlines()

  # find line with dashes (separator) to start reading records after it
  start = 0
  for i, ln in enumerate(lines):
    if set(ln.strip()) == {"-"}:
      start = i + 1
      break

  records = []
  current = None

  header_re = re.compile(r"^\s*(\d+)\s+(\d+)\s+([\d,]+)\s*%\s*(.*)$")

  for ln in lines[start:]:
    # if line starts a new record
    m = header_re.match(ln)
    if m:
      # finalize previous
      if current:
        records.append(current)
      cluster = int(m.group(1))
      cantidad = int(m.group(2))
      porcentaje = m.group(3).replace(",", ".")
      porcentaje = float(porcentaje)
      tail = m.group(4).rstrip("\n")
      current = {
        "cluster": cluster,
        "cantidad_de_palabras_clave": cantidad,
        "porcentaje_de_palabras_clave": porcentaje,
        "principales_palabras_clave": tail,
      }
      continue

    # continuation lines: accumulate into principales field if indented
    if current is not None:
      # strip leading/trailing whitespace
      stripped = ln.strip()
      if stripped:
        # append with a space separator
        current["principales_palabras_clave"] += " " + stripped

  # append last record
  if current:
    records.append(current)

  # clean up principales text for each record
  cleaned = []
  for rec in records:
    txt = rec["principales_palabras_clave"]
    # remove trailing dots and spaces
    txt = txt.strip()
    if txt.endswith("."):
      txt = txt[:-1]
    # replace multiple spaces with single
    txt = re.sub(r"\s+", " ", txt)
    # ensure commas are followed by single space and no space before comma
    txt = re.sub(r"\s*,\s*", ", ", txt)
    # remove any space before opening parenthesis if accidental (keep usual spacing)
    txt = re.sub(r"\s+\(", " (", txt)
    # some lines had broken words at line breaks; collapsing spaces fixed that
    rec["principales_palabras_clave"] = txt
    cleaned.append(rec)

  df = pd.DataFrame(cleaned)

  # rename columns to lowercase and underscores (they already conform except count)
  df = df[[
    "cluster",
    "cantidad_de_palabras_clave",
    "porcentaje_de_palabras_clave",
    "principales_palabras_clave",
  ]]

  # ensure proper dtypes
  df = df.astype({
    "cluster": int,
    "cantidad_de_palabras_clave": int,
    "porcentaje_de_palabras_clave": float,
    "principales_palabras_clave": str,
  })

  return df
    
