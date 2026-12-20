import glob,re
[f]=glob.glob('/input/*')
print(sum(map(int,re.findall(r'took=(\d{1,30})ms',open(f).read()))),file=open(f'/output{f[6:-2]}out','w'))