from lightkurve import search_targetpixelfile
import matplotlib.pyplot as plt
import numpy as np

def clean(lc):
  print("lc.time", lc.time)
  print("lc.flux", lc.flux)
  lc.plot(title="original")

  original = lc

  lc = lc.remove_nans()
  lc.plot(title="removed nans")

  lc = lc.remove_outliers()
  lc.plot(title="removed outliers")

  # fl = lc.flatten()
  # fl.plot(title = "default flatten win_len=101")
  # nor = fl.normalize()
  # nor.plot(title="normalized")

  num = len(lc)
  # for i in np.arange(3.0, 9.1, 0.2):
  # win_len = int(i*num/100)
  win_len = 1501
  poly = 2
  # if win_len%2==0: win_len+=1
  fl, x = lc.flatten(window_length=win_len, polyorder=poly, return_trend=True)
  fl.plot(title="flatten win_length="+ str(win_len))
  x.plot(title="removed_trend")
  nor = fl.normalize()
  nor.plot(title="normalized")
  plt.show()

  return nor
  # for i in range(100, 3000, 100):
  #   win_len=i+1
  #   fl = lc.flatten(window_length=win_len)
  #   fl.plot(title="flatten win_length="+ str(win_len))
  #   nor = fl.normalize()
  #   nor.plot(title="normalized")
  #   plt.show()


targets = ["Kepler-10", "Kepler-8", "KIC 8462852", "KIC 10666592", "TOI-700", "WASP-18", "Pi Mensae", "TIC 307210830", "TOI-125",]
# targets = ["Kepler-10"]
cleaned = []

for target in targets:
    pixelfile = search_targetpixelfile(target, mission="TESS", quarter=4).download()
    if pixelfile is None:
        print(f"No data found for {target}. Skipping...")
        continue
    lc = pixelfile.to_lightcurve(aperture_mask='all')
    pixelfile.plot(frame=1)
    lc = pixelfile.to_lightcurve(aperture_mask='all')
    cleaned_lc = clean(lc)
    cleaned.append(cleaned_lc)



# lc.to_excel("lightcurve.xlsx")