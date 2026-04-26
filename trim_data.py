import os

def recortar_csv(input_path, output_path, n_rows=500):
    if not os.path.exists(input_path):
        print(f"Error: No se encontró el archivo {input_path}")
        return
        
    print(f"Leyendo las primeras {n_rows} filas de {input_path}...")
    
    # Asegurar que el directorio de salida exista
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    with open(input_path, 'r', encoding='utf-8', errors='ignore') as infile:
        with open(output_path, 'w', encoding='utf-8') as outfile:
            for i, line in enumerate(infile):
                if i >= n_rows + 1: # +1 for header
                    break
                outfile.write(line)
                
    print("¡Recorte completado!")

if __name__ == "__main__":
    INPUT_FILE = "Numeric.csv"
    OUTPUT_FILE = "data/raw/Numeric_recortado.csv"
    recortar_csv(INPUT_FILE, OUTPUT_FILE, 500)
