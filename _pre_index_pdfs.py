# Python imports
import glob
import os
import re

# 3rd party imports
import yaml

date_reg = re.compile(r'pdfs/([0-9]{4}-[0-9]{2}-[0-9]{2})_daily_report.pdf')
def extract_date_str(fpath):
  reg_result = date_reg.search(fpath)
  reg_extracted = reg_result.groups()[0]
  return reg_extracted

def main():
  pdf_fpaths = glob.glob("pdfs/*.pdf")
  print(pdf_fpaths[:5])
  # Parse into dict
  pdf_list = [
    {
      'filename': f"<a href='/{fpath}'>{os.path.basename(fpath)}</a>",
      'url': f'/{fpath}',
      'date': extract_date_str(fpath)
    }
    for fpath in pdf_fpaths
  ]
  print(pdf_list[:5])
  # Gen yml file
  output_fpath = 'pdf_index.yml'
  with open(output_fpath, 'w') as outfile:
    yaml.dump(pdf_list, outfile)

if __name__ == "__main__":
  main()
