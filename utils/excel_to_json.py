import pandas as pd
import json

def convert_excel_to_json(
    excel_path=r"C:\Users\HP\Desktop\Akilli_Asistan\data\employees.xlsx", 
    json_path=r"C:\Users\HP\Desktop\Akilli_Asistan\data\employees.json"
):
    try:
        print(f"'{excel_path}' dosyası okunuyor...")
        
        # Excel'i oku ve boşlukları temizle
        df = pd.read_excel(excel_path)
        df = df.fillna("Belirtilmemiş")
        
        # DataFrame'i dictionary listesine (JSON yapısına) çevir
        records = df.to_dict(orient="records")
        
        # JSON dosyası olarak kaydet (Türkçe karakterleri bozmaması için)
        with open(json_path, 'w', encoding='utf-8') as f:
            json.dump(records, f, ensure_ascii=False, indent=4)
            
        print(f"BAŞARILI! Veriler '{json_path}' dosyasına kaydedildi.")
        
    except FileNotFoundError:
        print(f"HATA: {excel_path} dosyası bulunamadı! Klasör adlarını kontrol et.")
    except Exception as e:
        print(f"Beklenmeyen bir hata oluştu: {str(e)}")

if __name__ == "__main__":
    convert_excel_to_json()