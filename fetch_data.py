"""Download original course data locally; no redistribution license is asserted."""
from pathlib import Path
from urllib.request import urlopen
ROOT=Path(__file__).resolve().parent
FILES={'data/laptops.csv': 'https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-DA0101EN-Coursera/laptop_pricing_dataset_mod2.csv'}
for name,url in FILES.items():
    p=ROOT/name
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_bytes(urlopen(url,timeout=90).read())
    print(name)
