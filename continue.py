import os
import shutil
import py7zr

FILES = input("Enter the number of files per layer")
LAYERS = input("Enter the number of layers: ")

filters = [{
	"id": py7zr.FILTER_LZMA2,
	"preset": 9
}]

for o in range(LAYERS):
	for l in range(FILES-1):
		shutil.copy("1.7z", f"{l+2}.7z")

	with py7zr.SevenZipFile("1_temp.7z", "w", filters=filters) as f:
		for m in range(FILES):
			f.writeall(f"{m+1}.7z")

	for n in range(FILES):
		os.remove(f"{n+1}.7z")

	os.rename("1_temp.7z", "1.7z")
	print(f"{o+1}")

