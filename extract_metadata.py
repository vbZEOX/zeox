import requests
from PIL import Image
from PIL.ExifTags import TAGS, GPSTAGS
from io import BytesIO

URL = "https://muratticaret.com/wp-content/uploads/2018/03/Murat_Ticaret_izmir-2.jpg"


def get_gps_info(gps_data):
    gps_info = {}
    for key, val in gps_data.items():
        tag_name = GPSTAGS.get(key, key)
        gps_info[tag_name] = val
    return gps_info


def extract_metadata(url):
    print(f"Görsel indiriliyor: {url}\n")
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()

    img = Image.open(BytesIO(response.content))

    print(f"{'='*50}")
    print(f"TEMEL BİLGİLER")
    print(f"{'='*50}")
    print(f"Format      : {img.format}")
    print(f"Mod         : {img.mode}")
    print(f"Boyut       : {img.size[0]} x {img.size[1]} px")
    print(f"Dosya Boyutu: {len(response.content) / 1024:.1f} KB")

    exif_data = img._getexif()
    if not exif_data:
        print("\nEXIF verisi bulunamadı.")
        return

    print(f"\n{'='*50}")
    print(f"EXIF VERİSİ")
    print(f"{'='*50}")
    for tag_id, value in exif_data.items():
        tag = TAGS.get(tag_id, tag_id)
        if tag == "GPSInfo":
            gps = get_gps_info(value)
            print(f"\n{'='*50}")
            print(f"GPS BİLGİSİ")
            print(f"{'='*50}")
            for k, v in gps.items():
                print(f"{k:30}: {v}")
        else:
            print(f"{str(tag):30}: {value}")


if __name__ == "__main__":
    extract_metadata(URL)
