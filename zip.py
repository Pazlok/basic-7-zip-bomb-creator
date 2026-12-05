import os
import shutil
import py7zr

I_SUCK_AT_CODING_DONT_HATE_ON_ME_PLS = input("Enter the file: ")
script_dir = os.path.dirname(os.path.abspath(__file__))
I_SUCK_AT_CODING_DONT_HATE_ON_ME_PLS = os.path.join(script_dir, I_SUCK_AT_CODING_DONT_HATE_ON_ME_PLS)
directory, filename = os.path.split(I_SUCK_AT_CODING_DONT_HATE_ON_ME_PLS)
_, extension = os.path.splitext(filename)

os.rename(I_SUCK_AT_CODING_DONT_HATE_ON_ME_PLS, os.path.join(directory, f"1{extension}"))

FILES = int(input("Enter the number of files per layer: "))
LAYERS = int(input("Enter the number of layers: "))

filters = [{
	"id": py7zr.FILTER_LZMA2,
	"preset": 9
}]

for i in range(FILES-1):
	shutil.copy(f"1{extension}", f"{i+2}{extension}")

with py7zr.SevenZipFile("1.7z", "w", filters=filters) as f:
	for j in range(FILES):
		f.writeall(f"{j+1}{extension}")

for k in range(FILES):
	os.remove(f"{k+1}{extension}")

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

